#№1
# var = int(input("Введите текущее время в часах (1-24) => "))

# if ( var >= 1 and var < 24 ):
#     if ( var >= 6 and var < 12 ):
#         print("сейчас утро")
#     elif ( var >= 12 and var < 18 ):
#             print("сейчас день")
#     elif ( var >= 18 and var < 24 ):
#         print("сейчас вечер")
#     else:
#         print("сейчас ночь")
# else:
#      print("некоректный ввод")

#№2
number = int(input("Введите число от 1 до 150 => "))
sotka = 100
poltos = 50
if  ( number < poltos ):
    print(f"chislo {number} menshe {poltos}")
elif(number > sotka):
    print(f"chislo {number} bolshe {sotka}")
elif(number > poltos and number < sotka):
    print(f"chislo {number} bolshe {poltos} and menshe {sotka}")
elif(number == poltos):
    print(f"chislo ravno {number} ")
else:
    print(f"chislo ravno {sotka}")

           
           

