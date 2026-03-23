import logging
from scrapy import signals
from scrapy.exceptions import NotConfigured
logger = logging.getLogger(__name__)

class AutoThrottle:

    def __init__(self, crawler):
        self.crawler = crawler
        if not crawler.settings.getbool('AUTOTHROTTLE_ENABLED'):
            raise NotConfigured
        self.debug = crawler.settings.getbool('AUTOTHROTTLE_DEBUG')
        self.target_concurrency = crawler.settings.getfloat('AUTOTHROTTLE_TARGET_CONCURRENCY')
        crawler.signals.connect(self._spider_opened, signal=signals.spider_opened)
        crawler.signals.connect(self._response_downloaded, signal=signals.response_downloaded)

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def _spider_opened(self, spider):
        pass

    def _min_delay(self, spider):
        pass

    def _max_delay(self, spider):
        pass

    def _start_delay(self, spider):
        pass

    def _response_downloaded(self, response, request, spider):
        pass

    def _get_slot(self, request, spider):
        pass

    def _adjust_delay(self, slot, latency, response):
        """Define delay adjustment policy"""
        pass