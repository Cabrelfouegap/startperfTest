# définition des items pour le scraping

import scrapy

class HackernewsItem(scrapy.Item):
    titre = scrapy.Field()
    source = scrapy.Field()
    upvotes = scrapy.Field()
