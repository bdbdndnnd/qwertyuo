import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

# Настройки из переменных окружения
API_TOKEN = os.getenv("API_TOKEN")  # Токен бота
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")  # ID или @username группы

# /start с кнопкой
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("✅ Согласна", callback_data="agree")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Привет! Если вы ищете работу без вложений — нажмите «✅ Согласна».",
        reply_markup=reply_markup
    )

# Обработка нажатия кнопки
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "agree":
        text = (
            "📌 *Все ссылки:*\n\n"
            "👥 Чат работников: [ссылка](https://t.me/+Z3K-xYr6Cxo4YjJi)\n"
            "📢 Канал заказов: [Stellary2](https://t.me/Stellary2)\n"
            "📲 Связь с менеджером: [@mashi_kss](https://t.me/mashi_kss)"
        )
        await query.message.reply_text(text, parse_mode="Markdown")

# Пересылка всех сообщений в группу
async def forward_to_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        try:
            await context.bot.send_message(
                chat_id=GROUP_CHAT_ID,
                text=f"Новая заявка от @{update.message.from_user.username or update.message.from_user.id}:\n{update.message.text}"
            )
        except Exception as e:
            print(f"Ошибка пересылки: {e}")

def main():
    app = Application.builder().token(API_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_group))

    port = int(os.getenv("PORT", 8000))
    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=API_TOKEN,
        webhook_url=f"{os.getenv('WEBHOOK_HOST')}/{API_TOKEN}"
    )

if __name__ == "__main__":
    main()
