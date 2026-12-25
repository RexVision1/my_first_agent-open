import unittest
from unittest.mock import patch, Mock

from shop_agent.product_tools import check_product
from shop_agent.weather_tools import get_weather


class TestProductTool(unittest.TestCase):

    def test_product_exists(self):
        result = check_product("A001")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["price"], 1200)
        self.assertEqual(result["stock"], 8)

    def test_out_of_stock(self):
        result = check_product("A002")

        self.assertEqual(result["status"], "success")
        self.assertFalse(result["available"])

    def test_product_not_found(self):
        result = check_product("A999")

        self.assertEqual(result["status"], "not_found")

    def test_normalize_product_id(self):
        result = check_product(" a003 ")

        self.assertEqual(result["product_id"], "A003")

    def test_empty_product_id(self):
        result = check_product(" ")

        self.assertEqual(result["status"], "error")


class TestWeatherTool(unittest.TestCase):

    def test_unsupported_city(self):
        result = get_weather("不存在的城市")

        self.assertEqual(result["status"], "unsupported_city")

    @patch("shop_agent.weather_tools.requests.get")
    def test_successful_api_response(self, mock_get):
        response = Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {
            "timezone": "Asia/Tokyo",
            "current": {
                "temperature_2m": 25.0,
                "relative_humidity_2m": 60,
                "weather_code": 0,
                "time": "2026-10-21T12:00",
            },
        }
        mock_get.return_value = response

        result = get_weather("大阪")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["temperature"], 25.0)
        self.assertEqual(result["humidity"], 60)
        mock_get.assert_called_once()

    @patch("shop_agent.weather_tools.requests.get")
    def test_api_timeout(self, mock_get):
        import requests

        mock_get.side_effect = requests.exceptions.Timeout()

        result = get_weather("大阪")

        self.assertEqual(result["status"], "timeout")

    @patch("shop_agent.weather_tools.requests.get")
    def test_missing_weather_data(self, mock_get):
        response = Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"current": {"temperature_2m": 20}}
        mock_get.return_value = response

        result = get_weather("大阪")

        self.assertEqual(result["status"], "error")


if __name__ == "__main__":
    unittest.main(verbosity=2)
