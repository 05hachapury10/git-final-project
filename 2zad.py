import random


def generate_name():
    names = ["Арагорн", "Леголас", "Гэндальф", "Торин", "Эовин", "Лилит", "Рейстлин"]
    return random.choice(names)

def roll_dice(sides=6):
    return random.randint(1, sides)
