from datetime import datetime
from typing import Annotated, Any

from pydantic import AliasChoices, BaseModel, Field

from .base_model import BaseModelForFieldsSchema
from .common import CustomFieldsValueSchema, TagSchema


class LeadContactSchema(BaseModel):
    id: int
    is_main: bool


class LeadLossReasonSchema(BaseModel):
    id: int
    name: str
    sort: int
    created_at: datetime
    updated_at: datetime


class LeadCompanySchema(BaseModel):
    id: int


class LeadEmbeddedSchema(BaseModel):
    tags: list[TagSchema] = []
    companies: list[LeadCompanySchema] = []
    contacts: list[LeadContactSchema] = []
    loss_reason: list[LeadLossReasonSchema] = []


class LeadSchema(BaseModelForFieldsSchema):
    id: int | None = None
    name: str | None = None
    price: int | None = None
    responsible_user_id: int | None = None
    group_id: int | None = None
    status_id: int | None = None
    old_status_id: int | None = None
    pipeline_id: int | None = None
    # loss_reason_id: Optional[int] = None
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
    closed_at: Annotated[datetime | None, Field(exclude=True)] = None
    closest_task_at: Annotated[datetime | None, Field(exclude=True)] = None
    is_deleted: bool | None = None
    custom_fields_values: Annotated[
        list[CustomFieldsValueSchema] | None,
        Field(validation_alias=AliasChoices("custom_fields", "custom_fields_values")),
    ] = None
    score: float | None = None
    account_id: int | None = None
    labor_cost: float | None = None
    embedded: Annotated[
        LeadEmbeddedSchema | None,
        Field(alias="_embedded", serialization_alias="_embedded"),
    ] = None
    contacts: Annotated[list[LeadContactSchema], Field(exclude=True)] = []
    tags: Annotated[list[TagSchema], Field(exclude=True)] = []
    loss_reason: Annotated[list[LeadLossReasonSchema], Field(exclude=True)] = []

    def model_post_init(self, __context: Any) -> None:
        if self.embedded:
            self.contacts = self.embedded.contacts
            self.loss_reason = self.embedded.loss_reason
            self.tags = self.embedded.tags
        super().model_post_init(__context)
