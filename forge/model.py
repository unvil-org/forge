from abc import abstractmethod


class BaseSchema:
    def __init__(self, schema):
        self.schema = schema

    @abstractmethod
    def from_dict(self):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    @abstractmethod
    def from_json(self):
        pass

    @abstractmethod
    def to_json(self):
        pass
