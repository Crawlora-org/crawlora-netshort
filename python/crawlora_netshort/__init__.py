"""Typed NetShort client for the Crawlora hosted API."""

from .platform import NetShortClient, AsyncNetShortClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = NetShortClient
AsyncClient = AsyncNetShortClient
__version__ = '0.2.0'
DISPLAY_NAME = 'NetShort'
PLATFORM = 'netshort'
CONTRACT_REVISION = 'sha256:516d50aa736e8ee914fc6a98cba6da8f5446a63ff8696886c5066a3f415dd200'

__all__ = [
    "NetShortClient", "AsyncNetShortClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
