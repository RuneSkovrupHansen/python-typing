import dataclasses
from dataclasses import dataclass, field
from typing import Final


@dataclass
class Point:
    x: int
    y: int


@dataclass(frozen=True, slots=True)
class Continent:
    name: str


@dataclass(frozen=True, slots=True)
class Zone:
    name: str


# If eq and frozen are both true, by default @dataclass
# will generate a __hash__() method for you.


ek: Final[Continent] = Continent("Eastern Kingdoms")
tg: Final[Zone] = Zone("Tirisfal Glades")

# `Final` indicates to type-checkers that the name cannot
# be reassigned. No runtime validation.

# `frozen=True` will cause the class to raises an exception
# if a field is reassigned after instance creation. Creating
# a read-only class.

# `slots=True` will enable automatic generation of __slots__,
# which prevents dynamic attribute assignment.


# `dataclasses.field` provides additional per-field options.

@dataclass
class NewPoint:
    x: int
    y: int = field(repr=False)


def main():

    # __init__() defined
    point_1 = Point(1, 2)

    # __repr__() defined
    print(point_1)

    point_2 = Point(1, 3)

    # __eq__() defined, field comparison in order
    print(point_1 == point_2)

    try:
        ek.name = "Kalimdor"  # type: ignore
    except dataclasses.FrozenInstanceError as e:
        print(e)

    # The mutable dataclass `Point` does not define `__hash__()`
    # and cannot be used by data structures that rely on hashing
    # for example `dict`, `set` or derivatives.

    try:
        point_str_dict: dict[Point, str] = {
            point_1: "Here be treasure!",  # type: ignore
            point_2: "Here be dragons!",  # type: ignore
        }
    except TypeError as e:
        print(e)

    # Data structure that rely on hashing use the hash to shortcut
    # element lookup. Because of this, the value returned by `__hash__()`
    # must uniquely identify the element, and must not change.

    # This is why other mutable data structure, such as `list`, `dict`
    # 'and `set`, cannot be used as the key in a a dictionary.

    # It is possible to specify the `__hash__()` function to provide
    # hashability to a class.

    continent_str_dict: dict[Continent, str] = {
        ek: "It's to the east, yo!"
    }

    print(continent_str_dict)

    


if __name__ == "__main__":
    main()
