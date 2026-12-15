# NetShort clients for Crawlora

Official Crawlora client packages for the hosted NetShort API. Access 10 API endpoints covering short-drama discovery, search, genres, labels, rankings, and public title details from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape NetShort locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by NetShort or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/netshort`](javascript/README.md)
- Python: [`crawlora-netshort`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-netshort`](go.mod)
- Ruby: [`crawlora-netshort`](ruby/README.md)
- Java: [`net.crawlora:crawlora-netshort:0.1.0`](java/README.md)
- PHP: [`crawlora/netshort`](php/README.md)
- Rust: [`crawlora-netshort`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public NetShort API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
