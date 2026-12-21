class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = []

        return cls._instance


@Singleton
class Logger:

    def logToFile(self, log: str):
        with open("config/logs.log", "a") as file:
            file.write(log + "\n")

    def logToMemory(self, log: str):
        self.logs.append(log)