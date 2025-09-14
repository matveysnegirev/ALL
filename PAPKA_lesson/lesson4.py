import random

list = ['камень' , "ножницы" , "бумага" "-> "]

while True:  
    user_choice = input("камень , ножницы , бумага -> "  )
    
    if(user_choice == 'q'):
        print("выход.")
        break
    
    comp_choice = random.choice(list)

    if(user_choice == comp_choice):
        print("Ничья")
    elif(user_choice == "бумага" and comp_choice == 'камень')or\
        (user_choice == "камень" and comp_choice == 'ножницы')or\
        (user_choice == "ножницы" and comp_choice == 'бумага'):
        print('вы выиграли')
    else:
        print('вы проиграли')
