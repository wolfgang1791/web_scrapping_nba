import sys
from core.config.global_data import GlobalData
from core.constants.strategy import STRATEGIES

from core.config.global_config import GlobalConfig
from core.repository.repository import file_writer, getDbArray

def main():
    if len(sys.argv) < 2:
        print("Use: python main.py [provider]")
        return
    
    sys.dont_write_bytecode = True
    provider = sys.argv[1].upper()
    print(f"provider {provider}")
    strategy = STRATEGIES.get(provider)
    
    if strategy:
        
        global_data = GlobalData()
        global_data.set_global_provider(provider)
        GlobalConfig().set_config(global_data)

        print(f"Provider loaded: {type(strategy).__name__}")
        strategy.scrapping()
        file_writer(getDbArray())
    else:
        print(f"'{provider}' not found.")

if __name__ == "__main__":
    main()