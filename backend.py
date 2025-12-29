import os
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
from flask import Flask, request
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# 🔑 Paste your Telegram Bot token here
BOT_TOKEN = "8569182500:AAHmvqKnMHNOo32-8MYEnCXf1v0xyamBTy0"

app = Flask(__name__)

telegram_app = ApplicationBuilder().token(BOT_TOKEN).build()


# /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "👋 Welcome to ABC Coaching!\n\n"
        "How can I help you today?\n\n"
        "1️⃣ Courses Offered\n"
        "2️⃣ Fees & Batches\n"
        "3️⃣ Ask a Question\n"
        "4️⃣ Talk to Counselor"
    )
    await update.message.reply_text(msg)


# Message handler
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "1" or "course" in text:
        reply = (
            "📚 *Courses Offered:*\n"
            "📘 NEET Preparation\n"
            "📗 JEE Preparation\n"
            "📙 Class 9–10 Foundation\n\n"
            "Type a course name to know more."
        )

    elif text == "2" or "fee" in text or "batch" in text:
        reply = (
            "💰 *Fees & Batches:*\n"
            "NEET/JEE: ₹80,000 per year\n"
            "Foundation: ₹40,000 per year\n\n"
            "🗓 Batches start in April & June."
        )

    elif text == "4" or "counselor" in text:
        reply = (
            "📞 Please share your *Name* and *Mobile Number*.\n"
            "Our counselor will contact you shortly."
        )

    else:
        reply = (
            "❓ I didn’t understand that.\n\n"
            "Please choose:\n"
            "1️⃣ Courses\n"
            "2️⃣ Fees & Batches\n"
            "4️⃣ Talk to Counselor"
        )

    await update.message.reply_text(reply, parse_mode="Markdown")


telegram_app.add_handler(CommandHandler("start", start))
telegram_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))


# Webhook endpoint
@app.route("/", methods=["POST"])
async def webhook():
    update = Update.de_json(request.get_json(force=True), telegram_app.bot)
    await telegram_app.process_update(update)
    return "ok"


# Health check
@app.route("/", methods=["GET"])
def home():
    return "✅ ABC Coaching Chatbot backend is running!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
