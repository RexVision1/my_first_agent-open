# my_first_agent

## Installation

Install Python 3.10 or later, then create a virtual environment and install the dependencies:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install google-adk requests
```

## Usage

Run the agent with Google ADK from this directory:

```sh
adk run shop_agent
```

The agent provides simulated product lookup and total-calculation tools, plus weather lookups through the public Open-Meteo API. Network access is required for weather lookups.
