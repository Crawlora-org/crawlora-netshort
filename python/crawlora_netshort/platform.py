"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class NetShortClient(CrawloraClient):
    """Synchronous NetShort API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-netshort-python/0.1.0')
        super().__init__(*args, **kwargs)

    def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def genres(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-genres', params, response_type=response_type, timeout=timeout, headers=headers)

    def home(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-home', params, response_type=response_type, timeout=timeout, headers=headers)

    def hot(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-hot', params, response_type=response_type, timeout=timeout, headers=headers)

    def label(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-label', params, response_type=response_type, timeout=timeout, headers=headers)

    def plots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-plots', params, response_type=response_type, timeout=timeout, headers=headers)

    def popular_labels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-popular-labels', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def title(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-title', params, response_type=response_type, timeout=timeout, headers=headers)

    def toplist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('netshort-toplist', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncNetShortClient(AsyncCrawloraClient):
    """Asynchronous NetShort API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-netshort-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genres(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-genres', params, response_type=response_type, timeout=timeout, headers=headers)

    async def home(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-home', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hot(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-hot', params, response_type=response_type, timeout=timeout, headers=headers)

    async def label(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-label', params, response_type=response_type, timeout=timeout, headers=headers)

    async def plots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-plots', params, response_type=response_type, timeout=timeout, headers=headers)

    async def popular_labels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-popular-labels', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-title', params, response_type=response_type, timeout=timeout, headers=headers)

    async def toplist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('netshort-toplist', params, response_type=response_type, timeout=timeout, headers=headers)
