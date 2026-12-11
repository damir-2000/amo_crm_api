from datetime import datetime
from typing import Annotated, TypeVar

from pydantic import AliasChoices, BaseModel, BeforeValidator, Field


class ValueItemSchema(BaseModel):
    file_uuid: str
    version_uuid: str
    file_name: str
    file_size: int
    is_deleted: bool


class ValueSchema(BaseModel):
    value: bool | int | float | str | ValueItemSchema | None = None
    subtype: str | None = None
    enum_id: Annotated[
        int | None,
        Field(validation_alias=AliasChoices("enum_id", "enum")),
    ] = None
    enum_code: Annotated[
        str | None,
        Field(validation_alias=AliasChoices("enum_code", "code"), exclude=True),
    ] = None


class CustomFieldsValueSchema(BaseModel):
    field_id: Annotated[
        int | None, Field(validation_alias=AliasChoices("id", "field_id"))
    ] = None
    field_name: Annotated[
        str | None, Field(validation_alias=AliasChoices("name", "field_name"))
    ] = None
    field_code: Annotated[
        str | None, Field(validation_alias=AliasChoices("code", "field_code"))
    ] = None
    field_type: str | None = None
    values: Annotated[
        ValueSchema | list[ValueSchema] | None,
        BeforeValidator(
            lambda x: (
                [
                    (
                        ValueSchema(**i)
                        if isinstance(i, dict)
                        else i
                        if isinstance(i, ValueSchema)
                        else ValueSchema(value=i)
                    )
                    for i in x
                ]
                if isinstance(x, list)
                else x
            )
        ),
    ] = None


K = TypeVar("K")


class EmbeddedSchema[K](BaseModel):
    objects: Annotated[
        list[K],
        Field(
            validation_alias=AliasChoices(
                "leads",
                "contacts",
                "pipelines",
                "statuses",
                "custom_fields",
                "users",
                "links",
                "loss_reasons",
                "tags",
                "notes",
            )
        ),
    ] = []


class listModelSchema[K](BaseModel):
    page: Annotated[int | None, Field(alias="_page")] = None
    embedded: Annotated[EmbeddedSchema[K], Field(alias="_embedded")]


class UpdateResponseSchema(BaseModel):
    id: int
    updated_at: datetime


class ComplexCreateResponseSchema(BaseModel):
    id: int | None = None
    contact_id: int | None = None
    company_id: int | None = None
    merged: bool | None = None


class TagSchema(BaseModel):
    id: int
    name: str | None = None
    color: Annotated[str | None, Field(exclude=True)] = None
