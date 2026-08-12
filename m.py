from telegram import Update
from telegram.ext import Application ,CommandHandler , ContextTypes
TOKEN="8915297716:AAErqjOfAv1BK-q6-pXzlOY49IMDK3dkcpE"
async def  start(update:Update,context:ContextTypes.DEFAULT_TYPE):
     await update.message.reply_text("درود از مهسا به شما")
app=Application.builder().token(TOKEN).build() 
app.add_handler(CommandHandler("start",start))
print("اجرا")
app.run_polling()

    
            
    