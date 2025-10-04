from configparser import ConfigParser


def read_config(category: str, key: str) -> str:
    config = ConfigParser()
    config.read("config.ini")
    return config.get(category, key)
