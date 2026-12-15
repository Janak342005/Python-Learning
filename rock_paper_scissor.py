# We have two users one computer and one user
import random

possiblity = ['rock', 'paper', 'scissor']

winning_possiblity = {'rock':'scissor', 'paper':'rock', 'scissor':'paper'}

computer_choice = random.choice(possiblity).lower()

def rock_paper_scissor():

  user_choice = str(input("Choose rock paper or scissor: ")).lower()

  if user_choice.lower() == computer_choice.lower():
    print("Its  a tie")
  elif winning_possiblity[user_choice] == computer_choice:
    print("The user have won")
  else:
    print("Computer have won")

rock_paper_scissor()
