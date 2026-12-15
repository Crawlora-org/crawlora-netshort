# NetShort API endpoint reference and client usage

This reference lists all 10 public NetShort API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/netshort`, `crawlora-netshort`, and `crawlora-netshort` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape NetShort locally; Crawlora is independent from and not endorsed by NetShort or its owners.

The package tracks the public API contract revision `sha256:34c02ce7e2735f61bbe48f177cd28bebb770fa7e348fab83d84b5b59de806e31` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `netshort`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `browse` | `browse` | `netshort.browse` | `GET /netshort/browse` | `language` (query, optional; values: `en`, `ar`, `cn`, `de`, `es`, `fr`, `hi`, `id`, `it`, `ja`, `ko`, `ms`, `pt`, `th`, `tr`, `vi`, `zh`), `page` (query, optional) | List one page of NetShort's browse index |
| `genres` | `genres` | `netshort.genres` | `GET /netshort/genres` | `language` (query, optional; values: `en`, `ar`, `cn`, `de`, `es`, `fr`, `hi`, `id`, `it`, `ja`, `ko`, `ms`, `pt`, `th`, `tr`, `vi`, `zh`) | List NetShort's label taxonomy |
| `home` | `home` | `netshort.home` | `GET /netshort/home` | `language` (query, optional; values: `en`, `ar`, `cn`, `de`, `es`, `fr`, `hi`, `id`, `it`, `ja`, `ko`, `ms`, `pt`, `th`, `tr`, `vi`, `zh`) | Get NetShort's home shelves |
| `hot` | `hot` | `netshort.hot` | `GET /netshort/hot` | `language` (query, optional; values: `en`, `ar`, `cn`, `de`, `es`, `fr`, `hi`, `id`, `it`, `ja`, `ko`, `ms`, `pt`, `th`, `tr`, `vi`, `zh`), `page` (query, optional) | List one page of NetShort's hot-series index |
| `label` | `label` | `netshort.label` | `GET /netshort/label` | `label_id` (query, required), `name` (query, required), `page` (query, optional) | List one page of a NetShort label listing |
| `plots` | `plots` | `netshort.plots` | `GET /netshort/plots` | `language` (query, optional; values: `en`, `ar`, `cn`, `de`, `es`, `fr`, `hi`, `id`, `it`, `ja`, `ko`, `ms`, `pt`, `th`, `tr`, `vi`, `zh`), `page` (query, optional) | List one page of NetShort's whole catalogue |
| `popularLabels` | `popular_labels` | `netshort.popular_labels` | `GET /netshort/popular-labels` | `language` (query, optional; values: `en_US`, `zh_TW`, `ja_JP`, `ko_KR`, `es_ES`, `th_TH`, `id_ID`, `pt_PT`, `zh_CN`, `it_IT`, `de_DE`, `fr_FR`, `tr_TR`, `ms_MY`, `ar_AE`, `vi_VN`, `hi_IN`) | List NetShort's popular labels |
| `search` | `search` | `netshort.search` | `GET /netshort/search` | `query` (query, required), `page` (query, optional), `page_size` (query, optional), `language` (query, optional; values: `en_US`, `zh_TW`, `ja_JP`, `ko_KR`, `es_ES`, `th_TH`, `id_ID`, `pt_PT`, `zh_CN`, `it_IT`, `de_DE`, `fr_FR`, `tr_TR`, `ms_MY`, `ar_AE`, `vi_VN`, `hi_IN`) | Search NetShort's catalogue by keyword |
| `title` | `title` | `netshort.title` | `GET /netshort/title` | `title_id` (query, required), `slug` (query, optional) | Get one NetShort title with its episode window |
| `toplist` | `toplist` | `netshort.toplist` | `GET /netshort/toplist` | `board` (query, required; values: `trending-short-dramas`, `new-short-drama-releases`, `recommended-short-dramas`, `exclusive-original-short-dramas`) | List one NetShort toplist board |

## Client forms

- JavaScript: import `NetShortClient` (also exported as `Client`) from `@crawlora-org/netshort`; use `new NetShortClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `NetShortClient` (also exported as `Client`) from `crawlora_netshort`; use `with NetShortClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncNetShortClient`, used with `async with` and `await`.
- Rust: add `crawlora-netshort` with Cargo; import `Client` and the generated operation parameter struct, then call `client.netshort.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-netshort/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
