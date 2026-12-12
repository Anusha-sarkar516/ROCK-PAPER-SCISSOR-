# -*- coding: utf-8 -*-
"""
Created on Sat Dec 12 22:36:44 2026

@author: anush
"""

import random
user_choice=int(input("Enter your choice:Type 0 for rock,1 for paper,2 for scissor\n"))
computer_choice=random.randint(0,2)
print("Computer choice:")
print(computer_choice)
if computer_choice==user_choice:
    print("IT'S A DRAW.")
elif computer_choice > user_choice:
    print("YOU LOSE.")
elif user_choice < computer_choice:
    print("YOU WIN.")
elif computer_choice==0 and user_choice==2:
    print("YOU LOSE.")
elif user_choice==0 and computer_choice==2:
    print("YOU WIN.")