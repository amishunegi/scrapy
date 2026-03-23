"""
This modules implements the CrawlSpider which is the recommended spider to use
for scraping typical web sites that requires crawling pages.

See documentation in docs/topics/spiders.rst
"""
import copy
from typing import AsyncIterable, Awaitable, Sequence
from scrapy.http import HtmlResponse, Request, Response
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import Spider
from scrapy.utils.asyncgen import collect_asyncgen
from scrapy.utils.spider import iterate_spider_output

def _identity(x):
    pass

def _identity_process_request(request, response):
    pass

def _get_method(method, spider):
    pass
_default_link_extractor = LinkExtractor()

class Rule:

    def __init__(self, link_extractor=None, callback=None, cb_kwargs=None, follow=None, process_links=None, process_request=None, errback=None):
        self.link_extractor = link_extractor or _default_link_extractor
        self.callback = callback
        self.errback = errback
        self.cb_kwargs = cb_kwargs or {}
        self.process_links = process_links or _identity
        self.process_request = process_request or _identity_process_request
        self.follow = follow if follow is not None else not callback

    def _compile(self, spider):
        pass

class CrawlSpider(Spider):
    rules: Sequence[Rule] = ()

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._compile_rules()

    def _parse(self, response, **kwargs):
        pass

    def parse_start_url(self, response, **kwargs):
        pass

    def process_results(self, response: Response, results: list):
        pass

    def _build_request(self, rule_index, link):
        pass

    def _requests_to_follow(self, response):
        pass

    def _callback(self, response, **cb_kwargs):
        pass

    def _errback(self, failure):
        pass

    async def _parse_response(self, response, callback, cb_kwargs, follow=True):
        pass

    def _handle_failure(self, failure, errback):
        pass

    def _compile_rules(self):
        pass

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        pass