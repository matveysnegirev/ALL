import os
def task1(fileName):
    with open(fileName, "a+" , encoding="utf-8") as file1:
        for i in range(1, 5):
            file1.write("новая строка! \n")
        
        file1.seek(0)

        print(file1.read())

        file1.truncate(0)

        print(file1.read)

def task2(a, b, operetion,fileName):
    with open(fileName, "w+" , encoding="utf-8") as file2:
        if operetion == "+":
            file2.write(f"результат операции {a} {operetion} {b} = {a+b}")
        elif operetion == "-":
            file2.write(f"результат операции {a} {operetion} {b} = {a-b}")
        elif operetion == "*":
            file2.write(f"результат операции {a} {operetion} {b} = {a*b}")
        elif operetion == "/":
            file2.write(f"результат операции {a} {operetion} {b} = {a/b}")
        else:
            print("errore")

    with open(fileName, "r" , encoding="utf-8") as file2:        
        print(file2.read())



def main():
    task1("english/Cpravka.txt")
    a = float(input("введите первое чило -> "))
    b = float(input("введите второе чило -> "))
    operetion = input("введите (+,-,*,/)-> ")

    catalogList = os.listdir()
    print(catalogList)

    for item in catalogList:
        if item == "tg":
            path = item 

    path = path + "/f.txt"


    task2(a,b,operetion,path)

if __name__ == "__main__":
    main()