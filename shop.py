from inventory import add_to_inventory
gold = 50
inventory = []
prices = {"Health Potion": 10, "Mana Potion": 12, "Sword": 25, "Shield": 20}

def purchase_item(gold, items, inventory):
    if gold < prices[items]:
        print("Sorry, not enough gold")
    else:
        print(f"you purchased {items} {prices[items]}")
        gold = gold - prices[items]
        add_to_inventory(inventory, items)
        
    return gold 

#prints items and their prices
for items in prices:
    print(f"{items} costs {prices[items]} gold coins.")

# Ask the player what they want to check, then print its price, or a message if the shop
shop_check = input("what do you want to check? ").title()
if shop_check in prices:
    print(f"{shop_check} is {prices[shop_check]} gold coins")
    decision = input(f"would you like to purcase {shop_check} ").lower()
    if decision in  ["yes", "purchase"]:
        gold = purchase_item(gold, shop_check, inventory)
    else:
        print("Maybe you'll buy next time")
else:
    print("we dont have that")

print(f"Gold left: {gold}")
print(f"Inventory: {inventory}")