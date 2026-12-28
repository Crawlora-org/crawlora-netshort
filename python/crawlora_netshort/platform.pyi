from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelNetshortToplistResponseDoc = TypedDict('ModelNetshortToplistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortToplistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortToplistResponse = TypedDict('ModelNetshortToplistResponse', {
    'board': NotRequired[str],
    'name': NotRequired[str],
    'titles': NotRequired[list[ModelNetshortCard]],
}, total=False)

ModelNetshortCard = TypedDict('ModelNetshortCard', {
    'cover': NotRequired[str],
    'episode_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'full_episodes_url': NotRequired[str],
    'id': NotRequired[str],
    'is_finished': NotRequired[bool],
    'labels': NotRequired[list[ModelNetshortLabel]],
    'language': NotRequired[str],
    'library_id': NotRequired[str],
    'name': NotRequired[str],
    'synopsis': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelNetshortLabel = TypedDict('ModelNetshortLabel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelNetshortTitleResponseDoc = TypedDict('ModelNetshortTitleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortTitleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortTitleResponse = TypedDict('ModelNetshortTitleResponse', {
    'chase_count': NotRequired[str],
    'cover': NotRequired[str],
    'current_episode': NotRequired[ModelNetshortCurrentEpisode],
    'episode_count': NotRequired[int],
    'episodes': NotRequired[list[ModelNetshortEpisode]],
    'extras': NotRequired[dict[str, Any]],
    'has_more_episodes': NotRequired[bool],
    'hot_url': NotRequired[str],
    'id': NotRequired[str],
    'is_delisted': NotRequired[bool],
    'labels': NotRequired[list[ModelNetshortLabel]],
    'language': NotRequired[str],
    'library_id': NotRequired[str],
    'like_count': NotRequired[str],
    'name': NotRequired[str],
    'publish_time': NotRequired[str],
    'recommendations': NotRequired[list[ModelNetshortCard]],
    'synopsis': NotRequired[str],
    'translations': NotRequired[list[ModelNetshortTranslation]],
    'url': NotRequired[str],
}, total=False)

ModelNetshortTranslation = TypedDict('ModelNetshortTranslation', {
    'episode_count': NotRequired[int],
    'iso': NotRequired[str],
    'label': NotRequired[str],
    'locale': NotRequired[str],
    'title_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelNetshortEpisode = TypedDict('ModelNetshortEpisode', {
    'cover': NotRequired[str],
    'episode_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'locked': NotRequired[bool],
    'number': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelNetshortCurrentEpisode = TypedDict('ModelNetshortCurrentEpisode', {
    'cover': NotRequired[str],
    'created_at': NotRequired[str],
    'duration_seconds': NotRequired[float],
    'episode_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'gold_coin_price': NotRequired[int],
    'introduce': NotRequired[str],
    'locked': NotRequired[bool],
    'number': NotRequired[int],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'uploaded_at': NotRequired[str],
    'web_cover': NotRequired[str],
}, total=False)

ModelNetshortSearchResponseDoc = TypedDict('ModelNetshortSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortSearchResponse = TypedDict('ModelNetshortSearchResponse', {
    'approximate': NotRequired[bool],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelNetshortCard]],
    'total': NotRequired[int],
}, total=False)

ModelNetshortPopularLabelsResponseDoc = TypedDict('ModelNetshortPopularLabelsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortPopularLabelsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortPopularLabelsResponse = TypedDict('ModelNetshortPopularLabelsResponse', {
    'labels': NotRequired[list[ModelNetshortPopularLabel]],
    'language': NotRequired[str],
}, total=False)

ModelNetshortPopularLabel = TypedDict('ModelNetshortPopularLabel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'play_count': NotRequired[int],
}, total=False)

ModelNetshortPlotsResponseDoc = TypedDict('ModelNetshortPlotsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortListingResponse = TypedDict('ModelNetshortListingResponse', {
    'featured_labels': NotRequired[list[ModelNetshortLabel]],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'titles': NotRequired[list[ModelNetshortCard]],
    'total': NotRequired[int],
}, total=False)

