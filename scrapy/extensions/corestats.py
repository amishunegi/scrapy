"""
Extension for collecting core stats like items scraped and start/finish times
"""
from datetime import datetime, timezone
from scrapy import signals

class CoreStats:

    def __init__(self, stats):
        self.stats = stats
        self.start_time = None

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def spider_opened(self, spider):
        pass

    def spider_closed(self, spider, reason):
        pass

    def item_scraped(self, item, spider):
        pass

    def response_received(self, spider):
        pass

    def item_dropped(self, item, spider, exception):
        pass