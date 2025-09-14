def table():
    list = [ 1, 2, 3, 4, 5, 6, 7, 8, 9 ]

    total = 0

    for item in list:
        for element in list:
            total = item * element
            if total <= 50:
                print(f"{item} * {element} = {total}")
        print()
def sublist():
    listik = [
        [1, 3, 4, 5, 67],
        [1, 2, 3, 5, 2, 1],
        [1, 435, 356, 123, 324],
        [3245, 45, 2, 0, 8]
    ]

    while True:
        choice = input("Выберите условие (1-3) -> ")
        if choice == "q":
            print('выход из программы')
            break
        else:        
            if (choice == "1"):
                for item in listik:
                    for numer in item:
                        if numer % 2 == 0:
                            print(numer)
            elif (choice == "2"):
                for item in listik:
                    for numer in item:
                        if numer % 2 != 0:
                            print(numer)
            
            elif (choice == "3"):
                num = int(input("Выберите целое число -> "))
                count = 0

                for item in listik:
                    for numer in item:
                        if numer != 0 :
                            if numer % num == 0:
                                count += 1
                                print(numer)
                        else:
                            print("error")
                        
                if count == 0:
                    print("Числа такого в списке нет")
                        
                          
            else:
                print('error')

def main():
    sublist()
if __name__=="__main__":
    main()