ModelNetshortLabelResponseDoc = TypedDict('ModelNetshortLabelResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortHotResponseDoc = TypedDict('ModelNetshortHotResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortHotResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortHotResponse = TypedDict('ModelNetshortHotResponse', {
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'titles': NotRequired[list[ModelNetshortHotTitle]],
    'total': NotRequired[int],
}, total=False)

ModelNetshortHotTitle = TypedDict('ModelNetshortHotTitle', {
    'content_language': NotRequired[str],
    'cover': NotRequired[str],
    'entry_id': NotRequired[str],
    'episode_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'full_episodes_url': NotRequired[str],
    'hot_url': NotRequired[str],
    'id': NotRequired[str],
    'is_finished': NotRequired[bool],
    'labels': NotRequired[list[ModelNetshortLabel]],
    'language': NotRequired[str],
    'library_id': NotRequired[str],
    'name': NotRequired[str],
    'synopsis': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelNetshortHomeResponseDoc = TypedDict('ModelNetshortHomeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortHomeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortHomeResponse = TypedDict('ModelNetshortHomeResponse', {
    'hero': NotRequired[list[ModelNetshortCard]],
    'language': NotRequired[str],
    'shelves': NotRequired[list[ModelNetshortShelf]],
}, total=False)

ModelNetshortShelf = TypedDict('ModelNetshortShelf', {
    'list_page_url': NotRequired[str],
    'name': NotRequired[str],
    'titles': NotRequired[list[ModelNetshortCard]],
}, total=False)

ModelNetshortGenresResponseDoc = TypedDict('ModelNetshortGenresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortGenresResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNetshortGenresResponse = TypedDict('ModelNetshortGenresResponse', {
    'capped': NotRequired[bool],
    'labels': NotRequired[list[ModelNetshortGenreLabel]],
    'language': NotRequired[str],
    'tabs': NotRequired[list[ModelNetshortGenreTab]],
}, total=False)

ModelNetshortGenreTab = TypedDict('ModelNetshortGenreTab', {
    'capped': NotRequired[bool],
    'key': NotRequired[str],
    'label_count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelNetshortGenreLabel = TypedDict('ModelNetshortGenreLabel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'play_count': NotRequired[int],
    'tab': NotRequired[str],
}, total=False)

ModelNetshortBrowseResponseDoc = TypedDict('ModelNetshortBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNetshortListingResponse],
    'msg': NotRequired[str],
}, total=False)

