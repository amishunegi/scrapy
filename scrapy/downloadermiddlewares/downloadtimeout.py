"""
Download timeout middleware

See documentation in docs/topics/downloader-middleware.rst
"""
from scrapy import signals

class DownloadTimeoutMiddleware:

    def __init__(self, timeout=180):
        self._timeout = timeout

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def spider_opened(self, spider):
        pass

    def process_request(self, request, spider):
        pass