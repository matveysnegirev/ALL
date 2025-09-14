def one(matrica):
    count = 0
    total = 0
    for list in  matrica:
        for element in list:
            count += 1
            total += element
    return total / count
def two(name,marks):
    total = 0 
    count = 0
    listik=[]
    for list in marks:
        for mark in list:
            count += 1
            total += mark
        average = total / count
        listik.append(average)

    index = 0
    max = listik[index]
    count = 0

    for element in listik:
        count += 1
        if element > max:
            max = element
            index = count
        else:
            continue

    student = name[index]
    return student, max
    
def main():    
    matrica = [[89767795,56,0,86,0,-83455456],
               [1,3,5,5,6,0],
               [1,3,5456,0]]
    average = one(matrica)
    print(int(average))

    name =  ["Алина" , "Марк" , "Евгений"]
    marks = [
        [4,4,5,2,3,1,5,5,5,5],
        [5,4,3,5,5,4,3,2,5,3],
        [5,4,5,4,5,4,5,2,2,4]
        ]
    print(two(name,marks))

if __name__ == "__main__":
    main()
























