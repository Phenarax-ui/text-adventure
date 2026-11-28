from inventory import add_to_inventory
gold = 50
inventory = []
prices = {"Health Potion": 10, "Mana Potion": 12, "Sword": 25, "Shield": 20}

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
        shop_check = input("what do you want to check? ").title()
        if shop_check == "Leave":
            break
        if shop_check in prices:
            print(f"{shop_check} is {prices[shop_check]} gold coins")
            decision = input(f"would you like to purchase {shop_check} ").lower()
            if decision in  ["yes", "purchase"]:
                gold = purchase_item(gold, shop_check, inventory)
            else:
                print("Maybe you'll buy next time")
        else:
            print("we dont have that")

    print(f"Gold left: {gold}")
    print(f"Inventory: {inventory}")
    return(gold)

if __name__ == "__main__":
    gold= open_shop(gold, inventory)
    inventory=[]
    open_shop(gold, inventory)