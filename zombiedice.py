def interface():
    print('----------Zombie_Dice----------')
    print('====================================')
print(interface())

def take_die_from_bag (dicebag):
    from random import choice
    die_taken = choice(dicebag)
    dicebag.remove(die_taken)
    return die_taken


dicebag = ['r','r','r','y','y','y','y','g','g','g','g','g','g']
for _ in range (3) :
    print(take_die_from_bag(dicebag))
print(dicebag)

def rolldice(die)

import random
def colour_dice(dice_c):
    if dice_c == Red:
       instruction = random.randint.red()
       print(instruction) 
    elif dice_c == Yellow:
        print(instruvtion)
        instruction = random.randint.Yellow()
    elif dice_c == Green:
        instruction = random.randint.Green()
        print(instruction) 
    return colour_dice


total_brains = 0
def total_brains(brains):
    if dice_taken == brains:
        total_brains = total_brains + 1
        print(total_brains)
    elif dice_taken != brains:
        print(total_brains)

    if total_brains == 13:
        print("you have won the game ")
    return total_brains

# total_brains = 0
# def total_brains(brains):
#     if roll == brains:
#         total_brains = total_brains + 1
#         print(total_brains)
#     elif roll != brains:
#         print(total_brains)

#     if total_brains == 13:
#         print("you have won the game ")
#     return total_brains#


