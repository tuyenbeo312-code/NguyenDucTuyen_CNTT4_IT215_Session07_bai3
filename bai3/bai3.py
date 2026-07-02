from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0},
]
orders_db = []


class OrderRequest(BaseModel):
    product_id: int
    quantity: int


@app.post("/orders", status_code=status.HTTP_201_CREATED)
def create_order(order_req: OrderRequest):
    if order_req.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số lượng mua phải lớn hơn 0",
        )

    target_product = None
    for product in products_db:
        if product["id"] == order_req.product_id:
            target_product = product
            break

    if not target_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Sản phẩm không tồn tại"
        )

    if order_req.quantity > target_product["stock"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sản phẩm không đủ số lượng trong kho",
        )

    target_product["stock"] -= order_req.quantity

    new_order = {
        "order_id": len(orders_db) + 1,
        "product_id": target_product["id"],
        "product_name": target_product["name"],
        "quantity": order_req.quantity,
        "total_price": target_product["price"] * order_req.quantity,
    }

    orders_db.append(new_order)

    return {"message": "Tạo đơn hàng thành công", "order": new_order}
