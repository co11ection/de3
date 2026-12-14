# ================ Pandas ================
""" 
Библиотека которая нужна для работы с табличными данными
Она умеет читать CSV,JSON,EXCEL файлы так же базы данных, очищать, фильтровать, группировать и обьединять.
"""
import pandas as pd

# Одномерный массив
a = [1,2,3,4,5, 6]
# Series - одномерный массив, аналог списка в Python
prices = [2500, 5000, 450, 1800]
pd_prices = pd.Series(prices)
print(pd_prices)


pd_prices = pd.Series(
    prices,            
    index=['Худи', 'Наушники', 'Мышка', 'Зарядка'],
    name='price'
    
)

print(pd_prices)
print(pd_prices.iloc[0])
print(pd_prices.loc["Худи"])

# Векторная операция - особенность pandas от обычного python, в том что применяет операцию ко всем элементам сразу

print(pd_prices + 10)
print(pd_prices * 10)


# Методы и фильтрация
print(pd_prices.sum())
print(pd_prices.mean())
print(pd_prices.max())
print(pd_prices.min())

print(pd_prices.sort_values(ascending=False))

print(pd_prices < 2000)
print(pd_prices[pd_prices < 2000])
# столбец[условие по которому фильтруем]

# Пропуски: NaN ---> None
arr = pd.Series([2500, None, 1800])
print(arr)
""" 
0    2500.0
1       NaN
2    1800.0
dtype: float64
"""
print(arr.sum())
print(arr.mean())


# Двухмерный массив - DataFrame - таблица со строками и столбцами
# a = [
#     ['order_id', 'customer', "price"],
#     [1, 'Asan', 2500]
# ]
df = pd.DataFrame({
    'order_id': [101, 102, 103, 104],
    'customer': ['Asan', 'Sanjar', 'Aktan', "Nurs"],
    'city': ["Osh", 'Bishkek', 'Tokmok', 'Kara Balta'],
    "quantity": [2, 3, 4, 1],
    'price': [2500.0, 450.0, 1800.0, 4200.0]
})

print(df)

# orders = [
#     {'order_id': 101, "customer": "Asan", "price": 2500},
#     {'order_id': 102, "customer": "Sanjar", "price": 250},
#     {'order_id': 103, "customer": "Nurs", "price": 3000},
# ]
# print(pd.DataFrame(orders))


# Осмотр данных
print(df.head(2)) # Первые n значения нашей таблицы
print(df.tail(2))# Последние n значения нашей таблицы
print(df.columns) # Для просмотра названий колонок
print(df.dtypes) # типы данных каждой колонки
print(df.info()) # Сводка: строки, колонки, типы, сколько не пустых, память
print(df.describe()) # Статистика(базовая)
print(df.shape) # размерность таблицы

print(df['customer'])
print(df[['order_id', 'customer']])


df['revenue'] = df['quantity'] * df['price']

print(df)


# Фильтрация и сортировка

print(df[df['city'] == 'Bishkek'])
print(df[df['price'] < 2000])

print(df[df['city'].isin(['Bishkek', 'Osh'])])


# И -> &
print(df[(df['city'] == 'Bishkek') & (df["price"] < 2000)])
# ИЛИ -> |
print(df[(df['city'] == 'Bishkek') | (df["price"] < 2000)])