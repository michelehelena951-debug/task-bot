import re
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters,
)

# ================= CONFIG =================

TOKEN = "8689452945:AAHEcRxqPIRen-L2IVqhKDsq8adCaWSCpkw"

# ================= ACTIVITY MATCH =================

ACTIVITY_PATTERN = re.compile(
    r"(atividade)[\s\-]*([1-9]|1[0-6])",
    re.IGNORECASE
)

# ================= AUTO PIN =================

async def auto_pin(update: Update, context: ContextTypes.DEFAULT_TYPE):

    msg = update.message

    if not msg or not msg.text:
        return

    # check activity text
    if not ACTIVITY_PATTERN.search(msg.text):
        return

    try:

        # pin message
        await context.bot.pin_chat_message(
            chat_id=msg.chat_id,
            message_id=msg.message_id,
            disable_notification=True
        )

        print("📌 Activity pinned")

    except Exception as e:

        print("❌ Pin failed:", e)

# ================= DELETE PIN NOTICE =================

async def delete_pin_notice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    if not msg or not msg.pinned_message:
        return

    try:
        await msg.delete()
        print("🧹 Pin notice deleted")

    except Exception as e:
        # ignore if already deleted
        if "Message to delete not found" in str(e):
            return

        print("❌ Delete failed:", e)

# ================= MAIN =================

def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # auto pin
    app.add_handler(
        MessageHandler(
            filters.TEXT & filters.ChatType.GROUPS,
            auto_pin
        )
    )

    # delete "pinned a message"
    app.add_handler(
        MessageHandler(
            filters.StatusUpdate.PINNED_MESSAGE,
            delete_pin_notice
        )
    )

    print("🤖 Activity Auto Pin Bot Running...")

    app.run_polling()

# ================= START =================

if __name__ == "__main__":
    main()