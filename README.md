# my_first_agent

A small Google ADK agent for simulated shop inventory and weather questions. The agent is named `shop_assistant`, uses the hard-coded model `gemini-2.5-flash`, and registers three tools: `check_product`, `calculate_total`, and `get_weather`.

## What this clean copy contains

- `shop_agent/agent.py`: the ADK `root_agent` and its instructions.
- `shop_agent/product_tools.py`: local demonstration products and price/stock/total calculations. The products are examples only, not a real inventory or order system.
- `shop_agent/weather_tools.py`: weather lookup through the public Open-Meteo API for Osaka, Tokyo, Taipei, and Hsinchu.
- `test_agent_tools.py`: `unittest` tests with mocked weather responses; `test_tools.py` is a manual demonstration script.
- `LICENSE`: Apache License 2.0.

There is no `requirements.txt`, lock file, or pinned dependency version in this repository.

## Installation

The existing README specifies Python 3.10 or later. Create a virtual environment and install the two packages imported by the code:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install google-adk requests
```

On Windows, activate the environment with `.venv\Scripts\activate` instead. Dependency versions are not pinned, so check compatibility with your ADK installation before running the agent.

## Start the agent

From the repository root, use the ADK command documented by the project:

```sh
adk run shop_agent
```

The `adk` executable must be available in the activated environment. Do not run `agent.py` as a standalone script: it uses package-relative imports and defines the ADK agent rather than a command-line entry point.

Google ADK/model authentication is separate from this repository. No API key, credential file, or `.env` example is included. Configure ADK authentication according to your ADK installation and authorize any external model calls before use.

## Configuration and data

- Product IDs are `A001`, `A002`, and `A003`; prices are in TWD and stock is simulated.
- Weather supports only `大阪`, `東京`, `台北`, and `新竹`. Other city names return `unsupported_city` without making a request.
- Weather requests use Open-Meteo with a 10-second timeout. The agent/model provider may also require network access and authentication; this repository does not provide an offline mode for the ADK model.
- `.env`, credentials, keys, databases, logs, and local ADK state are ignored by `.gitignore`. Do not add secrets to the README or commit them.

## Tool behavior and errors

`check_product` returns `success`, `not_found`, or `error`. Product IDs are trimmed and uppercased. `calculate_total` requires an integer quantity greater than zero, an existing product, and sufficient stock; it is only an estimate, not an order.

Weather returns `success`, `unsupported_city`, `timeout`, `http_error`, `network_error`, `invalid_json`, or `error` for empty/incomplete responses. A failed weather request is not evidence of product stock or availability.

The insufficient-stock response in `product_tools.py` currently contains the literal value `"requested_quantity": "quantity"` and the misspelled key `avaliable_stock`; do not rely on those fields as a correct quantity report.

## Tests

The automated test file uses `unittest` and mocks `requests.get` for weather cases. From the repository root, the discovery command is:

```sh
python -m unittest discover -v
```

In the current environment, this command did not run the test cases successfully: test discovery produced three import errors because `shop_agent/__init__.py` imports `agent.py`, which requires the unavailable `google` package (`ModuleNotFoundError: No module named 'google'`). Install the documented dependencies in a suitable environment before treating this as a test run.

`python test_tools.py` is a separate manual script. It calls the real weather API for supported cities, so it requires network access and was not run during this documentation update.

## Common errors

- `ModuleNotFoundError: No module named 'google'`: install `google-adk`; package import also initializes the ADK agent through `shop_agent/__init__.py`.
- `ModuleNotFoundError: requests`: install `requests` in the same environment.
- `unsupported_city`: use one of the four configured city names.
- `timeout`, `http_error`, or `network_error`: check network access and the Open-Meteo response; do not substitute simulated weather data.
- Invalid product ID, empty ID, non-integer quantity, quantity zero/negative, or quantity above stock: the corresponding tool returns an error/`insufficient_stock` result.
- ADK authentication or model errors: configure the external ADK/model provider separately; no credential is stored in this repository.

## License and third-party notices

The project license is **Apache License 2.0**; see `LICENSE`.

`google-adk` and `requests` are third-party packages with their own licenses and notices (both are commonly distributed under Apache License 2.0). Open-Meteo is an external service, not a bundled library; its service terms and attribution requirements apply. Review the installed package metadata and the service terms before redistribution or use. No third-party license or credential is granted by this README.

## Limitations

This is a demonstration agent, not a production shop system. Inventory, prices, stock, and totals are simulated; weather is external and can fail; the ADK model can send prompts to an external provider. There is no persistent database, order placement, payment, authentication, or automated test success claim in this clean copy.
