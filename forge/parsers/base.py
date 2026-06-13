from abc import abstractmethod, ABC


class BaseParser(ABC):
    @staticmethod
    @abstractmethod
    def parse(value):
        raise NotImplementedError()
