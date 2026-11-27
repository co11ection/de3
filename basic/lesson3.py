#============== Списки ===========
""" 
Набор элементов
Свойства:
1) Изменяемый
2) Упорядоченный
3) Итерируемым
4) Индексируемым
"""
# Литералы []
zakup = ['мoрковь', 'колбаса', 1, 2, True, False]
print(zakup)
lst1 = list("abs")
print(lst1)
# lst2 = list(123)
# print(lst2)
empty = []
print(empty)
empty1 = list()
print(empty1)

# Индексы и срезы
sales = [1200, 850, 3400, 2500]
print(sales[0])
print(sales[-1])
print(sales[:3])
print(sales[-3:])
print(sales[1::2])
print(sales[::-1])

sales[1] = 1850
print(sales)

# Методы списков
# Добавление 
lst1 = ['морковь', 'колбаса', 'сыр', 'горох']
lst1.append('майонез') #Добавляет элемент в конец
print(lst1)

lst1.insert(1, 'соленые огурцы')
print(lst1)

lst2 = ['яйцо', "картошка", "свекла",]

lst1.extend(lst2)
print(lst1)

# Удаление
lst2.remove("свекла")
# lst1.remove('свекла')
print(lst1)
print(lst2)

deleted_product = lst1.pop(-2)
print(lst1)
print(deleted_product)


sales = [1200, 850, 3400, 2500]
sales.sort(reverse=True)
print(sales)
lst1.sort()
print(lst1)


# lst1.append(['майонез', 'сыр']) 
# print(lst1)


table1 = [
    ['id', 'name', 'city'], # 0
    # 0.     1.     2
    ['1', 'Asan', 'Bishkek'], # 1
    # 0.    1.      2
    ['2', 'Asyl', 'Osh'] # 2
]
print(table1[0])
print(table1[1][1])
print(table1[2][2])

a = [1, 2, 3, 4, 5]
b = a.copy()
a.append(6)

print(b)


a = [1, 2, 3, 4, 5]
b= [1, 2, 3, 4, 5]
print(id(a))
print(id(b))


# ========= Кортежи (tuple) ==========
""" 
Набор элементо
Свойства:
1)Неизменяемый тип данных
2)Индексируемый
3)Итерируемый
4)Упорядоченый
"""
# Литералы (,)
# a = 1, 2, 3, 4
# print(type(a))
# b = ('str',)
# print(type(b))

tpl1 = (1, 2, 3, 4, 5, ['hi', 'hi'])
tpl1[-1].append('hello')
print(tpl1)
print(tpl1[:2])

a, b, c = (1, 2, 3)
print(a)
print(b)
print(c)



# Создать список ['users', 'orders'] добавить в конец 'payments', добавить в начало 'region', удалить 'orders'
lst3 = ['users', 'orders']
lst3.append('payments')
print(lst3)
lst3.insert(0, 'region')
print(lst3)
lst3.remove('orders')
print(lst3)


# ================= Словари ==============
# Хешмап
'''
Словарь - коллекция ключей и значений
Литералы dict {key: value}, {}
key - ключами могут быть только неизменяемые типы данных
value - без разницы какие типы данных
Свойства:
1) изменяемый
2) неиндексируемый
3) лже упорядоченный(упорядоченный)
4) итерируемый
'''
user_info = {
    "id": 101,
    "name": "Айбек",
    "city": "Бишкек",
    "is_active": True,
}

print(user_info)
print(user_info['id'])
print(user_info['name'])
# print(user_info[None])
# print(user_info['last_name'])
print(len(user_info))

print(user_info.get("last_name"))
print(user_info.get("last_name", 'Такого ключа нету'))

user_info['city'] = 'Naryn'
print(user_info)
user_info["last_name"] = 'Asanbekov'
print(user_info)
user_info.update({'age': 25, "city": "Bishkek"}) # добавлять\изменять
print(user_info)

print(user_info.values()) # список значений
print(user_info.keys()) # список ключей
print(user_info.items()) # список из кортежей парами (ключ, значение)

print(sorted(user_info))


response = {
    'status': 200,
    "count": 2,
    "data": [
        {
            "id": 1,
            "name": "Asan",
            "address": {
                'city': 'Bishkek',
                'street': 'Manas',
                'home': 104
            }
        },
        {
            "id": 2,
            "name": 'Aktan',
            "address": {
                'city': 'Narun',
                'street': 'Atbashy',
                'home': 105
            }
        }
    ]
}

print(response['status'])
print(response['data'][0]['name'])
print(response['data'][0]['address']['street'])


# ============== Множества ============
""" 
Колекция данных как и в списке и кортежах
Свойства:
1)Изменяемый
2)Неиндексирумый
3)Итерируемый
4)Неупорядоченый
5) Уникальный
Литералы {key, key}
"""
a = {1, 2, 3, 1, 2, 3, 4, 5}
print(a)
empty = set()
print(empty)
print(type(empty))

ids = {1001, 1002, 1003, 1001, 1004, 2005}
ids.add(2003)
ids.add(1010)
ids.add(1015)
ids.add(1014)
print(ids)
ids.remove(1002)
print(ids)
ids.discard(1035)
print(ids)

ids1 = {1001, 1002, 1003, 1001, 1004, 2005}
ids2 = {1001, 1002, 1005, 1013, 1014, 2015}
# Обьединение
print(ids1 | ids2)
print(ids1.union(ids2))

# Пересечение:
print(ids1 & ids2)
print(ids1.intersection(ids2))

# Разность
print(ids1 - ids2)
print(ids2 - ids1)
print(ids1.difference(ids2))
# Симетричная разность
print(ids1^ids2)
print(ids1.symmetric_difference(ids2))




# print(ids1 - ids2 | ids2  - ids1)


a = [1, 2, 3, 4, 5, 'str']
print(a.copy())