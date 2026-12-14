"""Derive a staged OpenAPI copy for openapi-python-client without mutating openapi.json."""

from __future__ import annotations

import json
from pathlib import Path
from sys import argv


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
    for value in node.values():
        _normalize(value)


def main(source: Path, destination: Path) -> None:
    spec = json.loads(source.read_text(encoding="utf-8"))
    schemas = spec.get("components", {}).get("schemas", {})
    for name in ("CreateKeyReq", "UpdateKeyReq"):
        if name in schemas:
            # The generator lacks patternProperties support. The model template
            # enforces the pattern on the typed additional properties.
            schema = schemas[name]
            schema["additionalProperties"] = schema["patternProperties"][r"^allowed_[a-z][a-z0-9_]*$"]
    _normalize(spec)
    destination.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(argv) != 3:
        raise SystemExit("usage: prepare_spec.py <source-spec> <staged-spec>")
    main(Path(argv[1]), Path(argv[2]))
