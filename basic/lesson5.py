# ============== Циклы ==================
""" 
Циклы - это повторение
"""
#--------- for -------
""" 
for - выполняет тело для каждого элемента коллекции по очереди
итерируемый - это тип данных по которому мы можем пройтись циклом
"""

tables = ['users', 'orders', 'payments']
for element in tables:
    print(element)
    
str1 = 'SQL'
for letter in str1:
    print(letter)
    

user_info = {
    "id": 101,
    "name": "Айбек",
    "city": "Бишкек",
    "is_active": True,
}

for key, value in user_info.items():
    print(key, "->", value)
    

# range  - генератор чисел
for i in range(1, 7, 2):
    print(i)
    

list1 = []
for i in range(1, 101):
    list1.append(i)

print(list1)


# составить список от 1 до 100 но чтобы в нем были только четные числа
lst2 = []

for num in range(1, 101):
    if num % 2 == 0:
        lst2.append(num)
print(lst2)

lst3 =[]
for num in range(1, 101, 2):
    lst3.append(num)
print(lst3)


ls = []
for i in range(5, 0, -1):
    ls.append(i)
print(ls)

orders = [
    {
        'user': 'Tima',
        'product': 'хлеб',
        "price": 25
    },
    {
        'user': 'Nurbek',
        'product': 'плов',
        "price": 380
    },
    {
        'user': 'Nazik',
        'product': 'шашлык',
        "price": 1000
    },
    {
        'user': 'Rahilya',
        'product': 'лагман',
        "price": 400
    },
    {
        'user': 'Kanym',
        'product': 'манты',
        "price": 350
    },
    {
        'user': 'Zarina',
        'product': 'рис',
        "price": 120
    },
    {
        'user': 'Ademi',
        'product': 'плов',
        "price": 380
    },
    {
        'user': 'Nazik',
        'product': 'манты',
        "price": 350
    },
    {
        'user': 'Sanjar',
        'product': 'рыба',
        "price": 500
    },
    {
        'user': 'Tattygul',
        'product': 'босо лагман',
        "price": 350
    },
    {
        'user': 'Aidar',
        'product': 'роллы',
        "price": 600
    },
    {
        'user': 'Aisezim',
        'product': 'шорпо',
        "price": 300
    },
    {
        'user': 'Andrew',
        'product': 'оливье',
        "price": 280
    },
    {
        'user': 'Aruuke',
        'product': 'пицца',
        "price": 700
    },
    {
        'user': 'Jamal',
        'product': 'винегрет',
        "price": 220
    },
    {
        'user': 'Ruslan',
        'product': 'плов',
        "price": 380
    },
    {
        'user': 'Ulukbek',
        'product': 'беш бармак',
        "price": 1500
    },
]

# for order_id, order in enumerate(orders, start=1):
#     order["order_id"] = order_id

# print(orders)

order_id = 1
for order in orders:
    order['order_id'] = order_id
    order_id = order_id + 1
    # order_id += 1
print(orders)


lst = [
    ['user', "order", 'price'],
    ['Asan', 1234, 300],
]
for element in lst:
    for i in element:
        print(i)


# ------------ While ------------
""" 
While - (бесконечный цикл) работает пока условие выдает истину

while <условие>:
    <тело цикла>
"""

# while True:
#     print(1)


stranica = 1
total = 200
while stranica <= total:
    print(stranica)
    stranica += 1
    

# с помощью while создать список от 1 до 10
atempt = 1
lst = []

while atempt <= 10:
    lst.append(atempt)
    atempt += 1
print(lst)

# создать список от 1 до 100 но только нечетные числа
atempt = 1
lst = []
while atempt <= 100:
    if atempt % 2 != 0:
        lst.append(atempt)
    print(atempt)
    atempt += 1

print(lst)


# break\continue
""" 
break - останавливает цик
continue - пропускает ход(итерация)
"""

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in list1:
    print(num)
    if num == 5:
        break

for num in list1:
    if num == 5:
        continue
    print(num)
    