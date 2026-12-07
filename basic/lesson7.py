def f(x, y=10):
    return x + y

print(f(1)) # 11 #
print(f(1, 2)) #3
print(f(y=3, x=8)) #11


# ============= Области видимости =============
""" 
Область видимости(scope) - это часть программы, в которой переменная видна, то есть к ней можно обратиться

Пример из жизни: затонированная машина, изнутри мы видем все что происходи снаружи, но а снаружи мы не видем что происходит внутри

LEGB
L - local - внутри текущей функции
E - enclosing - внутри внешней функции, если функция вложенная
G - global - на уровне файла(модуля)
B - build-in - Именя python (len, print, sum)
"""

str_gl = 'global' # G
print(str_gl) 
def func():
    str1 = 'local'
    print(str1, str_gl)

func()

def func1():
    a = 'hello' # E - для функции 2
    #L - для себя
    def func2():
        b = 'world' #L
    
        

total = 100

def add(num):
    global total
    total = total + num
    num2 = 4
    def add2(num3):
        nonlocal num2
        num2 = num2 + num3
        return num2
    print(add2(4))
    
    return total

print(add(10))


# замыкание и рекурсия

# ================ Декораторы ====================
""" 
Функция высшего порядка - функция которая принимает аргументом другую функцию, создает внутри себя функцию, вызывает функцию, возвращает функцию

Декараторы - функция высшего порядка, которая нужна чтобы расширить функцию, но при этом не меняя ее фенкционал
это просто функция обертка
"""
from datetime import datetime

def decarator1(func):
    def wrapper(*args, **kwargs):
        print('start', datetime.now())
        func(*args, **kwargs)
        print('finish', datetime.now())
    return wrapper

@decarator1
def bye():
    print('bye bye')
    
bye()



def outer_decorator(num):
    def inner_decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(num):
                func(*args, **kwargs)
        return wrapper
    return inner_decorator
    

@outer_decorator(5)
def hello():
    print("Hello World")
    
hello()



def limit_calls(max_calls):
    def decorator(func):
        calls = 0
        def wrapper(*args, **kwargs):
            nonlocal calls
            calls += 1
            if calls > max_calls:
                print("Лимит привышен")
                return
            return func(*args, **kwargs)
        return wrapper
    return decorator

@limit_calls(3)
def test():
    print("testing ........")

test()
test()
test()
test()
test()