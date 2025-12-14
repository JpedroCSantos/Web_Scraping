from itertools import islice
from src.scrapper.paoDeAcucar.extractor import PaoDeAcucarScrapper

if __name__ == "__main__":
    keyword = "azeite"
    scrapper = PaoDeAcucarScrapper(keyword)
    limit = 30
    for product in islice(scrapper.scrapper_info(), limit):
        print(product)