from fastapi import FastAPI
import uvicorn

from models import ProductModel

app = FastAPI()

products = [
    {
        "id": 1,
        "name": "Пылесос Tefal",
        "price": 7000.0,
        "quantity": 10,
        "unit": "шт",
        "supplier": "Tefal"
    },
    {
        "id": 2,
        "name": "Телевизор Samsung",
        "price": 50000.0,
        "quantity": 5,
        "unit": "шт",
        "supplier": "Samsung"
    },
    {
        "id": 3,
        "name": "Фен Dyson",
        "price": 30000.0,
        "quantity": 0,
        "unit": "шт",
        "supplier": "Dyson"
    }
]


@app.get("/", summary="Главная ручка")
def main():
    return "Добро пожаловать в приложение для складского учета!"


@app.get("/products", tags=["GET-запросы"], summary="Получить список продуктов на складе",
         description="Получение списка продуктов")
def get_products():
    try:
        return products
    except Exception as e:
        return {"error": str(e)}


@app.get("/products/{product_id}", tags=["GET-запросы"], summary="Получить продукт по ID",
         description="Получение информации о продукте по его ID")
def get_product_by_id(product_id: int):
    try:
        for product in products:
            if product["id"] == product_id:
                return product
        return {"error": "Продукт не найден"}
    except Exception as e:
        return {"error": str(e)}


@app.post("/products", tags=["POST-запросы"], summary="Добавить новый продукт",
          description="Добавление нового продукта в список")
def post_product(product: ProductModel):
    try:
        product_to_add = {
            "id": len(products) + 1,
            "name": product.name,
            "price": product.price,
            "quantity": product.quantity,
            "unit": product.unit,
            "supplier": product.supplier,
        }
        products.append(product_to_add)
        return {"message": "Продукт успешно добавлен", "product": product_to_add}
    except Exception as e:
        return {"error": str(e)}


@app.patch("/products/{product_id}", tags=["PATCH-запросы"], summary="Обновить информацию о продукте",
           description="Обновление информации о продукте по его ID")
def patch_product(product_id: int, product: ProductModel):
    try:
        for existing_product in products:
            if existing_product["id"] == product_id:
                existing_product["name"] = product.name
                existing_product["price"] = product.price
                existing_product["quantity"] = product.quantity
                existing_product["unit"] = product.unit
                existing_product["supplier"] = product.supplier
                return {"message": "Продукт обновлен", "product": existing_product}
    except Exception as e:
        return {"error": str(e)}


@app.delete("/products/{product_id}", tags=["DELETE-запросы"], summary="Удалить продукт",
            description="Удаление продукта из списка по его ID")
def delete_product(product_id: int):
    try:
        for existing_product in products:
            if existing_product["id"] == product_id:
                products.remove(existing_product)
                return {"message": "Продукт удален", "product": existing_product}
        return {"error": "Продукт не найден"}
    except Exception as e:
        return {"error": str(e)}


if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)
