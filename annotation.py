import sys
import typing
from annotationlib import get_annotations
from typing import Annotated

from pydantic import BaseModel, Field, PositiveInt

# https://docs.python.org/3/glossary.html#term-annotation
# https://docs.python.org/3/glossary.html#term-type-hint

# Annotations are a mechanims for attaching metadata to a variable,
# a class attribute, function parameter or return value.

# By convention, used for type hints, which specify the expected
# type of a variable, a class attribute, or a function parameter or
# return value

# Annotations can also be used to attach other metadata, which
# can be used by tools during runtime.

# Annotations are lazily evaluated to reduce overhead, and to
# prevent referencing issues.

# ---

var: Annotated[int, "extra"] = 1  # Reads as `int`

# Annotations are stored in special dictionary `__annotations__`
# whose location depend on the type of object.


# For module variables we need to use `typing.get_type_hints()`.
variable: Annotated[int, "metadata"] = 0

print(typing.get_type_hints(sys.modules[__name__], include_extras=True))


# For objects, functions and classes use `annotationlib.get_annotations()`.
def function(foo: int) -> Annotated[str, "metadata"]:
    return ""


print(get_annotations(function))

# ---

# Pydantic is built around annotations. At runtime, the annotations
# are converted into validation and serilization rules.

# It's Pydantic's BaseModel that's responsible for parsing the type
# annotations.

# Pydantic uses `Field` to build `FieldInfo` objects to hold annotation
# information, rather than simple stringe.


class UserInput(BaseModel):
    input_value_1: PositiveInt  # Annotated[int, annotated_types.Gt(0)]
    input_value_2: Annotated[int, Field(gt=0)]
    input_value_3: str

print(typing.get_type_hints(UserInput, include_extras=True))

# FastAPI also uses functoin annotations to decide where each parameter
# comes from, path or query, and how to validate them.

# @app.get("/items/{item_id}")
# def read(
#     item_id: Annotated[int, Path(ge=1)],
#     q: Annotated[str | None, Query(max_length=10)] = None,
# ): ...


# What are the special methods that are always available?
