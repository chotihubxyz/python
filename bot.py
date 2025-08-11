from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8332128789:AAHSJu9wEKfF2Wvgx3YZqR3qiUxEq-taM2U"  # BotFather token

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [
        [InlineKeyboardButton("Open Earn By Ads", web_app=WebAppInfo(url="https://earnbyads.vercel.app/"))]  # আপনার Vercel url
    ]
    reply_markup = InlineKeyboardMarkup(kb)
    await update.message.reply_text("Click below to open Earn By Ads:", reply_markup=reply_markup)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

if __name__ == "__main__":
    app.run_polling()
