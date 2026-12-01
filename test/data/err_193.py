# these should match

d = {"key": "value"}

a = d["key"] if "key" in d else "default"

key = "key"
b = d[key] if key in d else "default"


def get_value(m: dict[str, int]) -> int:
    return m["x"] if "x" in m else 0


from collections.abc import Mapping


def get_from_mapping(m: Mapping[str, int]) -> int:
    return m["y"] if "y" in m else -1


# these should not

c = d.get("key", "default")

# wrong operator: `not in` would raise KeyError, so `.get()` is not equivalent
e = d["key"] if "key" not in d else "default"

# different key
f = d["key"] if "other" in d else "default"

# different mapping
other = {"key": 1}
g = d["key"] if "key" in other else "default"

# different fallback is fine, but the lookup itself is not a plain subscript
h = d.get("key") if "key" in d else "default"


class NotAMapping:
    def __contains__(self, key: str) -> bool:
        return True

    def __getitem__(self, key: str) -> str:
        return "value"


not_a_mapping = NotAMapping()
i = not_a_mapping["key"] if "key" in not_a_mapping else "default"
