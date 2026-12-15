"""Typed NetShort client for the Crawlora hosted API."""

from .platform import NetShortClient, AsyncNetShortClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = NetShortClient
AsyncClient = AsyncNetShortClient
__version__ = '0.1.0'
DISPLAY_NAME = 'NetShort'
PLATFORM = 'netshort'
CONTRACT_REVISION = 'sha256:34c02ce7e2735f61bbe48f177cd28bebb770fa7e348fab83d84b5b59de806e31'

__all__ = [
    "NetShortClient", "AsyncNetShortClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
