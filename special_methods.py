# https://realpython.com/python-magic-methods/
# https://docs.python.org/3/reference/datamodel.html#specialnames

# Methods implicitly called by Python for certain operations.

# These methods are also sometimes referred to as "magic methods"
# or "dunder methods" as in d(ouble) under(score) methods.


from typing import Any


def string_representation():

    class C:

        def __init__(self, a, b):
            self.a = a
            self.b = b

        # User-friendly representation of an object.
        def __str__(self) -> str:
            return f"I'm an instance of C, {self.a = }, {self.b = }"

        # Developer-friendly representation of object, should be
        # unambigious and allow recreating of object.
        def __repr__(self) -> str:
            return f"C(a={self.a}, b={self.b})"


    c = C(1,2)

    print(c)
    print(c.__repr__())


# `__new__` is responsible for creating new empty objects of
# the underlying class. A class method. Has some rare uses.

# `__init__` is responsible for initialzing the instance of
# the object, for example by initialzing attributes. `__new__`
# is called implicitly to create the instance of the object.

# Roughly what `type.__call__` does:

# def __call__(cls, *args, **kwargs):
#     obj = cls.__new__(cls, *args, **kwargs)
#     if isinstance(obj, cls):
#         cls.__init__(obj, *args, **kwargs)
#     return obj

# There are some special rules regarding argument handling.

# The call referenced here is actually the call in the metaclass, and
# not `__call__` defined within the class itself, which defines the
# behavior when an instance of the class is called. They are different.

# The metaclass is type(CLASS).

# https://realpython.com/python-magic-methods/#introspecting-your-objects
