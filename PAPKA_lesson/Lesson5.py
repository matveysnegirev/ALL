import random
def cymmator(var1, var2):

    if var1 >= var2:
        step = -1
    else:
        step = 1
    sum = 0

    for item in range(var1, var2, step):
        sum += item

    print(sum)
def meddiana():
    list = [9,8,7,6] 
    for item in range(1,11):
        list.append(random.randint(1,1000))
    count = 0
    sum = 0 
    meddiana = 0
    for item in list:
        count += 1
        sum += item
    
    meddiana = sum / count
    print(meddiana)
def main():
    while True:
        task = input("выберите номер задачи (1-2) -> ")

        if task == "q":
            print('выход из программы')
            break

        if task == "1":
            var1 = int(input("vvedite ONE chislo -> "))
            var2 = int(input("vvedite 2 chislo -> "))
            cymmator(var1, var2)
        elif task == "2":
            meddiana()
        else:
            print("error")


if __name__=="__main__":
    main()