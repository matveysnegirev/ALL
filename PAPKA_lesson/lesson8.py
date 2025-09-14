import random
def task1(matrix1, matrix2):
    currectNum = 0
    result = []

    for sublist1 in matrix1:
        for item1 in sublist1:
            currectNum = item1 

            for sublist2 in matrix2:
                for item2 in sublist2:           
                    if currectNum == item2:
                        result.append(currectNum)
                    else:
                        continue
    return result


def task2(leters,N):
    numbers = []
    result = []
    for i in range(1,10):
        numbers.append(random.randint(1,10))

    num = int (N / 2)
    for item in range(1, N + 1):
        result.append(str(random.choice(leters)) + str(random.choice(numbers)))
 
    return result


def main():
    matrix1 = [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ]
    matrix2 = [
        [0,1,2,3],
        [4,6,5,6],
        [7,8,7,9],
        [10,11,8,12]
    ]

    print(task1(matrix1,matrix2))

    leters = ['a','g','g','h','y','t','r','e','w','s']

    N = int(input('ВВЕДИТЕ ДЛИНУ ПАРОЛЯ'))
    print(task2(leters,N))

if __name__ == "__main__":
    main()

























