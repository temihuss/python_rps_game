import random
choices= { 0: "ROCK",
          1: "PAPER",
          2: "SCISSOR"
}
while True:
    user_input= input("Rock, paper, scissors ? (R/P/S) "). upper()

    computer_choice= random.randint(0,2)
    
    if user_input != "R" and user_input!= "S" and user_input!="P":
        print("Invalid Input! Enter again!")
    
    elif user_input== "R" and computer_choice== 2:
        print('''You won! 
              You chose rock🪨,
              Computer chose scissors✂️ ''')

    elif user_input== "R" and computer_choice== 1:
        print('''You Lost!
              You chose rock🪨,
              Computer chose paper 📄 ''')

    elif user_input== "P" and computer_choice==0:
        print('''You won! 
              You chose paper 📄,
              Computer chose rock🪨''')

    elif user_input== "P" and computer_choice== 2:
        print('''You Lost!
              You chose paper,
              Computer chose scissors✂️ ''')
    
    elif user_input== "S" and computer_choice== 0:
        print('''You Lost!
              You chose scissors✂️ ,
              Computer chose rock🪨''')

    elif user_input== "S" and computer_choice== 1:
        print('''You won! 
              You chose scissors✂️ ,
              Computer chose paper 📄''')

    else:
        print("Draw!")

    ask_user= input("Do you want to continue? y/n "). lower()

    if ask_user=="n":
        print("Thanks!")




    




