# from google.adk.agents import Agent

# # 練習用的模擬商品資料
# PRODUCTS = {
#     "A001": {"name": "無線滑鼠", "price": 1200, "stock": 8},
#     "A002": {"name": "機械鍵盤", "price": 3500, "stock": 0},
#     "A003": {"name": "USB-C 集線器", "price": 1800, "stock": 12},
# }


# def check_product(product_id: str) -> dict:
#     """查詢商品編號對應的價格與庫存。

#     Args:
#         product_id: 商品編號，例如 A001。
#     """
#     product = PRODUCTS.get(product_id.upper())

#     if product is None:
#         return {
#             "status": "not_found",
#             "message": "找不到指定商品",
#         }

#     return {
#         "status": "success",
#         "product_id": product_id.upper(),
#         "name": product["name"],
#         "price": product["price"],
#         "currency": "TWD",
#         "stock": product["stock"],
#         "available": product["stock"] > 0,
#         "data_source": "local_demo",
#     }


# root_agent = Agent(
#     name="shop_assistant",
#     model="gemini-2.5-flash",
#     description="商品價格與庫存查詢代理人",
#     instruction="""
# 你是一個商品查詢 AI Agent。

# 規則：
# 1. 使用者提供商品編號時，呼叫 check_product。
# 2. 根據工具結果回答價格與庫存。
# 3. 不得自行編造商品資料。
# 4. 缺貨時，明確告知使用者。
# 5. 查無商品時，不得假裝有貨。
# 6. 所有資料均為本機模擬資料，不是真實庫存。
# 7. 使用繁體中文回答。
# """,
#     tools=[check_product],
# )

# agent.py

from google.adk.agents import Agent

from .product_tools import check_product, calculate_total
from .weather_tools import get_weather

root_agent = Agent(
    name="shop_assistant",
    model="gemini-2.5-flash",
    description=("能夠查詢商品庫存與即時天氣的 AI Agent"),
    instruction="""
你是一個使用繁體中文回答的 AI Agent。

你有兩個工具：

1. check_product
   查詢商品價格與庫存。

2. get_weather
   查詢城市目前的天氣。

工作規則：

1. 使用者詢問商品時，呼叫 check_product。
2. 使用者詢問天氣時，呼叫 get_weather。
3. 同時詢問商品與天氣時，使用兩個工具。
4. 不得自行編造價格、庫存或天氣。
5. 商品資料是本機模擬資料，必須清楚標示。
6. 天氣資料必須根據 API 回傳結果回答。
7. 如果工具失敗，必須告知使用者。
8. 不得把查詢失敗當成商品缺貨。
9. 回覆時盡量簡潔、清楚。
10. 不得聲稱已執行沒有實際執行的操作。
11.使用者詢問購買總金額時,呼叫calculate_total
12.購買數量超過庫存時,必須告知庫存不足
13.calculate_total只負責試算,不代表已完成訂單
14. 只要使用者詢問商品購買總金額，必須先呼叫 calculate_total。
15. 即使購買數量是 0、負數或超過庫存,也必須呼叫 calculate_total 進行驗證。
16. 不得在未呼叫 calculate_total 的情況下，自行計算或判斷購買結果。
17. 必須根據 calculate_total 回傳的 status決定如何回答使用者。
""",
    tools=[check_product, get_weather, calculate_total],
)
