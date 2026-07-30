from telebot import *
import webbrowser
import sqlite3


bot = telebot.TeleBot('8986023151:AAGJ3xDZxM8Z3bYz31IOwyta0yK5W4alqTU')

@bot.message_handler(commands=['eblan'])
def start(message):
    Hi = open('./HI.mp3', 'rb')
    bot.send_voice(message.chat.id, Hi)

@bot.message_handler(commands=['rasp'])
def raspisanie(message):
    webbrowser.open('https://bla-bla-bla-ble-ble-ble.vercel.app')



@bot.message_handler()
def gdz (message):
    if message.text.lower() == 'гдз':
        GDZ = types.InlineKeyboardMarkup()
        R = types.InlineKeyboardButton (text='Алгебра', url='https://budu5.com/gdz/view/296')
        M = types.InlineKeyboardButton (text='Русский', url='https://budu5.com/gdz/view/73')
        GDZ.row(R, M)
        More = types.InlineKeyboardButton (text='Ещё', callback_data='more')
        GDZ.row(More)
        bot.reply_to(message, "Выбирай предмет:", reply_markup=GDZ) 

@bot.callback_query_handler(func=lambda callback: True)
def more(callback):
    if callback.data == 'more':
        bot.send_message(callback.message.chat.id, "Обойдёшся пока что")

bot.polling(none_stop=True)