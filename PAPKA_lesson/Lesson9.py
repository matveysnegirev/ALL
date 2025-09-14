###############################
class student:
    name = ""
    number = ""
    age = 0

###############################
    def __init__(self, Name, Number, Age):
        self.name = Name
        self.number = Number
        self.age = Age

    def setATTr(self, NEWName, NEWNumber, NEWAge):
        self.name = NEWName
        self.number = NEWNumber
        self.age = NEWAge

###############################
    def getName(self):
            return self.name
    def getNumber(self):
            return self.number
    def getAge(self):
            return self.age

###############################
    def printAllInfo(self):
        print(f"Имя : {self.name}, Номер: {self.number} , Возраст : {self.age} ")
###############################
    def saveToFile(self, fileName):
        try:
            with open(fileName, 'w', encoding='utf-8') as file:
                file.write(f"Имя : {self.name}\n")
                file.write(f"Номер : {self.number}\n")
                file.write(f"Возраст : {self.age}\n")
        finally:
            print(f"Информация успешно сохранена в файл {fileName}!")

    @staticmethod
    def readFromFile(fileName):
        try:
            with open(fileName, 'r', encoding='utf-8') as file:
                fileData = file.read()
                return fileData
        except FileNotFoundError:
            return f"Файл {fileName} не найден!"
###############################

def task1():
    Objeckt1 = student("Ivan", 123, 18)
    Objeckt1.printAllInfo()

    Objeckt1.setATTr("Олег",400,20)
    Objeckt1.printAllInfo()
###############################
    Objeckt2 = student("Sveta", 800, 12)
    Objeckt2.printAllInfo()

    Objeckt2.setATTr("Sveta",800,15)
    Objeckt2.printAllInfo()
###############################
def task2():
    Objeckt1 = student("ylyana", 120, 17)
    Objeckt1.saveToFile("f.txt")

    print(Objeckt1.readFromFile("f.txt"))
###############################
def main():
    task2()
###############################
if __name__ == "__main__":
    main()
###############################