NetshortBrowseResponse = ModelNetshortBrowseResponseDoc
NetshortBrowseParams = TypedDict('NetshortBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortGenresResponse = ModelNetshortGenresResponseDoc
NetshortGenresParams = TypedDict('NetshortGenresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortHomeResponse = ModelNetshortHomeResponseDoc
NetshortHomeParams = TypedDict('NetshortHomeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortHotResponse = ModelNetshortHotResponseDoc
NetshortHotParams = TypedDict('NetshortHotParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortLabelResponse = ModelNetshortLabelResponseDoc
NetshortLabelParams = TypedDict('NetshortLabelParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'label_id': Required[str],
    'name': Required[str],
    'page': NotRequired[int],
}, total=False)

NetshortPlotsResponse = ModelNetshortPlotsResponseDoc
NetshortPlotsParams = TypedDict('NetshortPlotsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortPopularLabelsResponse = ModelNetshortPopularLabelsResponseDoc
NetshortPopularLabelsParams = TypedDict('NetshortPopularLabelsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortSearchResponse = ModelNetshortSearchResponseDoc
NetshortSearchParams = TypedDict('NetshortSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortTitleResponse = ModelNetshortTitleResponseDoc
NetshortTitleParams = TypedDict('NetshortTitleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'title_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

NetshortToplistResponse = ModelNetshortToplistResponseDoc
NetshortToplistParams = TypedDict('NetshortToplistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'board': Required[Literal['trending-short-dramas', 'new-short-drama-releases', 'recommended-short-dramas', 'exclusive-original-short-dramas']],
}, total=False)

class NetshortGroup:
    @overload
    def browse(self, **params: Unpack[NetshortBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[NetshortBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[NetshortBrowseDefaultParams]) -> NetshortBrowseResponse: ...
    @overload
    def genres(self, **params: Unpack[NetshortGenresStreamParams]) -> BinaryIO: ...
    @overload
    def genres(self, **params: Unpack[NetshortGenresTextResponseParams]) -> str: ...
    @overload
    def genres(self, **params: Unpack[NetshortGenresDefaultParams]) -> NetshortGenresResponse: ...
    @overload
    def home(self, **params: Unpack[NetshortHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[NetshortHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[NetshortHomeDefaultParams]) -> NetshortHomeResponse: ...
    @overload
    def hot(self, **params: Unpack[NetshortHotStreamParams]) -> BinaryIO: ...
    @overload
    def hot(self, **params: Unpack[NetshortHotTextResponseParams]) -> str: ...
    @overload
    def hot(self, **params: Unpack[NetshortHotDefaultParams]) -> NetshortHotResponse: ...
    @overload
    def label(self, **params: Unpack[NetshortLabelStreamParams]) -> BinaryIO: ...
    @overload
    def label(self, **params: Unpack[NetshortLabelTextResponseParams]) -> str: ...
    @overload
    def label(self, **params: Unpack[NetshortLabelDefaultParams]) -> NetshortLabelResponse: ...
    @overload
    def plots(self, **params: Unpack[NetshortPlotsStreamParams]) -> BinaryIO: ...
    @overload
    def plots(self, **params: Unpack[NetshortPlotsTextResponseParams]) -> str: ...
    @overload
    def plots(self, **params: Unpack[NetshortPlotsDefaultParams]) -> NetshortPlotsResponse: ...
    @overload
    def popular_labels(self, **params: Unpack[NetshortPopularLabelsStreamParams]) -> BinaryIO: ...
    @overload
    def popular_labels(self, **params: Unpack[NetshortPopularLabelsTextResponseParams]) -> str: ...
    @overload
    def popular_labels(self, **params: Unpack[NetshortPopularLabelsDefaultParams]) -> NetshortPopularLabelsResponse: ...
    @overload
    def search(self, **params: Unpack[NetshortSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[NetshortSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[NetshortSearchDefaultParams]) -> NetshortSearchResponse: ...
    @overload
    def title(self, **params: Unpack[NetshortTitleStreamParams]) -> BinaryIO: ...
    @overload
    def title(self, **params: Unpack[NetshortTitleTextResponseParams]) -> str: ...
    @overload
    def title(self, **params: Unpack[NetshortTitleDefaultParams]) -> NetshortTitleResponse: ...
    @overload
    def toplist(self, **params: Unpack[NetshortToplistStreamParams]) -> BinaryIO: ...
    @overload
    def toplist(self, **params: Unpack[NetshortToplistTextResponseParams]) -> str: ...
    @overload
    def toplist(self, **params: Unpack[NetshortToplistDefaultParams]) -> NetshortToplistResponse: ...

OperationId = Literal[
    'netshort-browse',
    'netshort-genres',
    'netshort-home',
    'netshort-hot',
    'netshort-label',
    'netshort-plots',
    'netshort-popular-labels',
    'netshort-search',
    'netshort-title',
    'netshort-toplist',
]

class CrawloraClient:
    netshort: NetshortGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-browse'],
        params: NetshortBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-genres'],
        params: NetshortGenresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortGenresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-home'],
        params: NetshortHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortHomeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-hot'],
        params: NetshortHotParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortHotResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-label'],
        params: NetshortLabelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortLabelResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-plots'],
        params: NetshortPlotsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortPlotsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-popular-labels'],
        params: NetshortPopularLabelsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortPopularLabelsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-search'],
        params: NetshortSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-title'],
        params: NetshortTitleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortTitleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['netshort-toplist'],
        params: NetshortToplistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortToplistResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-browse'],
        params: NetshortBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-genres'],
        params: NetshortGenresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortGenresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-home'],
        params: NetshortHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortHomeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-hot'],
        params: NetshortHotParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortHotResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-label'],
        params: NetshortLabelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortLabelResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-plots'],
        params: NetshortPlotsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortPlotsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-popular-labels'],
        params: NetshortPopularLabelsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortPopularLabelsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-search'],
        params: NetshortSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-title'],
        params: NetshortTitleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortTitleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['netshort-toplist'],
        params: NetshortToplistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NetshortToplistResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class NetShortClient(CrawloraClient):
    def __enter__(self) -> NetShortClient: ...
    @overload
    def browse(self, **params: Unpack[NetshortBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[NetshortBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[NetshortBrowseDefaultParams]) -> NetshortBrowseResponse: ...
    @overload
    def genres(self, **params: Unpack[NetshortGenresStreamParams]) -> BinaryIO: ...
    @overload
    def genres(self, **params: Unpack[NetshortGenresTextResponseParams]) -> str: ...
    @overload
    def genres(self, **params: Unpack[NetshortGenresDefaultParams]) -> NetshortGenresResponse: ...
    @overload
    def home(self, **params: Unpack[NetshortHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[NetshortHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[NetshortHomeDefaultParams]) -> NetshortHomeResponse: ...
    @overload
    def hot(self, **params: Unpack[NetshortHotStreamParams]) -> BinaryIO: ...
    @overload
    def hot(self, **params: Unpack[NetshortHotTextResponseParams]) -> str: ...
    @overload
    def hot(self, **params: Unpack[NetshortHotDefaultParams]) -> NetshortHotResponse: ...
    @overload
    def label(self, **params: Unpack[NetshortLabelStreamParams]) -> BinaryIO: ...
    @overload
    def label(self, **params: Unpack[NetshortLabelTextResponseParams]) -> str: ...
    @overload
    def label(self, **params: Unpack[NetshortLabelDefaultParams]) -> NetshortLabelResponse: ...
    @overload
    def plots(self, **params: Unpack[NetshortPlotsStreamParams]) -> BinaryIO: ...
    @overload
    def plots(self, **params: Unpack[NetshortPlotsTextResponseParams]) -> str: ...
    @overload
    def plots(self, **params: Unpack[NetshortPlotsDefaultParams]) -> NetshortPlotsResponse: ...
    @overload
    def popular_labels(self, **params: Unpack[NetshortPopularLabelsStreamParams]) -> BinaryIO: ...
    @overload
    def popular_labels(self, **params: Unpack[NetshortPopularLabelsTextResponseParams]) -> str: ...
    @overload
    def popular_labels(self, **params: Unpack[NetshortPopularLabelsDefaultParams]) -> NetshortPopularLabelsResponse: ...
    @overload
    def search(self, **params: Unpack[NetshortSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[NetshortSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[NetshortSearchDefaultParams]) -> NetshortSearchResponse: ...
    @overload
    def title(self, **params: Unpack[NetshortTitleStreamParams]) -> BinaryIO: ...
    @overload
    def title(self, **params: Unpack[NetshortTitleTextResponseParams]) -> str: ...
    @overload
    def title(self, **params: Unpack[NetshortTitleDefaultParams]) -> NetshortTitleResponse: ...
    @overload
    def toplist(self, **params: Unpack[NetshortToplistStreamParams]) -> BinaryIO: ...
    @overload
    def toplist(self, **params: Unpack[NetshortToplistTextResponseParams]) -> str: ...
    @overload
    def toplist(self, **params: Unpack[NetshortToplistDefaultParams]) -> NetshortToplistResponse: ...

class AsyncNetShortClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncNetShortClient: ...
    netshort: _AsyncNetshortGroup
    @overload
    async def browse(self, **params: Unpack[NetshortBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[NetshortBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[NetshortBrowseDefaultParams]) -> NetshortBrowseResponse: ...
    @overload
    async def genres(self, **params: Unpack[NetshortGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def genres(self, **params: Unpack[NetshortGenresTextResponseParams]) -> str: ...
    @overload
    async def genres(self, **params: Unpack[NetshortGenresDefaultParams]) -> NetshortGenresResponse: ...
    @overload
    async def home(self, **params: Unpack[NetshortHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[NetshortHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[NetshortHomeDefaultParams]) -> NetshortHomeResponse: ...
    @overload
    async def hot(self, **params: Unpack[NetshortHotStreamParams]) -> BinaryIO: ...
    @overload
    async def hot(self, **params: Unpack[NetshortHotTextResponseParams]) -> str: ...
    @overload
    async def hot(self, **params: Unpack[NetshortHotDefaultParams]) -> NetshortHotResponse: ...
    @overload
    async def label(self, **params: Unpack[NetshortLabelStreamParams]) -> BinaryIO: ...
    @overload
    async def label(self, **params: Unpack[NetshortLabelTextResponseParams]) -> str: ...
    @overload
    async def label(self, **params: Unpack[NetshortLabelDefaultParams]) -> NetshortLabelResponse: ...
    @overload
    async def plots(self, **params: Unpack[NetshortPlotsStreamParams]) -> BinaryIO: ...
    @overload
    async def plots(self, **params: Unpack[NetshortPlotsTextResponseParams]) -> str: ...
    @overload
    async def plots(self, **params: Unpack[NetshortPlotsDefaultParams]) -> NetshortPlotsResponse: ...
    @overload
    async def popular_labels(self, **params: Unpack[NetshortPopularLabelsStreamParams]) -> BinaryIO: ...
    @overload
    async def popular_labels(self, **params: Unpack[NetshortPopularLabelsTextResponseParams]) -> str: ...
    @overload
    async def popular_labels(self, **params: Unpack[NetshortPopularLabelsDefaultParams]) -> NetshortPopularLabelsResponse: ...
    @overload
    async def search(self, **params: Unpack[NetshortSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[NetshortSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[NetshortSearchDefaultParams]) -> NetshortSearchResponse: ...
    @overload
    async def title(self, **params: Unpack[NetshortTitleStreamParams]) -> BinaryIO: ...
    @overload
    async def title(self, **params: Unpack[NetshortTitleTextResponseParams]) -> str: ...
    @overload
    async def title(self, **params: Unpack[NetshortTitleDefaultParams]) -> NetshortTitleResponse: ...
    @overload
    async def toplist(self, **params: Unpack[NetshortToplistStreamParams]) -> BinaryIO: ...
    @overload
    async def toplist(self, **params: Unpack[NetshortToplistTextResponseParams]) -> str: ...
    @overload
    async def toplist(self, **params: Unpack[NetshortToplistDefaultParams]) -> NetshortToplistResponse: ...

class _AsyncNetshortGroup:
    @overload
    async def browse(self, **params: Unpack[NetshortBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[NetshortBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[NetshortBrowseDefaultParams]) -> NetshortBrowseResponse: ...
    @overload
    async def genres(self, **params: Unpack[NetshortGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def genres(self, **params: Unpack[NetshortGenresTextResponseParams]) -> str: ...
    @overload
    async def genres(self, **params: Unpack[NetshortGenresDefaultParams]) -> NetshortGenresResponse: ...
    @overload
    async def home(self, **params: Unpack[NetshortHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[NetshortHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[NetshortHomeDefaultParams]) -> NetshortHomeResponse: ...
    @overload
    async def hot(self, **params: Unpack[NetshortHotStreamParams]) -> BinaryIO: ...
    @overload
    async def hot(self, **params: Unpack[NetshortHotTextResponseParams]) -> str: ...
    @overload
    async def hot(self, **params: Unpack[NetshortHotDefaultParams]) -> NetshortHotResponse: ...
    @overload
    async def label(self, **params: Unpack[NetshortLabelStreamParams]) -> BinaryIO: ...
    @overload
    async def label(self, **params: Unpack[NetshortLabelTextResponseParams]) -> str: ...
    @overload
    async def label(self, **params: Unpack[NetshortLabelDefaultParams]) -> NetshortLabelResponse: ...
    @overload
    async def plots(self, **params: Unpack[NetshortPlotsStreamParams]) -> BinaryIO: ...
    @overload
    async def plots(self, **params: Unpack[NetshortPlotsTextResponseParams]) -> str: ...
    @overload
    async def plots(self, **params: Unpack[NetshortPlotsDefaultParams]) -> NetshortPlotsResponse: ...
    @overload
    async def popular_labels(self, **params: Unpack[NetshortPopularLabelsStreamParams]) -> BinaryIO: ...
    @overload
    async def popular_labels(self, **params: Unpack[NetshortPopularLabelsTextResponseParams]) -> str: ...
    @overload
    async def popular_labels(self, **params: Unpack[NetshortPopularLabelsDefaultParams]) -> NetshortPopularLabelsResponse: ...
    @overload
    async def search(self, **params: Unpack[NetshortSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[NetshortSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[NetshortSearchDefaultParams]) -> NetshortSearchResponse: ...
    @overload
    async def title(self, **params: Unpack[NetshortTitleStreamParams]) -> BinaryIO: ...
    @overload
    async def title(self, **params: Unpack[NetshortTitleTextResponseParams]) -> str: ...
    @overload
    async def title(self, **params: Unpack[NetshortTitleDefaultParams]) -> NetshortTitleResponse: ...
    @overload
    async def toplist(self, **params: Unpack[NetshortToplistStreamParams]) -> BinaryIO: ...
    @overload
    async def toplist(self, **params: Unpack[NetshortToplistTextResponseParams]) -> str: ...
    @overload
    async def toplist(self, **params: Unpack[NetshortToplistDefaultParams]) -> NetshortToplistResponse: ...

NetshortBrowseDefaultParams = TypedDict('NetshortBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortBrowseTextResponseParams = TypedDict('NetshortBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortBrowseStreamParams = TypedDict('NetshortBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortGenresDefaultParams = TypedDict('NetshortGenresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortGenresTextResponseParams = TypedDict('NetshortGenresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortGenresStreamParams = TypedDict('NetshortGenresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortHomeDefaultParams = TypedDict('NetshortHomeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortHomeTextResponseParams = TypedDict('NetshortHomeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortHomeStreamParams = TypedDict('NetshortHomeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
}, total=False)

NetshortHotDefaultParams = TypedDict('NetshortHotDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortHotTextResponseParams = TypedDict('NetshortHotTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortHotStreamParams = TypedDict('NetshortHotStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortLabelDefaultParams = TypedDict('NetshortLabelDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'label_id': Required[str],
    'name': Required[str],
    'page': NotRequired[int],
}, total=False)

NetshortLabelTextResponseParams = TypedDict('NetshortLabelTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'label_id': Required[str],
    'name': Required[str],
    'page': NotRequired[int],
}, total=False)

NetshortLabelStreamParams = TypedDict('NetshortLabelStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'label_id': Required[str],
    'name': Required[str],
    'page': NotRequired[int],
}, total=False)

NetshortPlotsDefaultParams = TypedDict('NetshortPlotsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortPlotsTextResponseParams = TypedDict('NetshortPlotsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortPlotsStreamParams = TypedDict('NetshortPlotsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'ar', 'cn', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'ms', 'pt', 'th', 'tr', 'vi', 'zh']],
    'page': NotRequired[int],
}, total=False)

NetshortPopularLabelsDefaultParams = TypedDict('NetshortPopularLabelsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortPopularLabelsTextResponseParams = TypedDict('NetshortPopularLabelsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortPopularLabelsStreamParams = TypedDict('NetshortPopularLabelsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortSearchDefaultParams = TypedDict('NetshortSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortSearchTextResponseParams = TypedDict('NetshortSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortSearchStreamParams = TypedDict('NetshortSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'language': NotRequired[Literal['en_US', 'zh_TW', 'ja_JP', 'ko_KR', 'es_ES', 'th_TH', 'id_ID', 'pt_PT', 'zh_CN', 'it_IT', 'de_DE', 'fr_FR', 'tr_TR', 'ms_MY', 'ar_AE', 'vi_VN', 'hi_IN']],
}, total=False)

NetshortTitleDefaultParams = TypedDict('NetshortTitleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'title_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

NetshortTitleTextResponseParams = TypedDict('NetshortTitleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'title_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

NetshortTitleStreamParams = TypedDict('NetshortTitleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'title_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

NetshortToplistDefaultParams = TypedDict('NetshortToplistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'board': Required[Literal['trending-short-dramas', 'new-short-drama-releases', 'recommended-short-dramas', 'exclusive-original-short-dramas']],
}, total=False)

NetshortToplistTextResponseParams = TypedDict('NetshortToplistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'board': Required[Literal['trending-short-dramas', 'new-short-drama-releases', 'recommended-short-dramas', 'exclusive-original-short-dramas']],
}, total=False)

NetshortToplistStreamParams = TypedDict('NetshortToplistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'board': Required[Literal['trending-short-dramas', 'new-short-drama-releases', 'recommended-short-dramas', 'exclusive-original-short-dramas']],
}, total=False)
