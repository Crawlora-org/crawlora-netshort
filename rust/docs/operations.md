# Crawlora NetShort Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| netshort | `netshort.browse` | `netshort-browse` | `GET /netshort/browse` | `language` (query String enum{en, ar, cn, de, es, fr, hi, id, it, ja, ko, ms, pt, th, tr, vi, zh})<br>`page` (query i64) | `ApiKeyAuth` | `NetshortBrowseResponse` |  |
| netshort | `netshort.genres` | `netshort-genres` | `GET /netshort/genres` | `language` (query String enum{en, ar, cn, de, es, fr, hi, id, it, ja, ko, ms, pt, th, tr, vi, zh}) | `ApiKeyAuth` | `NetshortGenresResponse` |  |
| netshort | `netshort.home` | `netshort-home` | `GET /netshort/home` | `language` (query String enum{en, ar, cn, de, es, fr, hi, id, it, ja, ko, ms, pt, th, tr, vi, zh}) | `ApiKeyAuth` | `NetshortHomeResponse` |  |
| netshort | `netshort.hot` | `netshort-hot` | `GET /netshort/hot` | `language` (query String enum{en, ar, cn, de, es, fr, hi, id, it, ja, ko, ms, pt, th, tr, vi, zh})<br>`page` (query i64) | `ApiKeyAuth` | `NetshortHotResponse` |  |
| netshort | `netshort.label` | `netshort-label` | `GET /netshort/label` | `label_id` (query String required)<br>`name` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `NetshortLabelResponse` |  |
| netshort | `netshort.plots` | `netshort-plots` | `GET /netshort/plots` | `language` (query String enum{en, ar, cn, de, es, fr, hi, id, it, ja, ko, ms, pt, th, tr, vi, zh})<br>`page` (query i64) | `ApiKeyAuth` | `NetshortPlotsResponse` |  |
| netshort | `netshort.popular_labels` | `netshort-popular-labels` | `GET /netshort/popular-labels` | `language` (query String enum{en_US, zh_TW, ja_JP, ko_KR, es_ES, th_TH, id_ID, pt_PT, zh_CN, it_IT, de_DE, fr_FR, tr_TR, ms_MY, ar_AE, vi_VN, hi_IN}) | `ApiKeyAuth` | `NetshortPopularLabelsResponse` |  |
| netshort | `netshort.search` | `netshort-search` | `GET /netshort/search` | `query` (query String required)<br>`page` (query i64)<br>`page_size` (query i64)<br>`language` (query String enum{en_US, zh_TW, ja_JP, ko_KR, es_ES, th_TH, id_ID, pt_PT, zh_CN, it_IT, de_DE, fr_FR, tr_TR, ms_MY, ar_AE, vi_VN, hi_IN}) | `ApiKeyAuth` | `NetshortSearchResponse` |  |
| netshort | `netshort.title` | `netshort-title` | `GET /netshort/title` | `title_id` (query String required)<br>`slug` (query String) | `ApiKeyAuth` | `NetshortTitleResponse` |  |
| netshort | `netshort.toplist` | `netshort-toplist` | `GET /netshort/toplist` | `board` (query String enum{trending-short-dramas, new-short-drama-releases, recommended-short-dramas, exclusive-original-short-dramas} required) | `ApiKeyAuth` | `NetshortToplistResponse` |  |
