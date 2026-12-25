# test_tools.py

from shop_agent.product_tools import check_product
from shop_agent.weather_tools import get_weather


def main():
    print("=== 商品查詢測試 ===")

    for product_id in ["A001", "A002", "A999", " a003 "]:
        result = check_product(product_id)
        print(product_id, result)

    print("\n=== 天氣查詢測試 ===")

    for city in ["大阪", "東京", "不存在的城市"]:
        result = get_weather(city)
        print(city, result)


if __name__ == "__main__":
    main()
