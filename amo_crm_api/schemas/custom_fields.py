from typing import Any

from pydantic import BaseModel


class EnumSchema(BaseModel):
    id: int
    value: str
    sort: int
    code: str | None = None


class RequiredStatusSchema(BaseModel):
    pipeline_id: int
    status_id: int


class CustomFieldSchema(BaseModel):
    id: int
    name: str
    type: str
    account_id: int
    code: str | None
    sort: int
    is_api_only: bool
    enums: list[EnumSchema] = []
    group_id: str | None
    required_statuses: list[RequiredStatusSchema]
    is_deletable: bool
    is_predefined: bool
    entity_type: str
    tracking_callback: Any
    remind: str | None
    triggers: list
    currency: Any
    hidden_statuses: list
    chained_lists: Any
