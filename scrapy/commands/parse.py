import functools
import inspect
import json
import logging
from typing import Dict
from itemadapter import ItemAdapter, is_item
from twisted.internet.defer import maybeDeferred
from w3lib.url import is_url
from scrapy.commands import BaseRunSpiderCommand
from scrapy.exceptions import UsageError
from scrapy.http import Request
from scrapy.utils import display
from scrapy.utils.asyncgen import collect_asyncgen
from scrapy.utils.defer import aiter_errback, deferred_from_coro
from scrapy.utils.log import failure_to_exc_info
from scrapy.utils.misc import arg_to_iter
from scrapy.utils.spider import spidercls_for_request
logger = logging.getLogger(__name__)

class Command(BaseRunSpiderCommand):
    requires_project = True
    spider = None
    items: Dict[int, list] = {}
    requests: Dict[int, list] = {}
    first_response = None

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def add_options(self, parser):
        pass

    @property
    def max_level(self):
        pass

    def handle_exception(self, _failure):
        pass

    def iterate_spider_output(self, result):
        pass

    def add_items(self, lvl, new_items):
        pass

    def add_requests(self, lvl, new_reqs):
        pass

    def print_items(self, lvl=None, colour=True):
        pass

    def print_requests(self, lvl=None, colour=True):
        pass

    def print_results(self, opts):
        pass

    def _get_items_and_requests(self, spider_output, opts, depth, spider, callback):
        pass

    def run_callback(self, response, callback, cb_kwargs=None):
        pass

    def get_callback_from_rules(self, spider, response):
        pass

    def set_spidercls(self, url, opts):
        pass

    def start_parsing(self, url, opts):
        pass

    def scraped_data(self, args):
        pass

    def _get_callback(self, *, spider, opts, response=None):
        pass

    def prepare_request(self, spider, request, opts):
        pass

    def process_options(self, args, opts):
        pass

    def process_request_meta(self, opts):
        pass

    def process_request_cb_kwargs(self, opts):
        pass

    def run(self, args, opts):
        pass