from pydantic import BaseModel

class CategoryOut(BaseModel):
    id: int
    name: str
    icon_name: str | None = None
    slug: str

    class Config:
        from_attributes = True
