import telebot

bot = telebot.TeleBot("8743994174:AAGNvd2OWj6-QJKoaXdDR8LjoELRwFYEX04")

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    users[message.chat.id] = 0
    
    bot.send_message(message.chat.id,
    "👉 Step 1:\nএই লিংকে গিয়ে আসো:\nhttps://omg10.com/4/10878904\n\nতারপর লিখো /done1")

@bot.message_handler(commands=['done1'])
def done1(message):
    if users.get(message.chat.id) == 0:
        users[message.chat.id] = 1
        
        bot.send_message(message.chat.id,
        "👉 Step 2:\nএই লিংকে গিয়ে আসো:\nhttps://www.profitablecpmratenetwork.com/wuimq68uzt?key=bbc8ffe363424ee82aff59fde72d641b\n\nতারপর লিখো /done2")

@bot.message_handler(commands=['done2'])
def done2(message):
    if users.get(message.chat.id) == 1:
        users[message.chat.id] = 2
        
        bot.send_message(message.chat.id,
        "🎬 তোমার ভিডিও:\nhttps://youtu.be/jlRMFzx7D5c?si=p1RoDz9iG5uFfgsd")

bot.polling()