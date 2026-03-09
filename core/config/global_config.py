class GlobalConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.config = None
        return cls._instance

    def set_config(self, config):
        self.config = config

    def get_config(self):
        return self.config