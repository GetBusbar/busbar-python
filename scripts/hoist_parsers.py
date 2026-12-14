"""Hoist the generator's nested ``_parse_*`` helpers to module level.

openapi-python-client emits union parsers as functions defined *inside* ``from_dict`` and
``_parse_response`` (and, for arrays and maps of unions, inside the per-item loop), so every
call, and every item, builds a new function object. A helper that closes over nothing from its
enclosing function behaves identically at module level, where it is built once at import.

The rewrite is textual (the helper's lines are moved and dedented), so formatting and comments
are kept. A helper is moved only when it has no defaults, ``symtable`` reports no free variables,
its name has no other binding in that scope, and its annotations use no local of an
enclosing function. A clash with an existing
module-level name stops generation instead of shadowing it.
"""

from __future__ import annotations

import ast
import subprocess
import symtable
import sys
import textwrap
from pathlib import Path

PREFIX = "_parse_"


def _scopes(table: symtable.SymbolTable) -> dict[tuple[str, int], symtable.SymbolTable]:
    found: dict[tuple[str, int], symtable.SymbolTable] = {}
    stack = [table]
    while stack:
        current = stack.pop()
        for child in current.get_children():
            found[(child.get_name(), child.get_lineno())] = child
            stack.append(child)
    return found


def _annotation_names(node: ast.FunctionDef) -> set[str]:
    parts: list[ast.AST] = [
        arg.annotation for arg in ast.walk(node.args) if isinstance(arg, ast.arg) and arg.annotation
    ]
    if node.returns is not None:
        parts.append(node.returns)
    return {name.id for part in parts for name in ast.walk(part) if isinstance(name, ast.Name)}


def _has_other_binding(source: str, path: Path, owner: ast.AST, helper: ast.FunctionDef) -> bool:
    # Ask Python to classify names after removing this definition. This also
    # handles bindings that do not appear as Name(Store), such as imports and
    # pattern captures, and respects the scope of comprehensions and functions.
    lines = source.splitlines(keepends=True)
    start = helper.lineno - 1
    indent = lines[start][:len(lines[start]) - len(lines[start].lstrip())]
    lines[start:helper.end_lineno] = [indent + "pass\n", *["\n"] * (helper.end_lineno - helper.lineno)]
    try:
        scopes = _scopes(symtable.symtable("".join(lines), str(path), "exec"))
    except SyntaxError:
        # Removing the binding can invalidate a nonlocal declaration.
        return True
    scope = scopes[(owner.name, owner.lineno)]
    if helper.name not in scope.get_identifiers():
        return False
    symbol = scope.lookup(helper.name)
    return symbol.is_local() or symbol.is_assigned() or symbol.is_declared_global() or symbol.is_nonlocal()


def _candidate(source: str, path: Path) -> tuple[ast.stmt, ast.FunctionDef] | None:
    """The first nested helper that can move to module level, with its top-level statement."""
    tree = ast.parse(source)
    scopes = _scopes(symtable.symtable(source, str(path), "exec"))
    for top in tree.body:
        if not isinstance(top, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        enclosing: list[ast.AST] = [] if isinstance(top, ast.ClassDef) else [top]

        def visit(node: ast.AST) -> ast.FunctionDef | None:
            for child in ast.iter_child_nodes(node):
                if (
                    isinstance(child, ast.FunctionDef)
                    and child.name.startswith(PREFIX)
                    and enclosing
                    and not child.decorator_list
                    and not child.args.defaults
                    and not any(default is not None for default in child.args.kw_defaults)
                    and not any(
                        isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef))
                        for n in ast.walk(child)
                        if n is not child
                    )
                ):
                    scope = scopes[(child.name, child.lineno)]
                    outer_locals = set()
                    for owner in enclosing:
                        outer = scopes[(owner.name, owner.lineno)]
                        outer_locals |= {s.get_name() for s in outer.get_symbols() if s.is_local()}
                    outer_locals.discard(child.name)
                    if (
                        not scope.get_frees()
                        and not (_annotation_names(child) & outer_locals)
                        and not _has_other_binding(source, path, enclosing[-1], child)
                    ):
                        return child
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    enclosing.append(child)
                    found = visit(child)
                    enclosing.pop()
                else:
                    found = visit(child)
                if found is not None:
                    return found
            return None

        helper = visit(top)
        if helper is not None:
            return top, helper
    return None


def hoist(source: str, path: Path) -> str:
    while (found := _candidate(source, path)) is not None:
        top, helper = found
        taken = {
            symbol.get_name()
            for symbol in symtable.symtable(source, str(path), "exec").get_symbols()
            if symbol.is_local() or symbol.is_assigned() or symbol.is_imported() or symbol.is_declared_global()
        }
        if helper.name in taken:
            raise SystemExit(f"{path}: hoisting {helper.name} would shadow a module-level name")
        lines = source.splitlines(keepends=True)
        start, end = helper.lineno - 1, helper.end_lineno
        body = textwrap.dedent("".join(lines[start:end]))
        top_start = min([top.lineno] + [d.lineno for d in getattr(top, "decorator_list", [])]) - 1
        source = "".join(lines[:top_start] + [body, "\n\n"] + lines[top_start:start] + lines[end:])
    return source


def main(argv: list[str]) -> None:
    changed = []
    for root in argv:
        for path in sorted(Path(root).rglob("*.py")):
            original = path.read_text(encoding="utf-8")
            if PREFIX not in original:
                continue
            updated = hoist(original, path)
            if updated != original:
                path.write_text(updated, encoding="utf-8")
                changed.append(str(path))
    if changed:
        subprocess.run([sys.executable, "-m", "ruff", "format", "--quiet", *changed], check=True)
    print(f"Hoisted nested parsers in {len(changed)} files.")


if __name__ == "__main__":
    main(sys.argv[1:] or ["busbar_admin"])
