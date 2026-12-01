import random
from inventory import remove_from_inventory

weapons = {"Sword" : 3, "Magic Sword" : 6}
armors= {"Shield" : 3, "Legendary Shield" : 6, "Dragon Armor" : 8}

def get_armor_bonus(inventory):
    best = 0
    for armor in armors:
        if armor in inventory and armors[armor] > best:
            best = armors[armor]
    return best

def get_attack_bonus(inventory):
    best = 0
    for weapon in weapons:
        if weapon in inventory and weapons[weapon] > best:
            best = weapons[weapon]
    return best

def battle(inventory, my_hp):
    enemy_hp = random.randint(15, 35)
    bonus_damage = get_attack_bonus(inventory)
    bonus_armor = get_armor_bonus(inventory)
    while my_hp > 0  and enemy_hp > 0:
        move = input("What do you do? attack, defend, heal, or flee ").strip().lower()
        print("You choose:", move)

        enemy_hit= max(random.randint(3,8) -bonus_armor, 0)

        if move == "attack":
            print("You swing your sword!")
            enemy_hp = enemy_hp - (random.randint(3,8) + bonus_damage)
            if enemy_hp <= 0:
                print("The enemy has been defeated!")
                break
                
        elif move == "defend":
            print("You raise your guard!")
            enemy_hit = max(enemy_hit -3, 0)

        elif move == "flee":
            print("You ran away!")
            return "fled", my_hp

        elif move == "heal":
            if "Health Potion" in inventory:
                remove_from_inventory(inventory, "Health Potion")
                healed = random.randint(5, 10)
                my_hp = min(my_hp + healed, 30)
                print(f"You gained {healed} hp")
            else:
                print("You have no health potions")
        else:
            print("You hesitated, unsure what to do.")
        print("enemy", "#" * enemy_hp)
        my_hp = my_hp - enemy_hit
        print("me", "#" * my_hp)

    if my_hp <= 0:
        print("You Died!")
        return "Dead!", my_hp
    else:
        print("You Win!")
        return "Win!", my_hp
