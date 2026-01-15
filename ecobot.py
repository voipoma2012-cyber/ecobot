from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import logging

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Словарь категорий мусора
trash_categories = {
    'бумага': 'Перерабатывается в новые бумажные изделия.',
    'стекло': 'Можно сдать в пункты приема стекла для переработки.',
    'пластик': 'Разделяется на разные виды и перерабатывается в новые пластиковые изделия.',
    'металл': 'Подлежит полной переработке и используется повторно.',
    'органика': 'Компостируется и превращается в удобрения.'
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я твой Эко-Помощник 🌍\n"
                                    "Задавай вопросы о сортировке мусора!")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Что бы ты хотел узнать?\n"
                                    "/paper - Бумага\n"
                                    "/glass - Стекло\n"
                                    "/plastic - Пластик\n"
                                    "/metal - Металлы\n"
                                    "/organic - Органика")

async def paper(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'📚 {trash_categories["бумага"]}')

async def glass(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'🧴 {trash_categories["стекло"]}')

async def plastic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'🪟 {trash_categories["пластик"]}')

async def metal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'⛏️ {trash_categories["металл"]}')

async def organic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'🥗 {trash_categories["органика"]}')

def main():
    # Токен вашего Telegram-бота
    application = ApplicationBuilder().token('8342402065:AAFQM82CVt3rN0mDSTgzIK1SS7rtfFwL36o').build()
    
    # Обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("paper", paper))
    application.add_handler(CommandHandler("glass", glass))
    application.add_handler(CommandHandler("plastic", plastic))
    application.add_handler(CommandHandler("metal", metal))
    application.add_handler(CommandHandler("organic", organic))

    # Запускаем бот
    application.run_polling()

if __name__ == '__main__':
    main()
