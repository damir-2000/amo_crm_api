from datetime import datetime
from enum import StrEnum
from typing import Annotated, Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    Field,
    NonNegativeInt,
)

type CashierStatus = Literal["created", "shown", "canceled"]


class NoteTypeEnum(StrEnum):
    COMMON = "common"
    CALL_IN = "call_in"
    CALL_OUT = "call_out"
    SERVICE_MESSAGE = "service_message"
    EXTENDED_SERVICE_MESSAGE = "extended_service_message"
    MESSAGE_CASHIER = "message_cashier"
    GEOLOCATION = "geolocation"
    SMS_IN = "sms_in"
    SMS_OUT = "sms_out"
    ATTACHMENT = "attachment"


class NoteParamsSchema(BaseModel):
    """Общая модель params для всех типов примечаний."""

    text: str | None = None

    # call_in / call_out
    uniq: UUID | None = None
    duration: NonNegativeInt | None = Field(
        default=None, description="Длительность звонка, сек"
    )
    source: str | None = None
    link: str | None = None
    phone: str | None = None  # также sms_in / sms_out
    call_responsible: int | str | None = Field(
        default=None,
        description="call_in — имя (str), call_out — ID пользователя (int)",
    )
    # call_result:str | None = None
    call_status: int | None = None

    # service_message / extended_service_message
    service: str | None = None

    # message_cashier
    status: CashierStatus | None = None

    # geolocation
    address: str | None = None
    longitude: str | None = Field(default=None, description="Долгота")
    latitude: str | None = Field(default=None, description="Широта")

    # attachment
    version_uuid: UUID | None = Field(
        default=None, description="Версия файла; если не передана — последняя"
    )
    file_uuid: UUID | None = None
    file_name: str | None = Field(
        default=None, description="Название файла в примечании"
    )


class NoteSchema(BaseModel):
    """Примечание amoCRM."""

    id: int | None = None
    entity_id: int
    created_by: int | None = None
    updated_by: int | None = None
    created_at: Annotated[datetime | None, Field(exclude=True)] = None
    updated_at: Annotated[datetime | None, Field(exclude=True)] = None
    responsible_user_id: int | None = None
    group_id: int | None = None
    note_type: NoteTypeEnum
    params: NoteParamsSchema
    account_id: int | None = None
