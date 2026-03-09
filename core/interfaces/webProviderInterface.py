from abc import ABC, abstractmethod
import requests
from bs4 import BeautifulSoup
from core.structs.matchStruct import get_match_struct

class WebProvider(ABC):
    @abstractmethod
    def scrapping(self):
        pass

    @abstractmethod
    def saveData(self,data):
        pass

    def soup_init(self,response):
        return BeautifulSoup(response.text, "html.parser")

    def get_item_match(self,real_date):
        match = get_match_struct()
        match["date"] = real_date
        return match
    
    def request_web_scrapping(self,url):
        print(f"fetching {url} ...")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        }

        try:
            response = requests.get(url,headers=headers)

            if response.status_code == 200:
                print("Checking content")
                return self.soup_init(response)
            else:
                print("Error al acceder a la página:", response.status_code)    
                raise ValueError("Error al acceder a la página: ",response.status_code)
        except ZeroDivisionError:
            raise ValueError("ERROR")


        
