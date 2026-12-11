from typing import Annotated, Any

from pydantic import BaseModel, Field


class StatusSchema(BaseModel):
    id: int
    name: str
    sort: int
    is_editable: bool
    pipeline_id: int
    color: str
    type: int
    account_id: int


class PipelineEmbeddedSchema(BaseModel):
    statuses: list[StatusSchema]


class PipelineSchema(BaseModel):
    id: int
    name: str
    sort: int
    is_main: bool
    is_unsorted_on: bool
    is_archive: bool
    account_id: int
    embedded: Annotated[PipelineEmbeddedSchema | None, Field(alias="_embedded")] = None
    statuses: list[StatusSchema] = []

    def model_post_init(self, __context: Any) -> None:
        if self.embedded and self.embedded.statuses:
            self.statuses = self.embedded.statuses
        super().model_post_init(__context)
