"""
Url Length Spider Middleware

See documentation in docs/topics/spider-middleware.rst
"""
import logging
from scrapy.exceptions import NotConfigured
from scrapy.http import Request
logger = logging.getLogger(__name__)

class UrlLengthMiddleware:

    def __init__(self, maxlength):
        self.maxlength = maxlength

    @classmethod
    def from_settings(cls, settings):
        pass

    def process_spider_output(self, response, result, spider):
        pass

    async def process_spider_output_async(self, response, result, spider):
        pass

    def _filter(self, request, spider):
        pass