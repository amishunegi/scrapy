from scrapy.commands import BaseRunSpiderCommand
from scrapy.exceptions import UsageError

class Command(BaseRunSpiderCommand):
    requires_project = True

    def syntax(self):
        pass

    def short_desc(self):
        pass

    def run(self, args, opts):
        pass