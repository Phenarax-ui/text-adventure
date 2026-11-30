from unittest import case
from shop import open_shop
import requests
from battle import battle
import json
import os
from loot import generate_loot
from inventory import add_to_inventory, show_inventory, remove_from_inventory
import random


def ask_gemma(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gemma3:12b",
                "prompt": prompt,
                "stream": False,
                "options": {"num_ctx": 8192},
            },
            timeout=600,
        )
        return response.json()["response"].strip()
    except requests.exceptions.ConnectionError:
        
        return "The narrator fell silent is ollama running?"


prompt = "you are the narrator of a fantasy text adventure your job is  to right a short vivid opening scene around 200 words. then ask the player how they respond to the situation you give them."


if os.path.exists("savegame.json"):
    with open("savegame.json") as f:
        data = json.load(f)              # the whole dictionary
    history = data["history"]            # pull out the story by its label
    inventory = data["inventory"]        # pull out the pack by its label
    gold = data.get("gold", 0)
    my_hp = data.get("my_hp", 30)        
    print("--- Resuming your adventure ---")
    print(history[-1])
else:
    history = []
    inventory = []
    gold = 0
    my_hp = 30                       # a new game starts with an empty pack
    scene = ask_gemma(prompt)
    history.append(scene)
    print(scene)

while True:
    raw = input("> ").strip()
    choice = raw.lower()
    if len(raw) == 1:
        raw = raw.upper()
    match choice:
        case "fight":
            result, my_hp = battle(inventory, my_hp)
            if result == "Win!":
                loot = generate_loot()
                print(f"you have slain the enemy and received {loot} as a reward")
                outcome =f"The player just fought the enemy before them and WON —the enemy is defeated and the player found {loot}"
                if loot == "Gold Coins":
                    amount = random.randint(5, 50)
                    gold = gold + amount
                    print(f"You recieved {amount} gold coins")
                else:
                    add_to_inventory(inventory, loot)
                show_inventory(inventory)

            elif result == "fled":
                outcome = "The player fled from the battle, escaping but leaving the enemy undefeated."
       
            else:
                outcome = "The player just fought the enemy and lost, barely surviving, gravely wounded."
                my_hp = 1
            history.append("(" + outcome + ")")
            story_so_far = "\n".join(history)
            prompt = f"the story so far:\n{story_so_far}\n\n{outcome} Narrate the immediate aftermath of the battle in about 150 words, then ask what the player does next."
            scene = ask_gemma(prompt)
            history.append(scene)
            print(scene)
            continue

        case "save":
            with open("savegame.json", "w") as f:
                json.dump({"history": history, "inventory": inventory, "gold": gold, "my_hp" : my_hp}, f)
            print("Game saved!")
            continue

        case "quit":
            with open("savegame.json", "w") as f:
                json.dump({"history": history, "inventory": inventory, "gold": gold, "my_hp" : my_hp}, f)
            print("Game saved. Farewell!")
            break

        case "inventory":
            show_inventory(inventory)
            continue

        case "gold":
            print(f"You have {gold} gold coins")
            continue

        case "shop":
            gold = open_shop(gold, inventory)
            continue


        case "hp":
            print(my_hp)
            continue

        case "heal":
            if "Health Potion" in inventory:
                remove_from_inventory(inventory, "Health Potion")
                healed = random.randint(5, 10)
                my_hp = min(my_hp + healed, 30)
                print(f"You healed {healed} hp, and your new total is {my_hp} hp")
            else:
                print("You have no potions.")
            continue
 
        case _:
            if len(raw) == 1 and raw in "ABCD":
                last_scene = history[-1]                  # the scene that offered the options
                for line in last_scene.splitlines():      # check it line by line
                    line = line.strip()
                    if line.startswith(raw + ")"):        # found the line like "A) Cautiously..."
                        raw = line[3:].strip()            # keep just the text after "A) "
                        break
            history.append(raw)
            story_so_far = "\n".join(history)
            prompt = f"the story so far:\n{story_so_far}\n\nThe player has just chosen: {raw}\n\nContinue the story in about 200 words, then ask what they do next. If the player's choice is a single letter, match it to the most recent A/B/C/D options you offered and continue from exactly that choice. If the story has reached a truly satisfying, final conclusion — the central quest resolved, or the hero's death — then end the tale instead of offering choices, and write THE END (in capitals) on its own line."
            scene = ask_gemma(prompt)
            history.append(scene)
            print(scene)
            if "THE END" in scene:
                print("\n~ Your adventure is complete. ~")
                if os.path.exists("savegame.json"):
                    os.remove("savegame.json")
                break

