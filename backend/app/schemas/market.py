from pydantic import BaseModel


class MarketOut(BaseModel):
    id: str
    country: str
    country_code: str
    language: str | None = None
    region: str | None = None

    class Config:
        orm_mode = True
