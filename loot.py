import random


#creat a list of items that can be looted
loot_items = ["Gold Coins", "Health Potion", "Mana Potion", "Sword", "Shield"]
rare_loot_items = ["Magic Sword", "Legendary Shield", "Dragon Armor"]

#create a function that randomly generates loot for the player after a battle

def generate_loot():
    rare_chance = random.randint(1, 100)
    if rare_chance <= 10:
        loot = random.choice(rare_loot_items)
    else:
        loot = random.choice(loot_items)
    return loot

if __name__ == "__main__":
    for i in range(20):
        print(generate_loot())
                                


