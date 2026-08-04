from typing import NotRequired, ReadOnly, Required, TypedDict

# https://typing.python.org/en/latest/spec/typeddict.html

# Using `TypedDict`` provides a more ergonomic experience than using
# a default `dict`. An extension that provides stronger typing.
# Similar to NamedTuple.

# In a TypedDict, all keys are strings, and automatically generated
# from the attributes in the class definition.

class Game(TypedDict):
    name: ReadOnly[Required[str]]
    year: ReadOnly[Required[int]]
    rating: NotRequired[float]


poe: Game = {"name": "Path of Exile", "year": 2013}

print(poe)

poe["rating"] = 10.0  # That's gotta be a 10/10

print(poe)


# `total=True` sets all keys as required
class GameReview(TypedDict, total=True):
    game: Game
    reviewer: str
    comments: str


# Type checkers are screaming at this expression, but because
# there's no runtime enforcement, this is technically free game.
gr: GameReview = {
    "game": poe,
    "reviewer": "tb",  # rip
}

print(gr)

# `extra_items` is from PEP 728, which is not in stdlib yet.
from typing_extensions import TypedDict as NewTypedDict

class SteamEntry(NewTypedDict, extra_items=bool | int):
    name: str

se: SteamEntry = {
    "name": "Darkest Dungeon",
    "release_year": 2016,
    "has_sequal": True
}

print(se)

# So why use a TypedDict?

# TypedDict provides typing for data that arrives as a `dict`, for
# example through `d=json.loads(...)`, which can be passed to `D(**d)`
# and provide type hinting.

# Provides the usual dict methods, [], keys(), ...

# TypedDict is also just a dict, and not a new type that provides it's
# own nesting.
