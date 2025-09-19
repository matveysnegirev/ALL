# Библиотеки
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import matplotlib.pyplot as plt
import io

# Токен бота
BOT_TOKEN = "8213372742:AAFe9Sypa22b_SgUrOEcXlx4bw9lHr-B1os"

# Создаем бота и диспетчер
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Класс для получения данных от пользователя
class Plot:
    class laybreri:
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

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
        def __init__(self, name, data, list):
    
    # Хранилище данных пользователей
    # user_data = {} 

            # Обработчик команды /help
            @dp.message(Command("help"))
            async def help_command(message: types.Message):
                await message.answer(
                    "📖 Как использовать бота:\n"
                    "1. Введите свою фамилию, имя, отчество\n"
                    "2. Введите Район\n"
                    "3. Введите магазин\n"
                    "4. Выберите из списка нужный товар "
                    "5. Укажите его количество"
                        "Пример:\n"
                    " Петров Василий Иванович\n"
                    " Любинский\n"
                    " Лужайкино\n"
                    " Эскимо"
                    "/start - начать заново\n"
                    "/cancel - отменить текущую операцию"
                )

            # Обработчик команды /cancel для сброса
            @dp.message(Command("cancel"))
            async def cancel_command(message: types.Message):
                user_id = message.from_user.id
                if user_id in user_data:
                    del user_data[user_id]
                await message.answer("🚫 Текущая операция отменена. Напиши /start чтобы начать заново")
                # Обработчик текстовых сообщений
            @dp.message()
            async def handle_message(message: types.Message):
                user_id = message.from_user.id
                
                # Пропускаем команды
                if message.text.startswith('/'):
                    return



                # Сохраняем в буфер
                buf = io.BytesIO()
                plt.savefig(

                )


class OBRABOTCHICK_DANIH(User_name):
    print()

















def main():
    list = ()
    OBRABOTCHICK_DANIH1 =("1984","Блум","90",234)
    disk1 =("taksi","hec","57",9087)
    Jurnal1 =("pleer","hgh","mo",12)

    OBRABOTCHICK_DANIH1.print()
    disk1.print()
    Jurnal1.print()

    print(f"{OBRABOTCHICK_DANIH1.gettime_to_read()} часов ")
    print(f"{disk1.gettime_to_which()} секунды")
    print(f"{Jurnal1.gettimetoread(15)} часов")





if __name__ == "__main__":
    main()