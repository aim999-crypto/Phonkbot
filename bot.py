import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from pydub import AudioSegment

# কোডে সরাসরি টোকেন না লিখে সার্ভারের Environment Variable থেকে নিচ্ছে
TOKEN = os.environ.get("9223887964:AAEa_7miShpdwxQ-7_yj-nbFV5dSRZ5AgUQ")
