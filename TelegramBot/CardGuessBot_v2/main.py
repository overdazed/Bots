import os
import telebot
from random import choice

TOKEN = '6773760982:AAEP1iPVKJBgkTI7N4u_zLH0IFqt_GFpYw4'
#BOT_USERNAME: Final = '@CardGuessBot'

bot = telebot.TeleBot(API_KEY)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Good day stranger!\n What level, 1-easy, 2-normal or 3-hard?\n easy - guess the suit color, normal - guess the suit, hard - guess the number and suit")
    
    bot.reply_to(message, "Okay, you picked", lvl)
    
    bot.polling()
    #
    # add red black squares to Telegram to click
    keyboard = telebot.types.ReplyKeyboardMarkup()
    # add buttons
    red_button = telebot.types.KeyboardButton("🟥")
    black_button = telebot.types.KeyboardButton("⬛")
    # add buttons in telegram
    keyboard.row(red_button)
    keyboard.row(black_button)
    
    # question + add buttons in telegram
    
    bot.register_next_step_handler(message, lvl)
    
    bot.send_message(message.chat.id, "Level: ", lvl)
    
    bot.send_message(message.chat.id, "Guess the color: 🟥 or ⬛?", reply_markup=keyboard)

    
    bot.register_next_step_handler(message, evaluate_answer)
    
def game_lvl(message):
    if lvl == 1:
        new_lvl = 'easy'
    elif lvl == 2:
        new_lvl = 'normal'
    else:
        new_lvl = 'hard'

# compare answers
def evaluate_answer(message):
    # generate random card
    random_card_number, random_card_suit = random_card()
    # compare the answers
    if message.text == "🟥" and random_card_suit in ["H", "D"]:
        # compare result and send message
        bot.send_message(message.chat.id, "Correct! The card was:" + random_card_number + random_card_suit)
    elif message.text == "⬛" and random_card_suit in ["S", "C"]:
        bot.send_message(message.chat.id, "Correct! The card was:" + random_card_number + random_card_suit)
    else:
        bot.send_message(message.chat.id, "Incorrect. The card was:" + random_card_number + random_card_suit)
        
    start(message)
    
def lvl(message):
    while True:
  try:
    lvl = int(input('Please choose 1 for easy, 2 for normal or 3 for hard: '))
  except Exception:
    print("Error: only numbers!!")
    continue
  break
print("Level:", lvl)
    
# generate random card
def random_card():
    random_card_number = choice(["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"])
    random_card_suit = choice(["H", "D", "S", "C"])
    return [random_card_number, random_card_suit]

bot.infinity_polling()