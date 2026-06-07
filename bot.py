import requests
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()
TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Olá! Sou o bot de cotações.\n\n"
        "/dolar - Cotação do dólar\n"
        "/cripto BTC - Preço de uma cripto"
)

async def dolar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    response = requests.get("https://economia.awesomeapi.com.br/json/last/USD-BRL")
    data = response.json()
    valor = float(data['USDBRL']['bid'])
    await update.message.reply_text(f"💵 Dólar agora: R$ {valor:.2f}")

async def cripto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    moeda = context.args[0].lower() if context.args else "bitcoin"
    response = requests.get(
        f"https://api.coingecko.com/api/v3/simple/price?ids={moeda}&vs_currencies=brl"
    )
    data = response.json()
    if moeda in data:
        valor = data[moeda]['brl']
        await update.message.reply_text(f"🪙 {moeda.upper()}: R$ {valor:,.2f}")
    else:
        await update.message.reply_text("Cripto não encontrada. Tente ex: /cripto bitcoin")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("dolar", dolar))
app.add_handler(CommandHandler("cripto", cripto))

print("Bot rodando...")
app.run_polling()