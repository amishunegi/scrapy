import pickle
from pathlib import Path
from scrapy import signals
from scrapy.exceptions import NotConfigured
from scrapy.utils.job import job_dir

class SpiderState:
    """Store and load spider state during a scraping job"""

    def __init__(self, jobdir=None):
        self.jobdir = jobdir

    @classmethod
    def from_crawler(cls, crawler):
        pass

    def spider_closed(self, spider):
        pass

    def spider_opened(self, spider):
        pass

    @property
    def statefn(self) -> str:
        pass