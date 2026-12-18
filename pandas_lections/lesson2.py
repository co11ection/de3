# Осмотр DataFrame
""" 
прочитать CSV файл
просмотреть первые 8 данных
просмотреть какие типы данных есть
получить базовую информацию
получить базовую статистику
"""

import pandas as pd
import numpy as np

orders = pd.read_csv(
    'pandas_lections/orders_raw.csv',
    parse_dates=['order_date'],
    na_values=['н/д', '-']
)
print(orders.head(8))
print(orders.dtypes)
print(orders.info())


# Фильтрация
# фильтрация с помощью маски
mask = orders['status'] == 'paid'
print(mask.head(4))
paid = orders[mask]
print(paid)
print(len(paid))


# Цена должна быть выше 3000 и так же статус оплаченным
mask = (orders['price'] > 3000) & (orders['status'] == 'paid')
expensive_paid = orders[mask]
print(expensive_paid)
print(len(expensive_paid))

# Вытащить все заказы которые не оплачены
mask = orders['status'] != 'paid'
print(mask.head(4))
paid = orders[mask]
print(paid)
print(len(paid))

mask = orders['status'].isin(['new', 'cancelled', None])
print(mask.head(4))
paid = orders[mask]
print(paid)
print(len(paid))

mask = ~(orders['status'] == 'paid')
print(mask.head(4))
paid = orders[mask]
print(paid)
print(len(paid))


# between
# заказы от 500 до 2000
orders_mid = orders[orders['price'].between(500, 2000)]
print(orders_mid)

# вытащить заказы по бишкеку
mask_is_bishkek = orders['city'].str.lower().str.strip() == 'bishkek'
print(orders[mask_is_bishkek])


# loc

print(orders.loc[orders['price'] > 100, ['product', 'price']])
print(orders.loc[0:3, ['product', 'price']])

#iloc
print(orders.iloc[0:3])
print(orders.iloc[0:3, 0:3])


# query - фильтр строкой
min_price = 3000
big = orders.query("price > @min_price and status == 'paid'")
print(big)
print(len(big))


# Найти все оплаченные заказы категории Электроника и дороже 2000
big = orders.query("price > 2000 and status == 'paid' and category == 'Электроника'")[
    ['product', 'price', 'status', 'category']
]
print(big)

# ------------ Сортировка -------------
sort_orders = orders.sort_values(
    'price',
    ascending=False,
    na_position='last'
)[
    ['order_id', 'product', 'price']
]
print(sort_orders.head(3))

columns_ = ['order_id', 'product', 'price']
#nlargest
print(orders.nlargest(3, 'price')[columns_])
#nsmallest
min_price_orders = orders.nsmallest(3, 'price')[columns_]
min_price_orders = min_price_orders.reset_index(drop=True)
print(min_price_orders)


# ------------ Создание новых колонок --------
orders['is_big'] = np.where(orders['price']>3000, "Крупное", 'Обычное')
columns_.extend(['is_big'])
print(orders[columns_])



# ------------- Пропуски -------------------
# None
# Nan\None\<Na>\NaT - обозначение пропусков
print(orders.isna().sum())
print((orders.isna().mean() * 100).round(1).sort_values(ascending=False))

# Просмотр сколько строк имеет пропуски
print(orders.isna().any(axis=1).sum())

# Удаление пропусков
""" 
df.dropna() --- удаляет строки где есть хотябы один пропуск
df.dropna(subset=['column_name']) - удалять строки с пропуском только на указанных колонках
df.dropna(how='all') - удаляет строки где пропущено все
df.dropna(thresh=6) - Оставляет строки где заполнено хотябы 6 строк
df.dropna(axis=1) --- удаляет колонки с пропусками
"""

print(len(orders))
orders_clean = orders.dropna(subset='price')
print(len(orders_clean))


orders_clean_1 = orders.drop('discount', axis=1)
print(orders_clean_1)


orders_copy = orders.copy()
orders_copy['discount'] = orders_copy['discount'].fillna(0)
print(orders_copy)

print(orders_copy['price'].median())

orders_copy['price'] = orders_copy['price'].fillna(orders_copy['price'].median()) 
print(orders_copy[['order_id','price']])