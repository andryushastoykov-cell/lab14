import pandas as pd

# Задание 1. DataFrame «База игроков»
players = {
    "name": ["Arthas", "Jaina", "Thrall", "Sylvanas", "Illidan", "Anduin"],
    "level": [60, 45, 52, 78, 71, 33],
    "klass": ["Воин", "Маг", "Шаман", "Лучник", "Демонолог", "Паладин"],
    "donate": [500, 1200, 300, 2400, 1800, 150]
}
df = pd.DataFrame(players)
print("Задание 1. Первые 2 строки базы:")
print(df.head(2))
print("-" * 50)

# Задание 2. Создание и загрузка CSV-датасета
df.to_csv("dataset.csv", index=False, encoding="utf-8")
df2 = pd.read_csv("dataset.csv", encoding="utf-8")
print("Задание 2. Информация о датасете (info):")
print(df2.info())
print("-" * 50)

# Задание 3. Фильтрация: уровень > 50 И класс Маг
filtered_magi = df[(df["level"] > 50) & (df["klass"] == "Маг")]
print("Задание 3. Игроки-маги с уровнем выше 50:")
print(filtered_magi)
print("-" * 50)

# Задание 4. Сортировка по донатам по убыванию
top_donators = df.sort_values("donate", ascending=False)
print("Задание 4. Топ-3 игрока по донату:")
print(top_donators.head(3))
print("-" * 50)

# Задание 5. Новая колонка «налог» (13% от доната)
df["tax"] = df["donate"] * 0.13
print("Задание 5. Колонка налога:")
print(df[["name", "donate", "tax"]].head(3))
print("-" * 50)

# Задание 6. Агрегация: средний донат по классу
avg_donate = df.groupby("klass")["donate"].mean()
print("Задание 6. Средний донат по классам:")
print(avg_donate)
print("-" * 50)

# Задание 7. Сохранение отфильтрованных данных в новый CSV
rich_players = df[df["level"] > 50]
rich_players.to_csv("rich_players.csv", index=False, encoding="utf-8")
print(f"Задание 7. Сохранено {len(rich_players)} строк в rich_players.csv")