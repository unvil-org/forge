from abc import abstractmethod, ABC

from .field import Field


class Schema(ABC):
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__()
        cls.fields = {
            name: Field(name, _type)
            for name, _type in cls.__annotations__.items()
        }
