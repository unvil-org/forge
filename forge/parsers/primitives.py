from .base import BaseParser


class StrParser(BaseParser):
    @staticmethod
    def parse(value) -> str:
        if not isinstance(value, str):
            raise TypeError('Value must be a string')
        return value


class IntParser(BaseParser):
    @staticmethod
    def parse(value) -> int:
        if isinstance(value, int):
            return value
        if isinstance(value, float):
            if value % 1 == 0:
                return int(value)
            else:
                raise TypeError('Value must be a number, not float')
        if isinstance(value, str):
            value = value.strip()
            if value.isdigit():
                return int(value)
            raise TypeError('String value must be an integer')
        raise TypeError('Value must be a integer')


class FloatParser(BaseParser):
    @staticmethod
    def parse(value) -> float:
        if isinstance(value, float):
            return value
        if isinstance(value, int):
            return float(value)
        if isinstance(value, str):
            try:
                return float(value)
            except ValueError:
                raise TypeError('String value must be an integer')
        raise TypeError('Value must be a integer')


class BoolParser(BaseParser):
    @staticmethod
    def parse(value) -> bool:
        if isinstance(value, bool):
            return value
        if isinstance(value, int):
            return bool(value)
        if isinstance(value, float):
            return bool(value)
        if isinstance(value, str):
            value = value.strip().lower()
            match value:
                case 'true':
                    return True
                case 'false':
                    return False
                case _:
                    raise TypeError('Value must be a boolean')
        raise TypeError('Value must be a boolean')
