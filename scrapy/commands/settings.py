import json
from scrapy.commands import ScrapyCommand
from scrapy.settings import BaseSettings

class Command(ScrapyCommand):
    requires_project = False
    default_settings = {'LOG_ENABLED': False, 'SPIDER_LOADER_WARN_ONLY': True}

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def add_options(self, parser):
        pass

    def run(self, args, opts):
        pass