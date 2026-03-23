import logging
from twisted.internet import task
from scrapy import signals
from scrapy.exceptions import NotConfigured
logger = logging.getLogger(__name__)

class LogStats:
    """Log basic scraping stats periodically"""

    def __init__(self, stats, interval=60.0):
        self.stats = stats
        self.interval = interval
        self.multiplier = 60.0 / self.interval
        self.task = None

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def spider_opened(self, spider):
        pass

    def log(self, spider):
        pass

    def spider_closed(self, spider, reason):
        pass