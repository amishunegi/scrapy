"""
Scrapy extension for collecting scraping stats
"""
import logging
import pprint
from typing import TYPE_CHECKING, Any, Dict, Optional
from scrapy import Spider
if TYPE_CHECKING:
    from scrapy.crawler import Crawler
logger = logging.getLogger(__name__)
StatsT = Dict[str, Any]

class StatsCollector:

    def __init__(self, crawler: 'Crawler'):
        self._dump: bool = crawler.settings.getbool('STATS_DUMP')
        self._stats: StatsT = {}

    def get_value(self, key: str, default: Any=None, spider: Optional[Spider]=None) -> Any:
        pass

    def get_stats(self, spider: Optional[Spider]=None) -> StatsT:
        pass

    def set_value(self, key: str, value: Any, spider: Optional[Spider]=None) -> None:
        pass

    def set_stats(self, stats: StatsT, spider: Optional[Spider]=None) -> None:
        pass

    def inc_value(self, key: str, count: int=1, start: int=0, spider: Optional[Spider]=None) -> None:
        pass

    def max_value(self, key: str, value: Any, spider: Optional[Spider]=None) -> None:
        pass

    def min_value(self, key: str, value: Any, spider: Optional[Spider]=None) -> None:
        pass

    def clear_stats(self, spider: Optional[Spider]=None) -> None:
        pass

    def open_spider(self, spider: Spider) -> None:
        pass

    def close_spider(self, spider: Spider, reason: str) -> None:
        pass

    def _persist_stats(self, stats: StatsT, spider: Spider) -> None:
        pass

class MemoryStatsCollector(StatsCollector):

    def __init__(self, crawler: 'Crawler'):
        super().__init__(crawler)
        self.spider_stats: Dict[str, StatsT] = {}

    def _persist_stats(self, stats: StatsT, spider: Spider) -> None:
        pass

class DummyStatsCollector(StatsCollector):

    def get_value(self, key: str, default: Any=None, spider: Optional[Spider]=None) -> Any:
        pass

    def set_value(self, key: str, value: Any, spider: Optional[Spider]=None) -> None:
        pass

    def set_stats(self, stats: StatsT, spider: Optional[Spider]=None) -> None:
        pass

    def inc_value(self, key: str, count: int=1, start: int=0, spider: Optional[Spider]=None) -> None:
        pass

    def max_value(self, key: str, value: Any, spider: Optional[Spider]=None) -> None:
        pass

    def min_value(self, key: str, value: Any, spider: Optional[Spider]=None) -> None:
        pass