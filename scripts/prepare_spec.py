"""Derive a staged OpenAPI copy for openapi-python-client without mutating openapi.json."""

from __future__ import annotations

import copy
import json
from pathlib import Path
from sys import argv

_INT_BOUND_KEYS = ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum")
_INT_FORMAT_BOUNDS = {
    "int8": (-128, 127),
    "int16": (-32768, 32767),
    "int32": (-2147483648, 2147483647),
    "int64": (-9223372036854775808, 9223372036854775807),
    "uint8": (0, 255),
    "uint16": (0, 65535),
    "uint32": (0, 4294967295),
    "uint64": (0, 18446744073709551615),
    "uint": (0, None),
}


def _extract_int_bounds(node: dict) -> dict[str, str] | None:
    schema_type = node.get("type")
    is_int = schema_type == "integer" or (isinstance(schema_type, list) and "integer" in schema_type)
    if not is_int:
        return None
    bounds = {key: str(node[key]) for key in _INT_BOUND_KEYS if key in node}
    fmt_min, fmt_max = _INT_FORMAT_BOUNDS.get(node.get("format"), (None, None))
    if fmt_min is not None:
        if "exclusiveMinimum" in node:
            if int(node["exclusiveMinimum"]) < fmt_min - 1:
                bounds["minimum"] = str(fmt_min)
        elif "minimum" in node:
            bounds["minimum"] = str(max(int(node["minimum"]), fmt_min))
        else:
            bounds["minimum"] = str(fmt_min)
    if fmt_max is not None:
        if "exclusiveMaximum" in node:
            if int(node["exclusiveMaximum"]) > fmt_max + 1:
                bounds["maximum"] = str(fmt_max)
        elif "maximum" in node:
            bounds["maximum"] = str(min(int(node["maximum"]), fmt_max))
        else:
            bounds["maximum"] = str(fmt_max)
    return bounds or None


def _annotate_one_of_exclusivity(branches: list[object]) -> None:
    dict_branches = [b for b in branches if isinstance(b, dict) and b.get("type") == "object"]
    if len(dict_branches) < 2:
        return
    for idx, branch in enumerate(dict_branches):
        props = branch.get("properties")
        req = set(branch.get("required") or ())
        if not isinstance(props, dict) or not props:
            continue
        forbidden: set[str] = set()
        for other_idx, other in enumerate(dict_branches):
            if other_idx == idx:
                continue
            other_req = set(other.get("required") or ())
            if other_req and other_req <= set(props.keys()) and not (other_req <= req):
                # If all required fields of another oneOf arm are also set here,
                # both branches would match simultaneously and violate oneOf.
                if len(other_req) == 1:
                    forbidden.update(other_req - req)
        if forbidden:
            branch["x-busbar-forbidden-fields"] = sorted(forbidden)


def _normalize(node: object) -> None:
    if isinstance(node, list):
        for item in node:
            _normalize(item)
        return
    if not isinstance(node, dict):
        return
    schema_type = node.get("type")
    is_array = schema_type == "array" or (isinstance(schema_type, list) and "array" in schema_type)
    if is_array and "items" not in node and "prefixItems" not in node:
        node["items"] = {}
    if "oneOf" in node and isinstance(node["oneOf"], list):
        node["x-busbar-one-of"] = True
        _annotate_one_of_exclusivity(node["oneOf"])
    props = node.get("properties")
    if isinstance(props, dict) and "set" in props and "remove" in props:
        set_schema = props["set"]
        remove_schema = props["remove"]
        if (
            isinstance(set_schema, dict)
            and isinstance(remove_schema, dict)
            and set_schema.get("type") == "object"
            and remove_schema.get("type") == "array"
        ):
            node["x-busbar-disjoint-set-remove"] = True
    bounds = _extract_int_bounds(node)
    if bounds is not None:
        node["x-busbar-int-bounds"] = bounds
    for value in node.values():
        _normalize(value)
    if "x-busbar-int-bounds" not in node:
        for union_key in ("anyOf", "oneOf"):
            branches = node.get(union_key)
            if not isinstance(branches, list):
                continue
            branch_bounds = [
                branch["x-busbar-int-bounds"]
                for branch in branches
                if isinstance(branch, dict) and "x-busbar-int-bounds" in branch
            ]
            if len(branch_bounds) == 1 and not any(
                isinstance(branch, dict)
                and (
                    branch.get("type") == "integer"
                    or (isinstance(branch.get("type"), list) and "integer" in branch.get("type"))
                )
                and "x-busbar-int-bounds" not in branch
                for branch in branches
            ):
                node["x-busbar-int-bounds"] = dict(branch_bounds[0])
                break


def _propagate_ref_bounds(node: object, schemas: dict[str, dict]) -> None:
    if isinstance(node, list):
        for item in node:
            _propagate_ref_bounds(item, schemas)
        return
    if not isinstance(node, dict):
        return
    ref = node.get("$ref")
    if isinstance(ref, str) and ref.startswith("#/components/schemas/"):
        target = schemas.get(ref.removeprefix("#/components/schemas/"))
        if isinstance(target, dict):
            if "x-busbar-int-bounds" in target and "x-busbar-int-bounds" not in node:
                node["x-busbar-int-bounds"] = dict(target["x-busbar-int-bounds"])
            if target.get("x-busbar-amount") and "x-busbar-amount" not in node:
                node["x-busbar-amount"] = True
            if target.get("x-busbar-one-of") and "x-busbar-one-of" not in node:
                node["x-busbar-one-of"] = True
    for value in node.values():
        _propagate_ref_bounds(value, schemas)


