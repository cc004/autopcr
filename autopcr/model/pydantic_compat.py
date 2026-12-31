"""Pydantic 1 and 2 support shared by protocol and application models."""

import inspect
from typing import Optional

from pydantic import VERSION as PYDANTIC_VERSION
from pydantic import BaseModel as PydanticBaseModel

PYDANTIC_V2 = PYDANTIC_VERSION.split(".", 1)[0] == "2"

if PYDANTIC_V2:
    from pydantic import ConfigDict, model_validator
    from pydantic.fields import FieldInfo

    class BaseModel(PydanticBaseModel):
        """Keep the generated models' implicit nullable defaults."""
        model_config = ConfigDict(coerce_numbers_to_str=True, validate_by_name=True)

        @model_validator(mode="before")
        @classmethod
        def normalize_empty_model(cls, value):
            return {} if isinstance(value, list) and not value else value

        def __init_subclass__(cls, **kwargs):
            # Normalize annotations before Pydantic builds nested model schemas.
            annotations = inspect.get_annotations(cls)
            for name, annotation in annotations.items():
                default = cls.__dict__.get(name, ...)
                if default is None or isinstance(default, FieldInfo) and default.default is None:
                    annotations[name] = Optional[annotation]
            cls.__annotations__ = annotations
            super().__init_subclass__(**kwargs)
else:
    from pydantic.generics import GenericModel as PydanticGenericModel

    class BaseModel(PydanticBaseModel):
        class Config:
            allow_population_by_field_name = True
            smart_union = True

        def model_dump(self, **kwargs):
            return self.dict(**kwargs)

        def model_dump_json(self, **kwargs):
            return self.json(**kwargs)

        @classmethod
        def model_validate(cls, value):
            return cls.parse_obj(value)

if PYDANTIC_V2:
    GenericModel = BaseModel
else:
    class GenericModel(PydanticGenericModel, BaseModel):
        pass
