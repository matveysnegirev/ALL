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

# Класс для построения графиков (исправленный)

class laybreri:
    def __init__(self, name, name_R, magassin, tovar, kol_vo):
        self.name = name
        self.name_R = name_R
        self.magasin = magassin
        self.tovar = tovar
        self.kol_vo = kol_vo
    def getar(self):
        return list(self.name, self.name_R, self.magasin, self.tovar, self.kol_vo)




class read_(laybreri):
    def __init__(self, name, name_R, magassin, tovar, kol_vo):
        super().__init__(self, name, name_R, magassin, tovar, kol_vo)
    def getar(self):
            return super().getar().append(self.articul_count)
      
class write_(laybreri):
    def __init__(self, name, name_R, magassin, tovar, kol_vo):
        super().__init__(self, name, name_R, magassin, tovar, kol_vo)
    def getar(self):
            return super().getar().append(self.articul_count)
      


#######################################################################
# Хранилище данных пользователей
user_data = {}

# Обработчик команды /start
@dp.message(Command("start"))
async def start_command(message: types.Message):
    user_id = message.from_user.id
    # Очищаем предыдущие данные пользователя
    if user_id in user_data:
        del user_data[user_id]

    await message.answer(
        "👋 Привет! Я бот заказов.\n"
        " вот что я умею\n "
        "/start - начать заново\n "
        "/further - составление заявки\n"
        "/cancel - отменить текущую операцию"
        
    )


# Обработчик команды /further
@dp.message(Command("further"))
async def help_command(message: types.Message):
    await message.answer(
        "📖 Как использовать бота:\n"
        "1. Введите своё имя фамилию и отчество,Введите улицу магазина \n"
        "2. Выберите из списка нужный товар и укажите его количество в коробках\n"
        "   Пример:\n"
        " 1)Петров Василий Иванович , ул.любинская 4/8"
        " 2)Эскимо 5 коробок\n"
        "/restart - начать заново\n"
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

    try:
        # Просим числа из сообщения
        parts = message.text.split()
        numbers = []
        for part in parts:
            number = float(part.strip())
            numbers.append(number)

        if user_id not in user_data:
            # Первое сообщение - имя пользователя 
            user_data[user_id] = {'x': numbers}
            await message.answer(f"✅ Сохранены значения X: {numbers}\nТеперь введите Район")

           
            # Используем класс Plot
            plotter = laybreri()
            plot_buf = plotter.create_plot()

            # Очищаем данные пользователя
            del user_data[user_id]
    except ValueError:
        if user_id in user_data and 'x' in user_data[user_id] and 'y' not in user_data[user_id]:
            # Ошибка при вводе Y
            await message.answer("❌ Неверный формат чисел для Y! Отправь значения Y через запятую (например: 10,20,30,40,50)")
        else:
            # Ошибка при вводе X
            await message.answer("❌ Неверный формат чисел! Отправь числа через запятую (например: 1,2,3,4,5)")

# Запуск бота
async def main():
    print("")
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())