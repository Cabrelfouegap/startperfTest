
import scrapy
from hackernews.items import HackernewsItem


class newsSpider(scrapy.Spider):
    name = "newsSpider"
    start_urls = ["https://news.ycombinator.com/"]


    def parse(self, response):
        rows = response.css('tr')
        i = 0
        while i < len(rows):
            row = rows[i]
            if 'athing' in row.attrib.get('class', ''):
                titre = row.css('span.titleline a::text').get()
                lien = row.css('span.titleline a::attr(href)').get()
                site = row.css('span.sitestr::text').get()
                id_post = row.attrib.get('id')
                upvotes = 0
                if i + 1 < len(rows):
                    score = rows[i + 1].css(f'span#score_{id_post}::text').get()
                    if score and score.split():
                        upvotes = int(score.split()[0])
                # Création de l'item Scrapy
                item = HackernewsItem()
                item['titre'] = titre
                item['source'] = site
                item['upvotes'] = upvotes
                yield item
            i += 1

        # Pagination ( on suit le lien "More" pour scrapper toutes les pages)
        next_page = response.css('a.morelink::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
