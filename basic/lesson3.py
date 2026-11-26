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