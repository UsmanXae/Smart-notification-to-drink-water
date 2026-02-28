import telebot
import time
import threading

bot = telebot.TeleBot('8340928546:AAERQRkFb9OFg7Dw9gYxftjjCa1HZBQw0kU')

water_amount = 0
reminder_hours = 0


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Введите /setreminder и час, в котором бот будет напоминать вам пить воду.\n"
                                      "/drank количество воды в литрах, будет отправлять боту сколько вы уже выпили.\n"
                                      "Бот будет отслеживать, сколько воды вы выпили за день и напомнит, если вы не достигнете рекомендованного количества.\n"
                                      "/status покажет сколько воды еще нужно выпить за день")

def reminder(chat_id):
    while True:
        time.sleep(reminder_hours * 10)
        bot.send_message(chat_id, "Не забывай пить воду! Выпей стакан воды.")

@bot.message_handler(commands=['setreminder'])
def setreminder(message):
    global reminder_hours
    try:
        reminder_hours = int(message.text.split(' ')[1])
        bot.send_message(message.chat.id, f"Напоминание через каждые {reminder_hours} часов")
        threading.Thread(target=reminder, args=(message.chat.id,)).start()
    except:
        bot.send_message(message.chat.id,"Напиши /setreminder 1")
@bot.message_handler(commands=['drank'])
def drank(message):
    global water_amount
    try:
        amount = int(message.text.split(' ')[1])
        water_amount += amount
        bot.send_message(message.chat.id,f"Добавлено {amount}мл воды")
    except:
        bot.send_message(message.chat.id, "Напиши /drank 300")

@bot.message_handler(commands=['status'])
def status(message):
    goal = 2000
    left = goal - water_amount
    if left <= 0:
        bot.send_message(message.chat.id, "Поздравляю вы выпили 2 литра воды")
    else:
        bot.send_message(message.chat.id,f"За сегодня вы выпили {water_amount}мл воды, необходимо еще {left}мл воды")
bot.polling()
