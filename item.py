"""
Written by Omar Hamada to be submitted to the KU Hackathon
This is the item class created for the game on main hackathon.py
This was created in one long sitting started at 5 pm on 4/18/2026
"""
import random
class Item:
    def __init__(self):
        #holds the needed values for an item for the game
        self.name = ""
        self.time = random.randint(1,3)
        self.completed = False
        self.quantity = 0
        
        
        
