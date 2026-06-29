# Лабораторная работа №8 — Анализ данных Titanic

Анализ и визуализация данных использованием Pandas и Matplotlib. 


## Структура проекта

- lab8.py — код программы
- titanic.csv — данные о пассажирах

## Ход работы

### Задание 1. Загрузка и анализ структуры данных

Числовые признаки: Age, Fare, SibSp, Parch, Pclass.
Категориальные: Sex, Embarked, Survived.

Всего 891 запись, 12 столбцов.

<img width="524" height="631" alt="image" src="https://github.com/user-attachments/assets/31a7ecbd-b5c2-4b13-827e-8c66941907bb" /> 


### Задание 2. Фильтрация

Отфильтровала пассажиров по возрасту , полу, классу.

Результаты:
- Взрослых больше чем детей
- Мужчин больше чем женщин
- Больше всего пассажиров в 3 классе

<img width="145" height="174" alt="image" src="https://github.com/user-attachments/assets/e8dac045-2e5e-4fd2-a66d-adb51827a810" />


### Задание 3. NumPy и Pandas

Вычислила средний возраст, максимальную и минимальную стоимость билета через NumPy и Pandas. Результаты совпадают.

<img width="348" height="158" alt="image" src="https://github.com/user-attachments/assets/2cc3febe-11c6-4cf5-af06-7e1e7bb4e2de" />


### Задание 4. Группировка

Сгруппировала данные по полу и классу. Посчитала долю выживших, среднюю стоимость билета, средний возраст.

Выживаемость по полу:
- Женщины выживали значительно чаще мужчин

Выживаемость по классу:
- 1 класс — самая высокая
- 3 класс — самая низкая

<img width="378" height="446" alt="image" src="https://github.com/user-attachments/assets/44eb924e-000c-46b9-a107-e1c48409d696" />

### Задание 5. Обработка пропусков

Нашла пропуски: Age (177), Cabin (687), Embarked (2).

Заполнила Age средним значением, Embarked — самым частым значением. Cabin не трогала, так как там слишком много пропусков.

<img width="492" height="595" alt="image" src="https://github.com/user-attachments/assets/a8058670-18c5-4d2d-bbf1-de0d7b4dfa79" />

### Задание 6. Визуализация

#### 6.1 Гистограмма возраста

<img width="628" height="535" alt="image" src="https://github.com/user-attachments/assets/e4444da0-8d9d-48c1-90ed-b6da88627242" />


Большинство пассажиров в возрасте 20-40 лет. Пик приходится на 25-30 лет. Есть дети и пожилые люди.

#### 6.2 Выживаемость по полу

<img width="617" height="517" alt="image" src="https://github.com/user-attachments/assets/cc13a1f3-16d6-4681-aaf6-c10bdc3a6848" />


Женщины выживали намного чаще мужчин.

#### 6.3 Выживаемость по классу

<img width="626" height="523" alt="image" src="https://github.com/user-attachments/assets/bd6c3832-c357-4f2b-a11c-a00f02a43217" />


Пассажиры 1 класса имели наибольшие шансы на спасение. У пассажиров 3 класса шансы были минимальны.
