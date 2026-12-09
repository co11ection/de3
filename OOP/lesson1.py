# =========== OOP ==============
""" 
ООП - обьяектно орентированное программирование

Класс - чертеж по которому строится обьект. для создания класса прописывается ключевое слово "class <ClassName>"

Обьект\экземпляр\instance-конкретный дом(сущность которую мы создали по чертежу(классу))

атрибуты - храктеристика обьекта. само по себе просто переменная в классе

Метод - действие. просто функция 
"""

order1 = {
    "id": 1,
    "customer": "Aibek",
    "amount": 2500,
    'status': 'new'
}

# print(type(order))


# Самый первый класс
class Order: # Класс
    pass



order1 = Order() # Обьект
order2 = Order()

print(type(order1))

print(order1 == order2)


# Конструктор __init__
# self - ссылка на обьект, попадает на первый параметр который прописан в методе __init__
 
class Order:
    def __init__(
        self,
        order_id: int,
        customer: str,
        amount: int,
        status: str = 'new'
        ):
        self.order_id = order_id
        self.customer = customer
        self.amount = amount
        self.status = status
        
order1 = Order(order_id=1, customer='Aibek', amount=2500)
order2 = Order(2, 'Asan', 3000, 'paid')


print(order1.order_id)
print(order1.status)
print(order1.amount)
order1.amount = 4500
print(order1.amount)

#Можно добавить новый атрибут. (НО ТАК ДЕЛАТЬ НЕ СТОИТ)
# order1.product = 'морковь'
# print(order1.product)

# print(order2.status)


# print(order1.customer_last_name)



# a = [1, 2, 3, 4]
# b = [1, 2, 3, 4]

# print(a == b) # Проверяется значение
# print(a is b) # Проверяется ссылка
# a =5
# b = 5
# print(a is b)

# a = [1, 2, 3, 4]
# b = a
# print(a is b)


# Методы

class Order:
    def __init__(
        self,
        order_id: int,
        customer: str,
        amount: int,
        status: str = 'new'
        ):
        self.order_id = order_id
        self.customer = customer
        self.amount = amount
        self.status = status
        self.discound = 0
        self.products = []
    
    def pay(self):
        if self.status == 'paid':
            print('Дважды оплачивать нельзя')
        else:
            self.status = 'paid'
    
    def info(self):
        return {
            'order_id': self.order_id,
            'customer': self.customer,
            'amount': self.amount,
            'status': self.status,
            'products': self.products
        }
        
    def apply_discount(self, precent):
        if not 0 <= precent <= 50:
            raise ValueError("Скидка должна быть от 0 до 50")
        self.discound = precent
    
    def final_amount(self):
        return self.amount - ((self.amount * self.discound) / 100)
    
    
    def add_product(self, product_name, price, quantity):
        self.products.append({
            'product_name': product_name,
            'price': price,
            'quantity': quantity
        })
        
order1 = Order(order_id=1, customer='Aibek', amount=2500)
order2 = Order(2, 'Asan', 3000, 'paid')

print(order1.info())
# order1.pay()

print(order1.info())
# order1.pay()

order1.apply_discount(10)
print(order1.final_amount())

print(order1.info())
order1.add_product('хлеб', 35, 2)
print(order1.info())
print('!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
order1.add_product('манты', 350, 4)
print(order1.info())

# Создать класс BankAccount с атрибутами owner, card_number, balance =0
# добавить метод deposit - пополнить баланс (на 0 или < 0 нельзя)
#withdrow - снять (проверка есть деньги или нет)
# ментодд инфо owner, card_number, balance

