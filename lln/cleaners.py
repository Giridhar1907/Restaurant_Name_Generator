import re

def clean_restaurant_name(text):
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        line = re.sub(r"\[/?[A-Z]+\]\s*", "", line)
        line = re.sub(r"\s*\(.*?\)", "", line)
        return line.strip()
    return "Restaurant"


def clean_menu(menu_text, limit=15):
    lines = menu_text.splitlines()
    dishes = []

    for line in lines:
        line = line.strip()

        if not line or ":" in line or line.startswith("["):
            continue

        if "." in line:
            dish = line.split(".", 1)[-1].strip()
            dishes.append(dish)

    return dishes[:limit]
