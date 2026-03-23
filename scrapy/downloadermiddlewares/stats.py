from twisted.web import http
from scrapy.exceptions import NotConfigured
from scrapy.utils.python import global_object_name, to_bytes
from scrapy.utils.request import request_httprepr

def get_header_size(headers):
    pass

def get_status_size(response_status):
    pass

class DownloaderStats:

    def __init__(self, stats):
        self.stats = stats

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def process_request(self, request, spider):
        pass

    def process_response(self, request, response, spider):
        pass

    def process_exception(self, request, exception, spider):
        pass