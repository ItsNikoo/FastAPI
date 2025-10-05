from pydantic import BaseModel, field_validator, ValidationInfo, Field


class ProductModel(BaseModel):
    name: str
    price: float = Field(gt=0, description="Цена должна быть больше 0")
    quantity: int = Field(ge=0, description="Количество не может быть отрицательным")
    unit: str
    supplier: str
