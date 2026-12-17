"""Derive a staged OpenAPI copy for openapi-python-client without mutating openapi.json."""

from __future__ import annotations

import json
from pathlib import Path
from sys import argv

_INT_BOUND_KEYS = ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum")


def _extract_int_bounds(node: dict) -> dict[str, str] | None:
    schema_type = node.get("type")
    is_int = schema_type == "integer" or (isinstance(schema_type, list) and "integer" in schema_type)
    if not is_int:
        return None
    bounds = {key: str(node[key]) for key in _INT_BOUND_KEYS if key in node}
    return bounds or None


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
        _propagate_ref_bounds(spec, schemas)
    destination.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(argv) != 3:
        raise SystemExit("usage: prepare_spec.py <source-spec> <staged-spec>")
    main(Path(argv[1]), Path(argv[2]))
