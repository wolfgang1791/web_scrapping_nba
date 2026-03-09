
import sys

class GlobalData():

    def __init__(self):
        sys.dont_write_bytecode = True
        self.provider = ''

    def set_global_provider(self,data):
        self.provider = data

    def get_global_provider(self):
        return self.provider