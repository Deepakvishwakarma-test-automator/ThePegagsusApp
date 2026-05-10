import configparser
import os

config = configparser.RawConfigParser()

current_dir = os.path.dirname(os.path.abspath(__file__))

config_path = os.path.join(current_dir, "../env/config.ini")

config.read(config_path)


class ReadProperties:

    @staticmethod
    def base_url():
        return config.get('Default', 'BASE_URL')

    @staticmethod
    def username():
        return config.get('Default', 'USERNAME')

    @staticmethod
    def password():
        return config.get('Default', 'PASSWORD')