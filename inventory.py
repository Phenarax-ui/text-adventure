#add item to inventory
def add_to_inventory(inventory, item):
    inventory.append(item)


#show inventory print inventory 
def show_inventory(inventory):
    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print(item)
        


#remove item from inventory
def remove_from_inventory(inventory, item):
    if item in inventory:
        inventory.remove(item)
        print(f"{item} has been removed from your inventory.")
    else:
        print(f"{item} is not in your inventory.")