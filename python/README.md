# crawlora-netshort — NetShort API client for Python

Python client for Crawlora's hosted NetShort API. It exposes 10 API endpoints covering short-drama discovery, search, genres, labels, rankings, and public title details. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-homepage); the package does not run a browser or scrape
NetShort locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
NetShort or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-pricing)

## Install

```sh
python -m pip install crawlora-netshort
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_netshort import NetShortClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with NetShortClient(api_key=api_key) as client:
    result_1 = client.home()
    print(result_1)
    result_2 = client.search(query='romance')
    print(result_2)
```

The package also exports `Client` as an alias for `NetShortClient`. Operation
methods are available directly in snake_case and through the `netshort`
group. The async package client is `AsyncNetShortClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-netshort/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_netshort import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.home()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-netshort/blob/main/examples/python.py) for a complete usage example.

## Supported NetShort API endpoints

This package exposes every route below through direct snake_case methods and the `netshort` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/netshort/browse` | `netshort-browse` | List one page of NetShort's browse index |
| `GET` | `/netshort/genres` | `netshort-genres` | List NetShort's label taxonomy |
| `GET` | `/netshort/home` | `netshort-home` | Get NetShort's home shelves |
| `GET` | `/netshort/hot` | `netshort-hot` | List one page of NetShort's hot-series index |
| `GET` | `/netshort/label` | `netshort-label` | List one page of a NetShort label listing |
| `GET` | `/netshort/plots` | `netshort-plots` | List one page of NetShort's whole catalogue |
| `GET` | `/netshort/popular-labels` | `netshort-popular-labels` | List NetShort's popular labels |
| `GET` | `/netshort/search` | `netshort-search` | Search NetShort's catalogue by keyword |
| `GET` | `/netshort/title` | `netshort-title` | Get one NetShort title with its episode window |
| `GET` | `/netshort/toplist` | `netshort-toplist` | List one NetShort toplist board |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
