import argparse
import cProfile
import inspect
import os
import sys
from importlib.metadata import entry_points
import scrapy
from scrapy.commands import BaseRunSpiderCommand, ScrapyCommand, ScrapyHelpFormatter
from scrapy.crawler import CrawlerProcess
from scrapy.exceptions import UsageError
from scrapy.utils.misc import walk_modules
from scrapy.utils.project import get_project_settings, inside_project
from scrapy.utils.python import garbage_collect

class ScrapyArgumentParser(argparse.ArgumentParser):

    def _parse_optional(self, arg_string):
        pass

def _iter_command_classes(module_name):
    pass

def _get_commands_from_module(module, inproject):
    pass

def _get_commands_from_entry_points(inproject, group='scrapy.commands'):
    pass

def _get_commands_dict(settings, inproject):
    pass

def _pop_command_name(argv):
    pass

def _print_header(settings, inproject):
    pass

def _print_commands(settings, inproject):
    pass

def _print_unknown_command(settings, cmdname, inproject):
    pass

def _run_print_help(parser, func, *a, **kw):
    pass

def execute(argv=None, settings=None):
    pass

def _run_command(cmd, args, opts):
    pass

def _run_command_profiled(cmd, args, opts):
    pass
if __name__ == '__main__':
    try:
        execute()
    finally:
        garbage_collect()