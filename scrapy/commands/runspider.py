import sys
from importlib import import_module
from os import PathLike
from pathlib import Path
from types import ModuleType
from typing import Union
from scrapy.commands import BaseRunSpiderCommand
from scrapy.exceptions import UsageError
from scrapy.utils.spider import iter_spider_classes

def _import_file(filepath: Union[str, PathLike]) -> ModuleType:
    pass

class Command(BaseRunSpiderCommand):
    requires_project = False
    default_settings = {'SPIDER_LOADER_WARN_ONLY': True}

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def long_desc(self):
        pass

    def run(self, args, opts):
        pass