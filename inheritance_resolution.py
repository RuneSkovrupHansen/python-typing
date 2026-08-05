from typing import Protocol


class Greetable(Protocol):
    def greet(self) -> None: ...


class Human(Greetable):
    def greet(self) -> None:
        print("Hello, I'm a human!")

    def dance(self) -> None:
        print("I'm dancing!")


class Machine(Greetable):
    def greet(self) -> None:
        print("Beep boop, I'm a machine!")

    def panic(self) -> None: # Must be written in Rust
        print("😱 Panik 😱")


class Cyborg(Human, Machine): ...

c = Cyborg()

c.dance()
c.panic()
c.greet() # Hello, I'm a human

# Parent classes are stored in `__bases__`, and the method resolution
# order is stored in `__mro__`.

print(c.__class__.__bases__)
print(c.__class__.__mro__)