def _annotate_response_patterns(spec: dict, schemas: dict[str, dict]) -> None:
    """Follow response references without applying decode constraints to request-only models."""
    refs = {f"#/components/schemas/{name}": schema for name, schema in schemas.items()}
    seen: set[str] = set()

    def visit(node: object) -> None:
        if isinstance(node, list):
            for item in node:
                visit(item)
        if not isinstance(node, dict):
            return
        ref = node.get("$ref")
        if ref in refs and ref not in seen:
            seen.add(ref)
            visit(refs[ref])
        for child in node.values():
            visit(child)
        for name, prop in node.get("properties", {}).items():
            schema = refs.get(prop.get("$ref"), prop)
            if schema.get("pattern") and not schema.get("x-busbar-amount"):
                node.setdefault("x-busbar-response-patterns", {})[name] = schema["pattern"]

    for path in spec.get("paths", {}).values():
        for operation in path.values():
            if isinstance(operation, dict):
                visit(operation.get("responses"))


def _patch_operations(spec: dict) -> None:
    paths = spec.get("paths")
    if not isinstance(paths, dict):
        return

    # Issue #3: Align /keys/{id}/usage operation docs with KeyMeteringView (all-time attribution, window_start=0).
    key_usage_op = paths.get("/api/v1/admin/keys/{id}/usage", {}).get("get")
    if isinstance(key_usage_op, dict):
        key_usage_op["summary"] = "All-time attribution usage for one key (spend / units / requests)"
        resp_200 = key_usage_op.get("responses", {}).get("200")
        if isinstance(resp_200, dict):
            resp_200["description"] = (
                'All-time attribution counters (`budget_period="total"`, `window_start=0`) + `rate_headroom` '
                "(fraction of the tightest rate cap left; null = uncapped)"
            )

    # L2: Expose documented `include` projection query parameters on /groups and /hooks.
    include_specs = (
        ("/api/v1/admin/groups", "Optional projection to include (`usage`)."),
        ("/api/v1/admin/hooks", "Optional projections to include (`health`, `status`, or comma-separated)."),
    )
    for path, description in include_specs:
        op = paths.get(path, {}).get("get")
        if isinstance(op, dict):
            params = op.setdefault("parameters", [])
            if isinstance(params, list) and not any(isinstance(p, dict) and p.get("name") == "include" for p in params):
                params.append(
                    {
                        "description": description,
                        "in": "query",
                        "name": "include",
                        "required": False,
                        "schema": {"type": "string"},
                    }
                )

    # S6: The pinned engine enforces If-Match on hook attachment writes and documents its
    # 400/409 responses, but its schema omits the header parameter. Reuse the hook's own
    # definition; a schema that already declares the parameter is left unchanged.
    hook_path = "/api/v1/admin/hooks/{name}"
    attachment_path = f"{hook_path}/attachments/{{target}}"
    for method in ("put", "delete"):
        op = paths.get(attachment_path, {}).get(method)
        if not isinstance(op, dict):
            continue
        params = op.setdefault("parameters", [])
        if not isinstance(params, list) or any(
            isinstance(p, dict) and p.get("in") == "header" and p.get("name") == "If-Match" for p in params
        ):
            continue
        hook_params = paths.get(hook_path, {}).get(method, {}).get("parameters", [])
        standard = next(
            (p for p in hook_params if isinstance(p, dict) and p.get("in") == "header" and p.get("name") == "If-Match"),
            None,
        )
        if standard is None:
            raise ValueError(f"missing If-Match definition on {method.upper()} {hook_path}")
        first_header = next(
            (i for i, p in enumerate(params) if isinstance(p, dict) and p.get("in") == "header"),
            len(params),
        )
        params.insert(first_header, copy.deepcopy(standard))

    # L3: Declare repeatable view filter as an exploded query array.
    view_op = paths.get("/api/v1/admin/kinds/{kind}/instances/{id}/views/{view}", {}).get("get")
    if isinstance(view_op, dict):
        for param in view_op.get("parameters", []):
            if isinstance(param, dict) and param.get("name") == "filter" and param.get("in") == "query":
                param["style"] = "form"
                param["explode"] = True
                param["schema"] = {
                    "type": "array",
                    "items": {"pattern": "^[^:]+:.*$", "type": "string"},
                }


def main(source: Path, destination: Path) -> None:
    spec = json.loads(source.read_text(encoding="utf-8"))
    schemas = spec.get("components", {}).get("schemas", {})
    for name in ("CreateKeyReq", "UpdateKeyReq"):
        if name in schemas:
            # The generator lacks patternProperties support. The model template
            # enforces the pattern on the typed additional properties.
            schema = schemas[name]
            schema["additionalProperties"] = schema["patternProperties"][r"^allowed_[a-z][a-z0-9_]*$"]
    _patch_operations(spec)
    _normalize(spec)
    if isinstance(schemas, dict):
        if isinstance(schemas.get("Amount"), dict):
            schemas["Amount"]["x-busbar-amount"] = True
        # The engine documents this constraint only in prose, so the schema has no bound to extract.
        rate = schemas.get("AmendRateRow", {}).get("properties", {}).get("micro_per_unit")
        if isinstance(rate, dict):
            rate["x-busbar-nonnegative-number"] = True
        _propagate_ref_bounds(spec, schemas)
        _annotate_response_patterns(spec, schemas)
    destination.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(argv) != 3:
        raise SystemExit("usage: prepare_spec.py <source-spec> <staged-spec>")
    main(Path(argv[1]), Path(argv[2]))
