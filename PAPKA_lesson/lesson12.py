class laybreri():
    def __init__(self, title, avtor, item_id):
        self.title = title
        self.avtor = avtor 
        self.item_id = item_id
        self.status = False
    def setattribut(self, status):
        self.status = status

    def getar(self):
        return list(self.title, self.avtor, self.item_id)

class book(laybreri):
    def __init__(self, title, avtor, item_id, num_of_shids):
        super().__init__(title, avtor, item_id)
        self.num_of_shids = num_of_shids

    def getar(self):
        return super().getar().append(self.num_of_shids)
  
    def print(self):
        print(f"Вся информация о книге:{self.title},{self.avtor},{self.item_id},{self.num_of_shids}")

    def gettime_to_read(self):
        return self.num_of_shids / 30


class disk(laybreri):
    def __init__(self, title, avtor, item_id, time):
        super().__init__(title, avtor, item_id)
        self.time = time

    def getar(self):
        return super().getar().append(self.time)
        
    def print(self):
        print(f"Вся информация о книге:{self.title},{self.avtor},{self.item_id},{self.time}")

    def gettime_to_which(self):
        return self.time * 60
    

class Jurnal(laybreri):
    def __init__(self, title, avtor, item_id, articul_count):
        super().__init__(title, avtor, item_id)
        self.articul_count = articul_count

    def getar(self):
        return super().getar().append(self.articul_count)
        
    def print(self):
        print(f"Вся информация о книге:{self.title},{self.avtor},{self.item_id},{self.articul_count}")

    def gettimetoread(self, num_of_shids_1_artikl):
        return (self.articul_count * num_of_shids_1_artikl) / 30

def main():
    book1 = book("1984","Блум","90",234)
    disk1 = disk("taksi","hec","57",9087)
    Jurnal1 = Jurnal("pleer","hgh","mo",12)

    book1.print()
    disk1.print()
    Jurnal1.print()

    book1.setattribut(True)
    disk1.setattribut(True)
    Jurnal1.setattribut(True)


    book1.print()
    disk1.print()
    Jurnal1.print()

    print(f"{book1.gettime_to_read()} часов ")
    print(f"{disk1.gettime_to_which()} секунды")
    print(f"{Jurnal1.gettimetoread(15)} часов")
if __name__ == "__main__":
    main()
    