import logging
import os

import requests
from dotenv import load_dotenv
from telebot import TeleBot, types


load_dotenv()

TG_TOKEN = os.getenv('TG_TOKEN')
if TG_TOKEN is None:
    raise ValueError("TG_TOKEN environment variable is not set")

bot = TeleBot(token=TG_TOKEN)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
)

URL = 'https://api.thecatapi.com/v1/images/search'
URL_RESERVE = 'https://api.thedogapi.com/v1/images/search'


def get_new_image():
    try:
        response = requests.get(URL)
    except Exception as error:
        logging.error(f'Ошибка при запросе к основному API: {error}')
        new_url = URL_RESERVE
        response = requests.get(new_url)

    response = response.json()
    random_cat = response[0].get('url')
    return random_cat


@bot.message_handler(commands=['newcat'])
def new_cat(message):
    chat = message.chat
    bot.send_photo(chat.id, get_new_image())


@bot.message_handler(commands=['start'])
def wake_up(message):
    chat = message.chat
    name = message.chat.first_name
    # Создаём объект клавиатуры:
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    # Создаём объект кнопки:
    button_newcat = types.KeyboardButton('/newcat')
    # Добавляем объект кнопки на клавиатуру:
    keyboard.add(button_newcat)

    bot.send_message(
        chat_id=chat.id,
        text=f'Привет, {name}. Посмотри, какого котика я тебе нашёл',
        # Отправляем клавиатуру в сообщении бота: передаём объект клавиатуры
        # в параметр reply_markup объекта send_message.
        # Telegram-клиент "запомнит" клавиатуру и будет отображать её в интерфейсе бота.
        reply_markup=keyboard,
    )

    bot.send_photo(chat.id, get_new_image())


@bot.message_handler(content_types=['text'])
def say_hi(message):
    # Из объекта message получаем данные о чате, из которого пришло сообщение,
    # и сохраняем эти данные в переменную chat.
    chat = message.chat
    # Получаем id чата:
    chat_id = chat.id
    # В ответ на любое текстовое сообщение в тот же чат
    # будет отправлено сообщение 'Привет, я KittyBot!'
    bot.send_message(chat_id=chat_id, text='Привет, я KittyBot!')


# Метод polling() запускает процесс; приложение начнёт
# отправлять регулярные запросы для получения входящих сообщений.
def main():
    bot.polling()


if __name__ == '__main__':
    main()
