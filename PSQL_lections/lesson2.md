# ========= работа с бд ======
# CREATE
# ALTER
# INSERT
# SELECT
# UPDATE
# DELETE

# Создание бд через терминал
CREATE DATABASE <db_name>;

# Создание таблиц
CREATE TABLE <table_name>(
    <column_name1> <type(ограничение)>,
    <column_name2> <type(ограничение)>,
    <column_name3> <type(ограничение)>,
)
# Пример
CREATE TABLE teachers(
    teacher_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    specialization VARCHAR(50),
    hired_at DATE NOT NULL
);

# ОГРАНИЧЕНИЯ
PRIMARY KEY - первичный ключ(идентификатор) значениие всегда уникальное и не пустое
NOT NULL - значение обязательно
UNIQUE - уникальность
CHECK(условие) проверка на условие
DEFAULT - значение по умолчаниию
REFERENCES таблица(колонка) - внешний ключ: значение должно существовать в таблице к которой мы привязываемся


# создать таблицу course м полями 
course_id - сериал, идентификатор
title - не пустой и уникальный
category - не пустой
price - NUMERIC(10, 2) не пустой и проверка на то что цена не меньше 0
duration_weeks - проверка прод. > 0
level - ----
is_active - не пустой, по дефолту TRUE
start_date
teacher_id --------


# INSERT - добавление данных (DML)
# Структура
добавление одного обьекта(записи)
INSERT INTO <table_name>(column_name1, column_name2)
VALUES (value1, value2)

INSERT INTO <table_name>
VALUES (value1, value2)

# Пример
INSERT INTO public.teachers(full_name, email, specialization, hired_at)
VALUES ('Айбек Усенов', 'aibek@gmail.com', 'Data Engineering', '2023-09-01');

Добавление нескольких обьектов
INSERT INTO <table_name>(column_name1, column_name2)
VALUES (value1, value2),
(value1, value2),
(value1, value2);

INSERT INTO <table_name>
VALUES (value1, value2),
(value1, value2),
(value1, value2),
(value1, value2);

Пример
INSERT INTO public.teachers(full_name, email, specialization, hired_at)
VALUES ('Айгерим Сыдыкова', 'aigerim@gmail.com', 'Python', '2024-02-15'),
('Нурлан Асанбеков', 'nurlan@gmail.com', 'SQL', '2022-11-10'),
('Диинара Алымбекова', 'dinara@gmail.com', 'DA', '2025-01-20');

# добавить 5 данных в таблицу курсы 


# SELECT - вытаскивае данные с бд
# структура:
SELECT <colum_name1>, <culumn_name2>/ * FROM <table_name>;
 * - all тоесть все данные

# Пример
SELECT * FROM public.teachers;

SELECT email, full_name FROM public.teachers;

SELECT full_name, city, registered_at  FROM public.students;

# Псевдонимы и вычисления
<столбе\переменная> AS <новое имя>
# Пример
SELECT title AS course_title, price, duration_weeks AS weeks,
ROUND(price / duration_weeks) AS price_per_weeks
FROM public.courses

SELECT full_name AS students_full_name,
city AS hometown,
LENGTH(full_name) AS full_name_length
FROM public.students

SELECT full_name ||'('||city||')' AS name_with_city
FROM public.students


# ----- Фильтрация -----
......
WHERE <условие>

SELECT * FROM public.courses
WHERE price > 10000 OR level='intermediate';

# BETWEEN
WHERE <column_name> BETWEEN <min_value> AND <max_value>

SELECT * FROM public.courses
WHERE price BETWEEN 8000 AND 12000;

# IN
SELECT * FROM public.students
WHERE city IN ('Ош', 'Жалал-Абад')

# LIKE\ILIKE
1) _ - один символ
2) % - любое количество символов

# LIKE - чуствителен к регистру
SELECT * FROM public.students
WHERE full_name LIKE '_л%'
# ILIKE - нечуствителен к регистру
SELECT * FROM public.students WHERE full_name ILIKE 'а%';

# IS (проверка на пусстоту не делается через =, а черех IS)
SELECT * FROM public.courses WHERE start_date IS NULL;

# ------------- Сортировка -------
# Структура
....... ORDER BY <column> (ASC\DESC)
# Пример
SELECT * FROM public.courses ORDER BY price ASC;
SELECT * FROM public.courses ORDER BY price DESC;

# LIMIT <колличество данных>
SELECT * FROM public.courses ORDER BY price DESC LIMIT 3;

