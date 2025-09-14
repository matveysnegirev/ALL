def one(var1):
    for item in range (var1 + 1):
        for number in range (item):
            print(number+1, end='') 
        print()
def two(k):
    list = [ 1, 2, 3, 4, 5, 6, 7, 8, 9 ]

    total = 0

    for item in list:
        for element in list:
            total = item * element
            if k<=1:
                print("error")
                break
            if element % k != 0 :
                print(f"{item} * {element} = {total}")
        print()
def three(n):
   for i in range(2,n):
        if i % 2 != 0 or i % 3 != 0 or i % 5 != 0 or i == 5 :
            print(i)
        else:
            print("это не простое число")
                                                                                                                                                        
def four():
    listik = [
        [354, 343, 564, 675, 867],
        [51, 290, 35, 50, 29, 10],
        [16, 435, 356, 123, 324],
        [3245, 45, 27, 8, 1]
    ]

#def five():
# list[a,b,c,d,e,f,h]
#def six():
#def seven():

def main():
    while True:
        task = input("выберите номер задачи (1-7) -> ")

        if task == "q":
            print('выход из программы')
            break
        if task == "1":
            var1 = int(input("введите число -> "))
            one(var1)
        elif task == "2":
            k = int(input("введите число чтобы пропустить числа при счёте-> "))
            two(k)
        elif task == "3":
            n = int(input("введите число (N > 1) -> ")) 
            three(n)
        elif task == "4":
            four()
        # elif task == "5":
        #       five()
        # elif task == "6":
        #       six()
        # elif task == "7":
        #       seven()
        else:
            print("error")
if __name__=="__main__":
    main()