import os
import sys
from scrapy.commands import ScrapyCommand
from scrapy.exceptions import UsageError

class Command(ScrapyCommand):
    requires_project = True
    default_settings = {'LOG_ENABLED': False}

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def long_desc(self):
        pass

    def _err(self, msg):
        pass

    def run(self, args, opts):
        pass