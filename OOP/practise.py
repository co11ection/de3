from abc import ABC, abstractmethod

class Validator(ABC):
    message = 'Не коректное знасчение'
    
    @abstractmethod
    def is_valid(self, value):
        pass

    
class NotEmpty(Validator):
    message = 'Значение должно быть не пустым'
    
    def is_valid(self, value):
        return str(value).strip() != ""


class IsNumber(Validator):
    message = 'значение должно быть числом'
    
    def is_valid(self, value):
        try:
            float(value)
            return True
        except ValueError:
            return False

class InRange(Validator):
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value
        self.message = f"значение должно быть от {min_value} до {max_value}"
        
    
    def is_valid(self, value):
        try:
            return self.min_value <= float(value) <= self.max_value
        except ValueError:
            return False
    

class IsEmail(Validator):
    message = 'некоректный email'
    
    def is_valid(self, value):
        value = str(value)
        return value.count("@") == 1 and '.' in value.split('@')[1]
        

class Column:
    def __init__(self, name, validators):
        self.name = name
        self.validators = validators
        
    def check(self, value):
        errors = []
        for i, value in enumerate(value):
            for validator in self.validators:
                if not validator.is_valid(value):
                    errors.append(f"{self.name}[{i}] message: {validator.message} ")
                    break
        return errors
    

class Table:
    def __init__(self, column):
        self.column = column

    def validate(self, rows):
        errors = []
        for column in self.column:
            values = [row.get(column.name, '') for row in rows]
            errors.extend(column.check(values))
        return errors
    
table = Table(
    [
        Column('id', [NotEmpty(), IsNumber()]),
        Column('email', [IsEmail(), NotEmpty()]),
        Column('amount', [IsNumber(), InRange(0, 1000000)])
    
    ]
)

rows = [
    {"id": "1", "email": "a@mail.kg", "amount": "2500"},
    {"id": "", "email": "bad-email", "amount": "abc"},
    {"id": "3", "email": "c@mail.kg", "amount": "-50"},
]

for error in table.validate(rows):
    print(error)