import random



enemies = {"Dragon" : {"hp_min" : 35, "hp_max" : 50, "dmg_min" : 8, "dmg_max" : 15},
           "Goblin": {"hp_min": 10, "hp_max": 18, "dmg_min": 2, "dmg_max": 5},
           "Troll" : {"hp_min" : 25, "hp_max" : 35, "dmg_min" : 6, "dmg_max" : 12},
           "Bandit" : {"hp_min" : 15, "hp_max" : 25, "dmg_min" : 3, "dmg_max" : 8},
           "War Chief" : {"hp_min" : 20, "hp_max" : 35, "dmg_min" : 5, "dmg_max" : 10}            
           }


def generate_enemy():
    roll = random.randint(1, 100)
    if roll <= 10:
        enemy = "Dragon"
    else:
        enemy = random.choice(list(enemies))
    return enemy

if __name__ == "__main__":
    for i in range(20):
        print(generate_enemy())