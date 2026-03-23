import time
from collections import defaultdict
from unittest import TextTestResult as _TextTestResult
from unittest import TextTestRunner
from scrapy.commands import ScrapyCommand
from scrapy.contracts import ContractsManager
from scrapy.utils.conf import build_component_list
from scrapy.utils.misc import load_object, set_environ

class TextTestResult(_TextTestResult):

    def printSummary(self, start, stop):
        pass

class Command(ScrapyCommand):
    requires_project = True
    default_settings = {'LOG_ENABLED': False}

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def add_options(self, parser):
        pass

    def run(self, args, opts):
        pass