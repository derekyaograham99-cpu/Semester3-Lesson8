# In class, we went through the basic use of dictionary.
# In this homework, you are to play the role of an RPG player, and keep track of your inventory.
# a website you can use to test out your code is: https://www.w3schools.com/python/trypython.asp?filename=demo_compiler
# Currently, you have 200 gold, 50 gems, 15 potions, and 90 daggers.

inventory = {"gold": 200, "gem": 50, "potion": 15, "dagger": 90}
inventory2 = {"gold": 250, "gem": 50, "potion": 15, "dagger": 80}
inventory3 = {"gold": 250, "gem": 50, "potion": 15, "dagger": 80, "apple": 10}
inventory4 = {"gold": 250, "gem": 30, "potion": 25, "dagger": 80, "apple": 10}

# You threw 10 daggers to defeat an enemy, and you are awarded with 50 gold.
# TODO: make these changes to the inventory
print("After defeating an enemy with 50 daggers, your inventory is: ",inventory2 )

# The enemy dropped 10 apples, and you picked them up.
# TODO: add 10 apples to the inventory
print("After picking up the enemy's apples, your inventory is: ", inventory3)


# You bought 10 potions with 20 gems from a merchant
# TODO: make these changes to the inventory
print("After buying the potions, your inventory is: ", inventory4)
