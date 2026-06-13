from forge.schema import Schema


class Person(Schema):
    id: int
    name: str
    age: int

if __name__ == '__main__':
    print(Person.fields)
