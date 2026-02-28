import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from banco import buscar_por_cpf

TOKEN = "COLE_SEU_TOKEN_AQUI"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot Puxador de Dados (Simulação Controlada)\n"
        "Use: /consultar 12345678900"
    )

async def consultar(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text("Informe um CPF.")
        return

    cpf = ''.join(filter(str.isdigit, context.args[0]))

    if len(cpf) != 11:
        await update.message.reply_text("CPF inválido.")
        return

    resultado = buscar_por_cpf(cpf)

    if resultado:
        nome, rg, endereco, telefone = resultado
        resposta = (
            f"Resultado:\n\n"
            f"Nome: {nome}\n"
            f"RG: {rg}\n"
            f"Endereço: {endereco}\n"
            f"Telefone: {telefone}"
        )
    else:
        resposta = "CPF não encontrado."

    await update.message.reply_text(resposta)

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("consultar", consultar))

    print("Bot rodando...")
    app.run_polling()

if __name__ == "__main__":
    main()