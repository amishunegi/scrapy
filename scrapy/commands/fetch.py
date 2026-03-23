import sys
from argparse import Namespace
from typing import List, Type
from w3lib.url import is_url
from scrapy import Spider
from scrapy.commands import ScrapyCommand
from scrapy.exceptions import UsageError
from scrapy.http import Request
from scrapy.utils.datatypes import SequenceExclude
from scrapy.utils.spider import DefaultSpider, spidercls_for_request

class Command(ScrapyCommand):
    requires_project = False

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def long_desc(self):
        pass

    def add_options(self, parser):
        pass

    def _print_headers(self, headers, prefix):
        pass

    def _print_response(self, response, opts):
        pass

    def _print_bytes(self, bytes_):
        pass

    def run(self, args: List[str], opts: Namespace) -> None:
        pass