# https://wiki.python.org/moin/UsingSlots

# A tool to customize attribute access for Python classes.

class RegularClass:

    def __init__(self, attr_1: int, attr_2: int) -> None:
        self.attr_1: int = attr_1        
        self.attr_2: int = attr_2        

class SlotClass:

    # Using an immutable data structure like a tuple is best practice.
    __slots__ = ("attr_1", "attr_2")

    def __init__(self, attr_1: int, attr_2: int) -> None:
        self.attr_1: int = attr_1        
        self.attr_2: int = attr_2        

def main():

    rc = RegularClass(1, 2)
    print(rc.attr_1, rc.attr_2)

    sc = SlotClass(1 ,2)
    print(sc.attr_1, sc.attr_2)

    # Linters and type-checkers will flag this as
    # `unresolved-attribute`, because it's not declared within the
    # class.

    # However, because Python creates and uses a dictionary
    # `__dict__` to store attributes members, it's technically valid.

    # This allows for dynamic attribute creation, which can lead to
    # uncaught errors.
    
    rc.attr_3 = 10
    print(rc.attr_3)

    # Using slots, this instead raises an AttributeError.

    try:
        sc.attr_3 = 10
        print(sc.attr_3)
    except AttributeError as e:
        print(e)

    # __slots__ declaration uses less memory than a dictionary, and 
    # direct memory access is faster than dictionary lookups.

    # We can't use slots when another Python objects uses __dict__.

    # Also prevents __weakref__.



if __name__ == "__main__":
    main()