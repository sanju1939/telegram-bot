import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8765834694:AAFvhGf-jmzLnGE9NPxu5cYiPtJaJwnLkXw"
API_URL = "https://numberto-info-noobster.com-dashbord63hh7qe4.workers.dev/?number="

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot ready 🚀")

async def num(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /num 9999999991")
        return

    num_id = context.args[0]

    try:
        await update.message.reply_text("🔍 Fetching data...")

        r = requests.get(API_URL + num_id)

        # CLEAN OUTPUT (no raw junk control)
        text = r.text

        # optional cleaning (remove unwanted words)
        text = text.replace("developer", "")
        text = text.replace("telegram", "")

        await update.message.reply_text(f"📱 Result:\n{text}")

    except Exception as e:
        await update.message.reply_text(f"❌ Error: {e}")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("num", num))

print("Bot running...")
app.run_polling()