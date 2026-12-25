# product_tools.py

PRODUCTS = {
    "A001": {"name": "無線滑鼠", "price": 1200, "stock": 8},
    "A002": {"name": "機械鍵盤", "price": 3500, "stock": 0},
    "A003": {"name": "USB-C 集線器", "price": 1800, "stock": 12},
}


def check_product(product_id: str) -> dict:
    """依照商品編號查詢模擬商品價格與庫存。

    Args:
        product_id: 商品編號，例如 A001。
    """

    if not isinstance(product_id, str):
        return {"status": "error", "message": "商品編號必須是文字"}

    product_id = product_id.strip().upper()

    if not product_id:
        return {"status": "error", "message": "商品編號不能為空"}

    product = PRODUCTS.get(product_id)

    if product is None:
        return {
            "status": "not_found",
            "product_id": product_id,
            "message": "找不到這個商品",
        }

    return {
        "status": "success",
        "product_id": product_id,
        "name": product["name"],
        "price": product["price"],
        "currency": "TWD",
        "stock": product["stock"],
        "available": product["stock"] > 0,
        "source": "local_demo",
    }


def calculate_total(product_id: str, quantity: int) -> dict:
    """計算商品的購買總金額。

    Args:
        product_id: 商品編號,例如 A001。
        quantity:購買數量,例如 3。
    """
    if type(quantity) is not int:
        return {"status": "error", "message": "購買數量必須是整數"}
    if quantity <= 0:
        return {"status": "error", "message": "購買數量必須大於0"}
    product = check_product(product_id)

    if product["status"] != "success":
        return {"status": "error", "message": "商品不存在或查詢失敗"}
    if quantity > product["stock"]:
        return{"status": "insufficient_stock", "message": "庫存不足", "requested_quantity": "quantity", "avaliable_stock": product["stock"]}

    total = product["price"] * quantity

    return{"status": "success", "product_id": product["product_id"], "name": product["name"], "unit_price": product["price"], "quantity": quantity, "total": total, "currency": "TWD", "source": "local_demo"}

