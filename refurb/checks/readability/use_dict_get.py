from dataclasses import dataclass

from mypy.nodes import ComparisonExpr, ConditionalExpr, IndexExpr

from refurb.checks.common import is_equivalent, is_mapping, stringify
from refurb.error import Error


@dataclass
class ErrorInfo(Error):
    """
    Don't look a key up and then check that it exists just to provide a
    fallback value. `dict.get()` already does both in one step, and it never
    raises `KeyError` for a missing key:

    Bad:

    ```
    d = {"name": "Ada"}

    age = d["age"] if "age" in d else 0
    ```

    Good:

    ```
    d = {"name": "Ada"}

    age = d.get("age", 0)
    ```

    This also works for any `Mapping` subclass, not just `dict`.
    """

    name = "use-dict-get"
    code = 193
    categories = ("dict", "readability")


def check(node: ConditionalExpr, errors: list[Error]) -> None:
    match node:
        case ConditionalExpr(
            if_expr=IndexExpr(base=lookup_mapping, index=lookup_key),
            cond=ComparisonExpr(operators=["in"], operands=[test_key, test_mapping]),
            else_expr=default,
        ) if (
            is_mapping(test_mapping)
            and is_equivalent(test_mapping, lookup_mapping)
            and is_equivalent(test_key, lookup_key)
        ):
            mapping = stringify(lookup_mapping)
            key = stringify(lookup_key)
            fallback = stringify(default)

            msg = (
                f"Replace `{mapping}[{key}] if {key} in {mapping} else {fallback}` "
                f"with `{mapping}.get({key}, {fallback})`"
            )

            errors.append(ErrorInfo.from_node(node, msg))
