# ----- группировка ------
import pandas as pd

orders = pd.read_csv(
    'pandas_lections/ord/orders_2026_12.csv'
)
customer = pd.read_csv(
    'pandas_lections/ord/customers.csv'
)
products = pd.read_csv(
    'pandas_lections/ord/products.csv'
)

sales = orders.merge(products, on='product_id')
sales['revenue'] = sales['quantity'] * sales['price']
sales.to_csv('sales.csv')
print(sales)

print(sales.groupby('category')['revenue'].mean())
print(sales.groupby('product')['revenue'].mean())
print(sales.groupby('product')['revenue'].sum())
print(sales.groupby('product')['revenue'].min())
print(sales.groupby('product')['revenue'].max())
print(sales.groupby('product')['revenue'].first())
print(sales.groupby('product')['revenue'].last())

# группировка по нескольким столбцам
print(sales.groupby(
    ['category', 'status']
)["revenue"].sum().reset_index())

# Фильтрациия до группировки и после группировки

# До группировки
mask = sales['status'] == 'paid'
paid = sales[mask]
print(paid)


by_customer = paid.groupby('customer_id')['revenue'].sum()
print(by_customer[by_customer > 5000])

print(by_customer.nlargest(3))
print(by_customer.nsmallest(3))



by_customer = paid.groupby('customer_id')['revenue'].agg(['sum', 'mean', 'count'])
print(by_customer)