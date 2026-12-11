from datetime import datetime
from typing import Annotated, Any

from pydantic import AliasChoices, BaseModel, Field

from .base_model import BaseModelForFieldsSchema, MultiTextField
from .common import CustomFieldsValueSchema, TagSchema, ValueSchema


class ContactLeadSchema(BaseModel):
    id: int


class ContactEmbeddedSchema(BaseModel):
    tags: list[TagSchema] = []
    leads: list[ContactLeadSchema] = []
    companies: list = []


class ContactSchema(BaseModelForFieldsSchema):
    id: int | None = None
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    responsible_user_id: int | None = None
    group_id: int | None = None
    created_by: Annotated[
        int | None,
        Field(
            validation_alias=AliasChoices("created_by", "created_user_id"), exclude=True
        ),
    ] = None
    updated_by: Annotated[
        int | None,
        Field(
            validation_alias=AliasChoices("updated_by", "modified_user_id"),
            exclude=True,
        ),
    ] = None
    created_at: Annotated[datetime | None, Field(exclude=True)] = None
    updated_at: Annotated[datetime | None, Field(exclude=True)] = None
    closest_task_at: Annotated[datetime | None, Field(exclude=True)] = None
    is_deleted: bool | None = None
    is_unsorted: bool | None = None
    custom_fields_values: Annotated[
        list[CustomFieldsValueSchema] | None,
        Field(validation_alias=AliasChoices("custom_fields", "custom_fields_values")),
    ] = None
    account_id: int | None = None
    embedded: Annotated[
        ContactEmbeddedSchema | None,
        Field(alias="_embedded", serialization_alias="_embedded"),
    ] = None
    leads: Annotated[
        list[ContactLeadSchema],
        Field(validation_alias=AliasChoices("leads", "linked_leads_id")),
        Field(exclude=True),
    ] = []
    tags: Annotated[list[TagSchema], Field(exclude=True)] = []
    contact_type: str | None = None
    phone: Annotated[
        list[ValueSchema] | None,
        MultiTextField(field_code="PHONE"),
        Field(exclude=True),
    ] = None
    email: Annotated[
        list[ValueSchema] | None,
        MultiTextField(field_code="EMAIL"),
        Field(exclude=True),
    ] = None

    def model_post_init(self, __context: Any) -> None:
        if self.embedded and self.embedded.leads:
            self.leads = self.embedded.leads
            self.tags = self.embedded.tags
        super().model_post_init(__context)
