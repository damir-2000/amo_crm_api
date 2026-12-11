from pydantic import BaseModel


class MetadataSchema(BaseModel):
    quantity: int | None = None
    catalog_id: int | None = None
    main_contact: bool | None = None
    price_id: int | None = None


class LinkSchema(BaseModel):
    to_entity_id: int
    to_entity_type: str
    metadata: MetadataSchema | None
    entity_id: int | None = None
    entity_type: str | None = None
