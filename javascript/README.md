# @crawlora-org/netshort — NetShort API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted NetShort API.
It exposes 10 API endpoints for short-drama discovery, search, genres, labels, rankings, and public title details through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-homepage). It does not run a browser or scrape NetShort locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by NetShort or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-pricing)

## Install

```sh
npm install @crawlora-org/netshort
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { NetShortClient } from "@crawlora-org/netshort";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new NetShortClient({ apiKey });
const result1 = await client.home({});
console.log(result1);
const result2 = await client.search({ query: "romance" });
console.log(result2);
```

The client also exports `Client` as an alias for `NetShortClient`. Operation
methods are available directly in camelCase and through the `netshort`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-netshort/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported NetShort API endpoints

This package exposes each route below as a direct method and through the `netshort` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
