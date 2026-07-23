import configparser

config = configparser.RawConfigParser()
config.read('C:\\Users\\SHADAB\\PycharmProjects\\pythonProject\\AIautomation26\\configurations\\config.ini')

class ReadConfig:
    @staticmethod
    def getApplicationURL():
        url = config.get('common info', 'baseURL')
        return url

    @staticmethod
    def getUsername():
        username = config.get('common info', 'username')
        return username

    @staticmethod
    def getPassword():
        password = config.get('common info', 'password')
        return password