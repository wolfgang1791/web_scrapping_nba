
import json

from core.config.global_config import GlobalConfig
from core.helpers.formatDate import now

result = []

def file_writer(data):
    file = f"data/scores_{GlobalConfig().get_config().get_global_provider().lower()}_{now()}.json"
    with open(file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Data saved it  in {file}, {len(data)} items")

def data_execution_persist(data):
   dataTemp = getDbArray() + data
   setDbArray(dataTemp)
      
def getDbArray():
    return result

def setDbArray(data):
    global result
    result = data