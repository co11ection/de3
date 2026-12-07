# # ========== try\except| Ошибки и обработка исключений ==========
# """ 
# 1) Ошибка - со стороны програмиста
# 2) Исключение - со стороны клиента(пользователя)
# """
# # Исключение - можно обработать
# # age = int(input("Введите возраст: "))
# # print(age)

# # Ошибка - нельзя обработать
# # def a()
# #     return 'hello'

# """ 
# =====================Виды ошибок ======================
# 1) Синтаксическая ошибка - возникает когда код написсан не правильно
# # def a(). ---> по синтаксису тут должна быть :   SyntaxError
# #     return 'hello'
# 2) Ошибка выполнения(RunTime Error)
# # Код прописан правильно но возникает проблема самого выполнения

# 3) Логические ошибки
# Программа работает но выдает не правильный результат

# Проверить num меньше чем 20
# """
# num = 20
# if num <= 20:
#     print(True)
# else:
#     print(False)
# # Ожидалась проверка на просто меньше, но вписали проверку на меньше или равно, из-за произошла логическая ошибка

# # ============= Виды исключений =================
# # Все ошибки которые мы можем обработать считаются исключениями
# # ValueError - Ошибка ввода/ Несоответствие типов данных
# # age = int("hello")

# # ZeroDivisionErorr - при попытке делить на ноль
# # print(5/0)

# # NameError - Когда такой переменной или названия нету в файле либо в области видимости

# # def func():
# #     num1 = 34

# # result = num1 + num

# # def a():
# #     c = 3

# # def b():
# #     result = c + 4


# # IndexError - Индекса такого не существует
# num_list = [1, 2, 3]
# # print(num_list[10])

# #KeyError - когда ключа нету в словаре
# student = {
#     "name": 'Sanjar',
#     'age': 21
# }
# # print(student['last_name'])
# # print(student.get('last_name'))

# # Практика
# # print(age) NameError
# #print(23/0) ZeroDivisionError
# #print(int('hi)) ValueError


# # ========Обработка исключений==========
# # Конструкция try\except
# """ 
# обработчик ошибок(исключений)

# Структура:
# try:
#     <что он должен попытаться сделать>
# except <исключение которое ожидем>\<ничего не прописать>:
#     <что делать если поймал исключение>
# """
# # try:
# #     age = int(input("Введите возраст: "))
# #     print(age)
# #     if age > 18:
# #         print('Проходи')
# # except ValueError as exp:
# #     print("Нужно вводить число", exp)


# # Несколько исключений и вывод разных ошибкок
# # num_list = [1, 2, 3, 4, 5]
# # try:
# #     user_index = int(input('Введи индекс: '))
# #     print(num_list[user_index])
# # except IndexError:
# #     print('Такого индекса нету')
# # except ValueError:
# #     print('Индекс должен быть числом')
    
    
    

# num_list = [1, 2, 3, 4, 5]
# try:
#     user_index = int(input('Введи индекс: '))
#     print(num_list[user_index])
# except Exception as exp:
#     print(exp)

# print("hello")

# # Написать программу деления двух чисел и обработать исключение ZeroDivixionError

# num1 = 3
# num2 = 0
# try:
#     print(num1/num2)
# except ZeroDivisionError:
#     print("На ноль делить нельзя")




# try:
#     num1 = int(input("Введите num1"))
#     num2 = int(input("Введите num2"))
#     print(num1/num2)
# except ZeroDivisionError:
#     print("На ноль делить нельзя")
# except ValueError:
#     print('Нужно вводить числа')


# else и finally
# блок else - только тогда когда ошибок(исключений) нету
# try:
#     age = int(input("Введите возраст: "))
#     print(age)
# except ValueError as exp:
#     print("Нужно вводить число", exp)
# else:
#     if age > 18:
#             print('Проходи')
            
# finally - работает в любом случае

# try:
#     age = int(input("Введите возраст: "))
#     print(age)
# except ValueError as exp:
#     print("Нужно вводить число", exp)
# else:
#     if age > 18:
#             print('Проходи')
# finally:
#     print("Программа закрыта!!")




# def a():
#     try:
#         return 0
#     finally:
#         return 1

# print(a())