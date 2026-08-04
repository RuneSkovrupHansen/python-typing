from typing import Protocol

class Formatter(Protocol):
    @classmethod
    def format(cls, value: str) -> str: ...

class KebabFormatter(Formatter):
    @classmethod
    def format(cls, value: str) -> str:
        return "-".join(value.split())
    
class CapsFormatter(Formatter):
    @classmethod
    def format(cls, value: str) -> str:
        return value.upper()

def print_(value: str, formatter: Formatter):
    print(formatter.format(value))


# Implementing a read-only attribute for a protocol must
# be done through a property. It's more verbose since every
# class will need to implement the protocol to return a value.
class ShopItem(Protocol):
    @property
    def uuid(self) -> str: ...


def main():
    print_("Hello world!", KebabFormatter)
    print_("Hello world!", CapsFormatter)

if __name__ == "__main__":
    main()