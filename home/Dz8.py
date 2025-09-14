
def one(list1,list2):
    list1.extend(list2)
    print(set(list1))
    
def two(i,list0,list1):
    for i in list1:
        list0 = list0[i] + list1[i]
    print(list0)



    



def main():
    i = 0
    list0 = []
    list1 = [1,2,3]
    list2 = [1,2,10]
    
    one(list1,list2)
    two(i,list0,list1)

if __name__ == "__main__":
    main()


     
         