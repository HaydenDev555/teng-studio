"""
Telegram Bot Starter - Teng Studio
Production-ready template for quick deployment
"""
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters
)
from dotenv import load_dotenv

load_dotenv()

# Configuration
TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")
PORT = int(os.getenv("PORT", 8080))

# Logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Main menu keyboard
def main_menu():
    keyboard = [
        [InlineKeyboardButton("📊 状态", callback_data="status")],
        [InlineKeyboardButton("❓ 帮助", callback_data="help")],
        [InlineKeyboardButton("🚀 开始", callback_data="start_action")]
    ]
    return InlineKeyboardMarkup(keyboard)

# Command Handlers
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send welcome message with main menu"""
    welcome_text = """
🦞 <b>Welcome to Your Bot</b>

I'm your automated assistant powered by Teng Studio.

Choose an option below:
    """
    await update.message.reply_text(
        welcome_text,
        reply_markup=main_menu(),
        parse_mode='HTML'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show help information"""
    help_text = """
<b>Available Commands:</b>
/start - Show main menu
/help - Show this help message
/status - Check bot status

<b>Features:</b>
✅ Inline keyboards
✅ Command handling
✅ Customizable responses
    """
    await update.message.reply_text(help_text, parse_mode='HTML')

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show bot status"""
    import datetime
    uptime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_text = f"""
<b>🤖 Bot Status</b>

Status: <code>Online</code>
Time: <code>{uptime}</code>
Version: <code>1.0.0</code>
    """
    await update.message.reply_text(status_text, parse_mode='HTML')

# Callback Handler
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle inline keyboard button presses"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "status":
        await status(update, context)
    elif query.data == "help":
        await help_command(update, context)
    elif query.data == "start_action":
        await query.edit_message_text(
            "🚀 Action started! Processing...",
            reply_markup=main_menu()
        )

# Error Handler
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors"""
    logger.error(f"Update {update} caused error {context.error}")

# Main
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Add handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CallbackQueryHandler(button_callback))
    app.add_error_handler(error_handler)
    
    # Start bot
    if WEBHOOK_URL:
        app.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            webhook_url=WEBHOOK_URL
        )
    else:
        app.run_polling()
