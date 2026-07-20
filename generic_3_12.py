# Python 3.12 syntax

type IntOrFloat = int | float

class GenericClass[T]:
    def __init__(self, value: T):
        self.value = value
        print("Initialized GenericClass with type", type(self.value))

value_1: IntOrFloat

value_1 = "a" # Causes a type-error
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

# Modern generic bound syntax
class MusicShop[I: Instrument]:
    def __init__(self, instruments: list[I]):
        self.instruments = instruments

    def get_random_instrument(self) -> I:
        return secrets.choice(self.instruments)

