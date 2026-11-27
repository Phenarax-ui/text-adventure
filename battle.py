import random

def battle():
    enemy_hp = 20
    my_hp = 30

    while my_hp > 0  and enemy_hp > 0:
        move = input("What do you do? attack, defend, or flee ").strip().lower()
        print("You choose:", move)

        enemy_hit= random.randint(3,8)

        if move == "attack":
            print("You swing your sword!")
            enemy_hp = enemy_hp - random.randint(3,8)
            if enemy_hp <= 0:
                print("The enemy has been defeated!")
                break
                
        elif move == "defend":
            print("You raise your guard!")
            enemy_hit = enemy_hit -3

        elif move == "flee":
            print("You ran away!")
            return "fled"
        
        else:
            print("you hesitated, unsure what to do.")
        print("enemy", "#" * enemy_hp)
        my_hp = my_hp - enemy_hit
        print("me", "#" * my_hp)

    if my_hp <= 0:
        print("You Died!")
        return "Dead!"
    else:
        print("You Win!")
        return "Win!"
