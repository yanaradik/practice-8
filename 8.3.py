languages = {
    "Алексеев": ["немецкий", "японский", "английский"],
    "Морозова": ["французский", "испанский"],
    "Орлов": ["японский", "корейский"],
    "Федорова": ["русский", "английский", "итальянский"],
    "Захаров": ["португальский", "французский"],
    "Никитин": ["японский"],
    "Егорова": ["английский", "испанский"],
}

all_languages = set()
for i in languages.values():
    all_languages.update(i)

s = sorted(all_languages)
print("Все языки, которые знают студенты (в алфавитном порядке):")
print(", ".join(s))
print()

japanese = []
for student, langs in languages.items():
    if "японский" in langs:
        japanese.append(student)

print("Студенты, которые знают японский язык:")
if japanese:
    print(", ".join(japanese))
else:
    print("Нет студентов, знающих японский язык.")