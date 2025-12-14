import requests
from src.scrapper.paoDeAcucar.client import PaoDeAcucarClient

class PaoDeAcucarScrapper:
    def __init__(self, keyword):
        self.client = PaoDeAcucarClient(keyword, page=1)

    def scrapper_info(self):
        products_counter = 0
        page = 1
        while True:
            response = self.client.fetch_products(page=page)
            products = response.get("products", [])

            if not products:
                break
            page += 1
            products_counter += len(products)

            for product in products:
                yield product.get('price', 0)

            if products_counter >= response.get("totalProducts", 0):
                break
        
    # def extract_products(self):
    #     products = []
    #     for product in self.scrapper_info():
    #         products.append(product)
    #     return products