"""
Extensions for debugging Scrapy

See documentation in docs/topics/extensions.rst
"""
import logging
import signal
import sys
import threading
import traceback
from pdb import Pdb
from scrapy.utils.engine import format_engine_status
from scrapy.utils.trackref import format_live_refs
logger = logging.getLogger(__name__)

class StackTraceDump:

    def __init__(self, crawler=None):
        self.crawler = crawler
        try:
            signal.signal(signal.SIGUSR2, self.dump_stacktrace)
            signal.signal(signal.SIGQUIT, self.dump_stacktrace)
        except AttributeError:
            pass

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def dump_stacktrace(self, signum, frame):
        pass

    def _thread_stacks(self):
        pass

class Debugger:

    def __init__(self):
        try:
            signal.signal(signal.SIGUSR2, self._enter_debugger)
        except AttributeError:
            pass

    def _enter_debugger(self, signum, frame):
        pass