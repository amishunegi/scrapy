"""
Depth Spider Middleware

See documentation in docs/topics/spider-middleware.rst
"""
import logging
from scrapy.http import Request
logger = logging.getLogger(__name__)

class DepthMiddleware:

    def __init__(self, maxdepth, stats, verbose_stats=False, prio=1):
        self.maxdepth = maxdepth
        self.stats = stats
        self.verbose_stats = verbose_stats
        self.prio = prio

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def process_spider_output(self, response, result, spider):
        pass

    async def process_spider_output_async(self, response, result, spider):
        pass

    def _init_depth(self, response, spider):
        pass

    def _filter(self, request, response, spider):
        pass