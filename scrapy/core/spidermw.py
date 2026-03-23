"""
Spider Middleware manager

See documentation in docs/topics/spider-middleware.rst
"""
import logging
from inspect import isasyncgenfunction, iscoroutine
from itertools import islice
from typing import Any, AsyncGenerator, AsyncIterable, Callable, Generator, Iterable, List, Optional, Tuple, Union, cast
from twisted.internet.defer import Deferred, inlineCallbacks
from twisted.python.failure import Failure
from scrapy import Request, Spider
from scrapy.exceptions import _InvalidOutput
from scrapy.http import Response
from scrapy.middleware import MiddlewareManager
from scrapy.settings import BaseSettings
from scrapy.utils.asyncgen import as_async_generator, collect_asyncgen
from scrapy.utils.conf import build_component_list
from scrapy.utils.defer import deferred_f_from_coro_f, deferred_from_coro, maybe_deferred_to_future, mustbe_deferred
from scrapy.utils.python import MutableAsyncChain, MutableChain
logger = logging.getLogger(__name__)
ScrapeFunc = Callable[[Union[Response, Failure], Request, Spider], Any]

def _isiterable(o: Any) -> bool:
    pass

class SpiderMiddlewareManager(MiddlewareManager):
    component_name = 'spider middleware'

    def __init__(self, *middlewares: Any):
        super().__init__(*middlewares)
        self.downgrade_warning_done = False

    @classmethod
    def _get_mwlist_from_settings(cls, settings: BaseSettings) -> List[Any]:
        pass

    def _add_middleware(self, mw: Any) -> None:
        pass

    def _process_spider_input(self, scrape_func: ScrapeFunc, response: Response, request: Request, spider: Spider) -> Any:
        pass

    def _evaluate_iterable(self, response: Response, spider: Spider, iterable: Union[Iterable, AsyncIterable], exception_processor_index: int, recover_to: Union[MutableChain, MutableAsyncChain]) -> Union[Generator, AsyncGenerator]:
        pass

    def _process_spider_exception(self, response: Response, spider: Spider, _failure: Failure, start_index: int=0) -> Union[Failure, MutableChain]:
        pass

    @inlineCallbacks
    def _process_spider_output(self, response: Response, spider: Spider, result: Union[Iterable, AsyncIterable], start_index: int=0) -> Generator[Deferred, Any, Union[MutableChain, MutableAsyncChain]]:
        pass

    async def _process_callback_output(self, response: Response, spider: Spider, result: Union[Iterable, AsyncIterable]) -> Union[MutableChain, MutableAsyncChain]:
        pass

    def scrape_response(self, scrape_func: ScrapeFunc, response: Response, request: Request, spider: Spider) -> Deferred:
        pass

    def process_start_requests(self, start_requests: Iterable[Request], spider: Spider) -> Deferred:
        pass

    @staticmethod
    def _get_async_method_pair(mw: Any, methodname: str) -> Union[None, Callable, Tuple[Callable, Callable]]:
        pass