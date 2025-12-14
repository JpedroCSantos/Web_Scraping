import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class PaoDeAcucarClient:
    def __init__(self, keyword:str, page:int =1):
        self.base_url = "https://www.paodeacucar.com/"
        self.base_url_api = "https://api.vendas.gpa.digital/pa/search/search"
        self.params = {
            "page": page,
            "terms": keyword,
            "sortBy": "relevance",
            "resultsPerPage": 21,
            "allowRedirect": True,
            "storeId": 461,
            "department": "ecom",
            "customerPlus": True,
            "partner": "linx",
            "userHash": "ad572f194a5dab882f31b3ebeea8177863517d6c8762229d9d616bf33c149fce"
        }
        self.session = self._configure_session()

    def _configure_session(self):
        retry_strategy = Retry(
            total=5,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            # method_whitelist=["HEAD", "GET", "OPTIONS"]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session = requests.Session()
        session.mount("https://", adapter)
        session.mount("http://", adapter)
        # session.headers.update({
        #     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        #     "Accept-Language": "en-US,en;q=0.9",
        #     "Accept-Encoding": "gzip, deflate, br",
        #     "Connection": "keep-alive"
        # })
        return session
    
    def fetch_products(self, page:int =None):
        if page is not None:
            self.params["page"] = page
        response = self.session.post(self.base_url_api, json=self.params)

        response.raise_for_status() 
        
        return response.json()
