from scrapy.commands import ScrapyCommand

class Command(ScrapyCommand):
    requires_project = True
    default_settings = {'LOG_ENABLED': False}

    def short_desc(self):
        pass

    def run(self, args, opts):
        pass