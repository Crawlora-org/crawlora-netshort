# Crawlora NetShort API client for Ruby (`crawlora-netshort`)

This Ruby gem calls Crawlora's hosted NetShort API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering short-drama discovery, search, genres, labels, rankings, and public title details; it does not call or scrape NetShort directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-pricing)

## Install

```ruby
gem "crawlora-netshort"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/netshort"

client = Crawlora::Netshort::Client.new
result = client.request("netshort-search", JSON.parse("{\"query\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Netshort::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported NetShort API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-netshort) for account setup, the API operation reference, and release history.
