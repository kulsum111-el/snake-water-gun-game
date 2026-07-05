import random
print("\n----------------SNAKE WATER GUN GAME----------------\n")
choices={
            1:"Snake",
            2:"Water",
            3:"Gun",
        }

def info():  
    player_score=0
    computer_score=0
    while True:
        
        player=int(input("\nEnter Your Choice:\n1.Snake\n2.water\n3.Gun\n: "))
        computer=random.randint(1,3)
        if player not in choices:
            print("\nInvalid choice please enter 1,2,or 3 . ")
            continue
        print("\nPlayer chose:",choices[player])
        print("Computer chose:",choices[computer])        
        if player==computer:
            print("Its a Draw!")
        elif player==1 and computer==2 or player==2 and computer==3 or player==3 and computer==1:
            print("Player won!")
            player_score=player_score+1 
        else:
            print("Computer won!")
            computer_score=computer_score+1
        print(f"Score of Player :",player_score)
        print(f"Score of Computer :",computer_score)
        choice2=int(input("\nDo You Want to Play Again??\n1.Yes\n2.No\n"))
        if choice2==2:
             print("\nGAME END.\n")
             break       
info()






