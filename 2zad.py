import random


def generate_name():
    names = ["Арагорн", "Леголас", "Гэндальф", "Торин", "Эовин", "Лилит", "Рейстлин"]
    return random.choice(names)


def roll_dice(sides=6):
    return random.randint(1, sides)


def assign_stats():
    stat_names = ["Сила", "Ловкость", "Телосложение", "Интеллект", "Мудрость", "Харизма"]
    stats = {}
    for stat in stat_names:
        stats[stat] = roll_dice(6) + roll_dice(6) + roll_dice(6)
    return stats


def generate_race():
    races = ["Человек", "Эльф", "Дварф", "Полурослик", "Тифлинг", "Орк"]
    return random.choice(races)


def generate_class():
    classes = ["Воин", "Маг", "Плут", "Жрец", "Следопыт", "Бард"]
    return random.choice(classes)


def calculate_modifier(stat_value):
    return (stat_value - 10) // 2


def generate_backstory():
    beginnings = [
        "Вырос в трущобах большого города и",
        "Был изгнан из родного клана, поэтому",
        "С детства изучал древние свитки и"
    ]
    endings = [
        "теперь ищет способ вернуть утраченную честь.",
        "путешествует по миру в поисках редких артефактов.",
        "никому не доверяет, кроме своего верного оружия."
    ]
    return f"{random.choice(beginnings)} {random.choice(endings)}"


def format_character_card(name, race, char_class, stats, backstory):
    card = f"=== КАРТОЧКА ПЕРСОНАЖА ===\n"
    card += f"Имя: {name} | Раса: {race} | Класс: {char_class}\n"
    card += "--- Характеристики ---\n"
    for stat, val in stats.items():
        mod = calculate_modifier(val)
        sign = "+" if mod >= 0 else ""
        card += f"{stat}: {val} ({sign}{mod})\n"
    card += f"--- История ---\n{backstory}\n"
    return card


def main():
    name = generate_name()
    race = generate_race()
    char_class = generate_class()
    stats = assign_stats()
    backstory = generate_backstory()
    print(format_character_card(name, race, char_class, stats, backstory))


if __name__ == "__main__":
    main()
