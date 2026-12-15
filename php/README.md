# Crawlora NetShort API client for PHP (`crawlora/netshort`)

This PHP package calls Crawlora's hosted NetShort API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering short-drama discovery, search, genres, labels, rankings, and public title details. It does not call or scrape NetShort directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-pricing)

## Install

```sh
composer require crawlora/netshort
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Netshort\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("netshort-search", ['query' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported NetShort API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-netshort). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-netshort/blob/main/docs/usage.md).
