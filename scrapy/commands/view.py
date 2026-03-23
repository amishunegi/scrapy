import argparse
from scrapy.commands import fetch
from scrapy.utils.response import open_in_browser

class Command(fetch.Command):

    def short_desc(self):
        pass

    def long_desc(self):
        pass

    def add_options(self, parser):
        pass

    def _print_response(self, response, opts):
        pass