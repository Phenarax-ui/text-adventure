from inventory import add_to_inventory, remove_from_inventory, show_inventory
gold = 50
inventory = []
prices = {"Health Potion": 10, "Mana Potion": 12, "Sword": 25, "Shield": 20}
sell_prices = {"Health Potion": 5, "Mana Potion": 6,
             "Sword": 13, "Shield": 10, 
             "Magic Sword" : 150, "Legendary Shield" : 125,
               "Dragon Armor" : 300
               }

def purchase_item(gold, item, inventory):
    if gold < prices[item]:
        print("Sorry, not enough gold")
    else:
        print(f"you purchased {item} {prices[item]}")
        gold = gold - prices[item]
        add_to_inventory(inventory, item)
        
    return gold 

#prints items and their prices


def open_shop(gold, inventory):
    # Ask the player what they want to check, then print its price, or a message if the shop
    for item in prices:
        print(f"{item} costs {prices[item]} gold coins.")
    
    while True:
        shop_check = input("What do you want to check? ").title()
        if shop_check == "Leave":
            break
        elif shop_check in prices:
            print(f"{shop_check} is {prices[shop_check]} gold coins")
            decision = input(f"Would you like to purchase {shop_check} ").lower()
            if decision in  ["yes", "purchase"]:
                gold = purchase_item(gold, shop_check, inventory)
            else:
                print("Maybe you'll buy next time")
        elif shop_check == "Sell":
            show_inventory(inventory)
            item = input("What would you like to sell? ").title()
            decision = input(f"Would you like to sell {item}? ").lower()
            if decision in ["yes", "sell"]:
                gold = sell_items(inventory, item, gold)
            if decision in ["no", "dont sell"]:
                show_inventory(inventory)
        else:
            print("we dont have that")

    print(f"Gold left: {gold}")
    print(f"Inventory: {inventory}")
    return(gold)

def sell_items(inventory, item, gold):
    if item in inventory and item in sell_prices:
        remove_from_inventory(inventory, item)
        gold = gold + sell_prices[item]
        print(f"{item} sold for {sell_prices[item]}")
    else:
        print("We can't buy that")
    return gold







if __name__ == "__main__":
    gold= open_shop(gold, inventory)
    inventory=[]
    open_shop(gold, inventory)