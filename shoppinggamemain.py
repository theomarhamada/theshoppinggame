"""
Written by Omar Hamada to be submitted to the KU Hackathon
This is the code for a grocery game that lets the user input their groceries and quantity, and allows them to play a game
to get the groceries in time. My code requires a custom made item class in a file called item.py
I would like to add a "finished early" button that lets the user escape the timer if they finish the task early but I don't really know
how to do that.
This was created in one long sitting started at 5 pm on 4/18/2026
"""
from item import Item
import time
def obtainlist():
    #obtains a dictionary with an item and count from the user
    grocerylist=dict([])
    ask=True
    while ask:
        grocery = input("Enter a grocery: ")
        numask=True
        while numask:
            grocnum=input("How many of this grocery: ")
            if grocnum.isdigit():
                numask=False
            else:
                print("Invalid input. Number of grocery must be an integer")
        grocnum=int(grocnum)
        grocerylist[grocery]=grocnum
        ask2=True
        while ask2:
            askquest=input("Is that all the items?(yes/no): ").lower()
            if askquest == "yes" or askquest == "y":
                ask=False
                ask2=False
            elif askquest == "no" or askquest=="n":
                ask2=False
            else:
                print("Bad input, please enter 'yes', 'y', 'no', or 'n'")
    return grocerylist
def makeitems(itemdict):
    #transforms that dictionary into a list of items with attributes to each item
    itemlist=[]
    for item,num in itemdict.items():
        itemz = Item()
        itemz.name = item
        itemz.quantity=num
        itemlist.append(itemz)
    return itemlist
def itemtimer(item):
    #takes in an item and gives a timer to complete getting the item in a random amount of time (1,2, or 3 minutes)
    print(f"You have {item.time} minutes to get {item.quantity} {item.name}.")
    for timestamp in range(60*item.time,0,-1):
        print(f"{timestamp//60}:{timestamp%60:02}")
        time.sleep(1)
    ask=True
    while ask:
        completion = input("Times up! Did you complete the task in time?(yes/no): ").lower()
        if completion == "yes" or completion == "y":
            ask=False
            item.completed = True
        elif completion == "no" or completion=="n":
            ask=False
        else:
            print("Bad input, please enter 'yes', 'y', 'no', or 'n'")    
def resultprinter(itemlist):
    #prints the results of the game
    counter=0
    for item in itemlist:
        if item.completed == True:
            counter+=1
            print(f"You got the {item.quantity} {item.name} in time")
        if item.completed == False:
            print(f"You did not get the {item.quantity} {item.name} in time")
    print(f"Final Score: {counter}/{len(itemlist)}")
    print("Thank you for playing!")
def main():
    #the main code of the code
    itemlist=obtainlist()
    newitemlist=makeitems(itemlist)
    for item in newitemlist:
        itemtimer(item)
    resultprinter(newitemlist)
main()   
