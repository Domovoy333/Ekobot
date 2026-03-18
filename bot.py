import telebot

bot = telebot.TeleBot ("8317031236:AAH38mn6yoddV89F9KhzCZZPBUesfjfrYNw")

@bot.message_handler(commands = ["start"])
def start(message):
    bot.reply_to(message,f"Привет! Я экобот {bot.get_me().first_name}! Я помогу тебе разобратся сколько разлогаются те или иные отходы, по команде /afval ты сможешь увидить какие отходы сколько разлогаются" )

@bot.message_handler(commands = ["afval"])
def afval(message):
    bot.reply_to(message,"""
Отходы можно разделить на эти категории:
                Органические отходы - /organika
                Пластиковые отходы - /plastik
                Бумага и картон - /drev
                Стекло - /stekl
                Металл - /metal
                Текстиль - /texti
                Электронные отходы - /elektr
                Опасные бытовые отходы - /opas
                Строительные и крупногабаритные отходы - /stroit """)
    
@bot.message_handler(commands = ["organika"])
def afval(message):
    bot.reply_to(message,"Пищевые отходы (огрызки, кожура) от 2 – 24 недель, Например апельсиновая кожура разлогается до 6 месяцев.")

@bot.message_handler(commands = ["plastik"])
def afval(message):
    bot.reply_to(message,"Пластиковые отходы (пластиковые бутылки, окурки) от 1 – 500+ лет.")

@bot.message_handler(commands = ["drev"])
def afval(message):
    bot.reply_to(message,"Бумажные и картонные отходы (бумага, картон) от 2 недель – 2 лет.")
    
@bot.message_handler(commands = ["stekl"])
def afval(message):
    bot.reply_to(message,"Стекляные отходы (стеклянные бутылки, стекло) от 1 000 – 1 000 000 лет.")

@bot.message_handler(commands = ["metal"])
def afval(message):
    bot.reply_to(message,"Металические отходы (металлические банки, металлические трубки) от 10 – 500 лет.")

@bot.message_handler(commands = ["texti"])
def afval(message):
    bot.reply_to(message,"Текстильные отходы (текстиль) от 2 – 5 лет.")

@bot.message_handler(commands = ["elektr"])
def afval(message):
    bot.reply_to(message,"Электронные отходы (батарейки, электронные платы) от 100 – 500+ лет.")

@bot.message_handler(commands = ["opas"])
def afval(message):
    bot.reply_to(message,"Опасные бытовые отходы (автомобильные покрышки, акумуляторы) от 100 – 500 лет.")

@bot.message_handler(commands = ["stroit"])
def afval(message):
    bot.reply_to(message,"Строительные отходы (Пенопласт, керпечи) от 100 – 500 лет.")
    




bot.polling()
