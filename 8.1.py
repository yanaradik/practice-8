countries = {
    "Россия": "Москва",
    "Франция": "Париж",
    "Германия": "Берлин",
    "Италия": "Рим",
    "Испания": "Мадрид"
}

for country, capital in countries.items():
    print(country, "—", capital)
n = input("Введите страну: ").strip()
if n in countries:
    print("Столица страны", n, "-", countries[n])
else:
    print("Такой страны нет в словаре")

print("Страны и их столицы в алфавитном порядке:")

for country in sorted(countries):
    print(country, "—", countries[country])