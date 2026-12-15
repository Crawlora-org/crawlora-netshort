# Crawlora NetShort JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| netshort | `netshort.browse` | `netshort-browse` | `GET /netshort/browse` | `language` (query "en" \| "ar" \| "cn" \| "de" \| "es" \| "fr" \| "hi" \| "id" \| "it" \| "ja" \| "ko" \| "ms" \| "pt" \| "th" \| "tr" \| "vi" \| "zh")<br>`page` (query number) | `ApiKeyAuth` | `NetshortBrowseResponse` |  |
| netshort | `netshort.genres` | `netshort-genres` | `GET /netshort/genres` | `language` (query "en" \| "ar" \| "cn" \| "de" \| "es" \| "fr" \| "hi" \| "id" \| "it" \| "ja" \| "ko" \| "ms" \| "pt" \| "th" \| "tr" \| "vi" \| "zh") | `ApiKeyAuth` | `NetshortGenresResponse` |  |
| netshort | `netshort.home` | `netshort-home` | `GET /netshort/home` | `language` (query "en" \| "ar" \| "cn" \| "de" \| "es" \| "fr" \| "hi" \| "id" \| "it" \| "ja" \| "ko" \| "ms" \| "pt" \| "th" \| "tr" \| "vi" \| "zh") | `ApiKeyAuth` | `NetshortHomeResponse` |  |
| netshort | `netshort.hot` | `netshort-hot` | `GET /netshort/hot` | `language` (query "en" \| "ar" \| "cn" \| "de" \| "es" \| "fr" \| "hi" \| "id" \| "it" \| "ja" \| "ko" \| "ms" \| "pt" \| "th" \| "tr" \| "vi" \| "zh")<br>`page` (query number) | `ApiKeyAuth` | `NetshortHotResponse` |  |
| netshort | `netshort.label` | `netshort-label` | `GET /netshort/label` | `label_id` (query string required)<br>`name` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `NetshortLabelResponse` |  |
| netshort | `netshort.plots` | `netshort-plots` | `GET /netshort/plots` | `language` (query "en" \| "ar" \| "cn" \| "de" \| "es" \| "fr" \| "hi" \| "id" \| "it" \| "ja" \| "ko" \| "ms" \| "pt" \| "th" \| "tr" \| "vi" \| "zh")<br>`page` (query number) | `ApiKeyAuth` | `NetshortPlotsResponse` |  |
| netshort | `netshort.popularLabels` | `netshort-popular-labels` | `GET /netshort/popular-labels` | `language` (query "en_US" \| "zh_TW" \| "ja_JP" \| "ko_KR" \| "es_ES" \| "th_TH" \| "id_ID" \| "pt_PT" \| "zh_CN" \| "it_IT" \| "de_DE" \| "fr_FR" \| "tr_TR" \| "ms_MY" \| "ar_AE" \| "vi_VN" \| "hi_IN") | `ApiKeyAuth` | `NetshortPopularLabelsResponse` |  |
| netshort | `netshort.search` | `netshort-search` | `GET /netshort/search` | `query` (query string required)<br>`page` (query number)<br>`page_size` (query number)<br>`language` (query "en_US" \| "zh_TW" \| "ja_JP" \| "ko_KR" \| "es_ES" \| "th_TH" \| "id_ID" \| "pt_PT" \| "zh_CN" \| "it_IT" \| "de_DE" \| "fr_FR" \| "tr_TR" \| "ms_MY" \| "ar_AE" \| "vi_VN" \| "hi_IN") | `ApiKeyAuth` | `NetshortSearchResponse` |  |
| netshort | `netshort.title` | `netshort-title` | `GET /netshort/title` | `title_id` (query string required)<br>`slug` (query string) | `ApiKeyAuth` | `NetshortTitleResponse` |  |
| netshort | `netshort.toplist` | `netshort-toplist` | `GET /netshort/toplist` | `board` (query "trending-short-dramas" \| "new-short-drama-releases" \| "recommended-short-dramas" \| "exclusive-original-short-dramas" required) | `ApiKeyAuth` | `NetshortToplistResponse` |  |
