import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Задание 1
df = pd.read_csv("titanic.csv")
print("Задание 1")
print(df.head())
print(df.info())
print(df.describe())

# Задание 2
adults = df[df["Age"] >= 18]
children = df[df["Age"] < 18]
women = df[df["Sex"] == "female"]
men = df[df["Sex"] == "male"]
first = df[df["Pclass"] == 1]
second = df[df["Pclass"] == 2]
third = df[df["Pclass"] == 3]

print("Задание 2")
print("Взрослых:", len(adults))
print("Детей:", len(children))
print("Женщин:", len(women))
print("Мужчин:", len(men))
print("1 класс:", len(first))
print("2 класс:", len(second))
print("3 класс:", len(third))

# Задание 3
print("Задание 3")
print("Средний возраст (NumPy):", np.mean(df["Age"].dropna()))
print("Средний возраст (Pandas):", df["Age"].mean())
print("Макс стоимость (NumPy):", np.max(df["Fare"]))
print("Макс стоимость (Pandas):", df["Fare"].max())
print("Мин стоимость (NumPy):", np.min(df["Fare"]))
print("Мин стоимость (Pandas):", df["Fare"].min())

# Задание 4
print("Задание 4")
print(df.groupby("Sex")["Survived"].mean())
print(df.groupby("Pclass")["Survived"].mean())
print(df.groupby("Pclass")["Fare"].mean())
print(df.groupby("Pclass")["Age"].mean())

# Задание 5
print("Задание 5")
print(df.isnull().sum())
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)
print(df.isnull().sum())

# Задание 6.1
print("Задание 6.1")
df["Age"].dropna().plot(kind="hist", bins=20)
plt.title("Распределение возраста пассажиров")
plt.xlabel("Возраст")
plt.ylabel("Количество пассажиров")
plt.show()

# Задание 6.2
print("Задание 6.2")
df.groupby("Sex")["Survived"].mean().plot(kind="bar")
plt.title("Доля выживших по полу")
plt.xlabel("Пол")
plt.ylabel("Доля выживших")
plt.show()

# Задание 6.3
print("Задание 6.3")
df.groupby("Pclass")["Survived"].mean().plot(kind="bar")
plt.title("Доля выживших по классу обслуживания")
plt.xlabel("Класс")
plt.ylabel("Доля выживших")
plt.show()