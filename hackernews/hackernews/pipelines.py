import csv
from itemadapter import ItemAdapter


class CsvPipeline:
    # Pipeline pour écrire les items dans un fichier CSV
    def open_spider(self, spider):
        # Ouverture du fichier CSV en écriture
        self.file = open('hackernews.csv', 'w', newline='', encoding='utf-8')
        self.writer = csv.DictWriter(self.file, fieldnames=['titre', 'source', 'upvotes'])
        self.writer.writeheader()

    def close_spider(self, spider):
        # Fermeture du fichier à la fin du scraping
        self.file.close()

    def process_item(self, item, spider):
        # Écriture de chaque item dans le CSV
        self.writer.writerow(dict(item))
        return item
