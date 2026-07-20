# Pre Python 3.12 syntax

from typing import TypeVar, Generic, TypeAlias

T = TypeVar("T")

IntOrFloat: TypeAlias = int | float


class GenericClass(Generic[T]):
    def __init__(self, value: T):
        self.value = value
        print("Initialized GenericClass with type", type(self.value))


value_1: IntOrFloat

value_1 = "a"  # Causes a type-error
value_1 = 1

value_2: IntOrFloat = 2.0

GenericClass(value_1)
GenericClass(value_2)

# Initialized GenericClass with type <class 'int'>
# Initialized GenericClass with type <class 'float'>

# ---

from typing import Protocol  # noqa: E402
import secrets  # noqa: E402


class Instrument(Protocol):
    name: str


I = TypeVar("I", bound=Instrument)


class MusicShop(Generic[I]):
    def __init__(self, instruments: list[I]):
        self.instruments = instruments

    def get_random_instrument(self) -> I:
        return secrets.choice(self.instruments)


class Guitar(Instrument):
    def __init__(self):
        self.name = "guitar"

    def guitar_method(self):
        print(self.name)


class Piano(Instrument):
    def __init__(self):
        self.name = "piano"

    def piano_method(self):
        print(self.name)


guitar_shop = MusicShop([
    Guitar(),
    Guitar()
])

# Note that we've been able to both:
#   1. Limit MusicShop's input to classes that implement the
#      Instrument protocol.
#   2. Retain the type hints for the specific instrument type by
#      parametrising MusicShop with the generic type I, rather than
#      the protocol itself, which would only expose the name attribute.
guitar_shop.get_random_instrument().guitar_method()
