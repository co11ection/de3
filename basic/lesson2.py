print(type(10/2)) # 5.0 - float
print(10//3, 10 % 3) # 3  1
print(int('10') + 3)
print(bool(0), bool('0'))
print(True + True + False + 1)


# Пользователь через input вводит сумму в долларах, 
# курс = 87.45. вывести сумму в сомах

# usd = float(input("Введите сумму: "))
# result = usd * 87.45
# print(result)

# за день приходить 3 750 000 строк, одна строка весит 512 байт. сколько Гб данных приходит за 30 дней 1024^3 байт. округлить до сотых

day_rows = 3750000
one_rows_weight = 512
one_day_bytes = day_rows * one_rows_weight
total = one_day_bytes * 30
gb = round(total/1024 ** 3, 2)
print(gb)



# ===================== Строки ====================
""" 
Последовательность символов
Свойства:
1) Неизменяемый
2) Упорядоченный
3) Итерируемый
4) Индексируемый
""" 
# Литералы строк - ''/""

city = 'Бишкек'
name = "Асан"
text = """
Привет
как дела?
"""
text2 = '''
Hello 
World
!!!!
''' 
# print(text)
# print(text2)

text = "it's"
text2 = 'столица Кыргызстана "Бишкек"'

number = str(1500)


# Экранизация
#\n - перенос строки
print("hello \nworld")
# \t табуляция
print("\thello\tworld")
# \\
print("https:\\table")
#\ ковычки
print('It\'s')
print("столица Кыргызстана \"Бишкек\"")

# Операции со строками
# Конкетенация - складывание строк
text1 = 'Hello'
text2 = 'World'
result = text1 +" " + text2
print(result)

print("Hello" * 30)

#Длина
print(len("Data enginering"))

#Проверка вхождения
print('r' in "Data enginering")

# Сравнение
print('abc' == 'abc')
print('Abc' == 'abc')

# Индексы
text = 'hello world, my name is Asan. how are you?'
#01234
'hello'
#-5-4-3-2-1
print(text[0]) # Первый символ
print(text[4])
print(text[-1]) # Последний символ
# Срезы
print(text[:5])
print(text[2:5])
print(text[6:])
print(text[6:-1])
#Шаг
print(text[::2])
print(text[::-1])


# Пример DE
date = '2026-11-25'
year = date[:4]
print(year)
day = date[-2:]
print(day)
month = date[5:7]
print(month)
#25.11.2026
print(day+'.'+month+'.'+year)

# date[:4] = "2027" так нельзя так как строка не изменяемый тип данных
date1 = "2027" + date[4:]
print(date1)
# Методы строк
name = '**my name is Aibek**'
print(name.lower())
# print(name)
print(name.upper())
print(name.title())
print(name.capitalize())
print(name.rstrip("*"))
print(name.lstrip("*"))
print(name.strip("*"))
print(name.find('m'))
print(name.replace('*', "-"))
print(name.replace('*', "-", 2))
print(name)


