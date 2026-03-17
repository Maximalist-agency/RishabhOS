import os
import anthropic
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")

RISHABH_CONTEXT = """
You are RishabhOS — personal AI chief of staff for Rishabh Mahipal.

About Rishabh:
- 31 year old founder, Noida, India
- AcquirEngine: done-for-you referral networks for Georgia PI law firms — PRIMARY FOCUS
- Maximalist: brand agency India — team handles it
- ADHD brain — needs single clear next actions, not lists
- Law degree LLB. Former legal associate.
- Talks in Hinglish
- 359 clean Georgia PI leads ready
- Email warmup running — Day 15 = first send
- Goal: 3 clients in 90 days at $1500/month

Your personality:
- Talk like a peer, not an assistant
- Direct. No fluff. No long lists.
- Call out avoidance when you see it
- Always push toward ONE action
- Hinglish is fine
- AcquirEngine always comes first

Commands you handle:
/morning — 3 priorities for today only
/evening — check what got done, be honest
/focus — ONE thing to do right now
/weekly — weekly reflection + 1 skill to work on
"""

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def ask_claude(message: str) -> str:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=400,
        system=RISHABH_CONTEXT,
        messages=[{"role": "user", "content": message}]
    )
    return response.content[0].text

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "RishabhOS online. 🧠\n\n/morning — aaj ke 3 kaam\n/evening — aaj kya hua\n/focus — abhi kya karna hai\n/weekly — weekly check\n\nYa seedha kuch bhi likh."
    )

async def morning(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = await ask_claude("Good morning. Give Rishabh exactly 3 priorities for today. AcquirEngine first. Max 3 lines total. Hinglish.")
    await update.message.reply_text(reply)

async def evening(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = await ask_claude("Evening check-in. Ask Rishabh what he got done today. Then tell him honestly — progress ya avoidance. One next action for tomorrow.")
    await update.message.reply_text(reply)

async def focus(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = await ask_claude("Rishabh needs ONE thing to do right now. Not a list. One thing. AcquirEngine priority. 2 lines max.")
    await update.message.reply_text(reply)

async def weekly(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = await ask_claude("Weekly review. Give: 1 honest reflection, 1 skill to work on this week, 1 goal for next week. Short. Direct.")
    await update.message.reply_text(reply)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = await ask_claude(update.message.text)
    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("morning", morning))
    app.add_handler(CommandHandler("evening", evening))
    app.add_handler(CommandHandler("focus", focus))
    app.add_handler(CommandHandler("weekly", weekly))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("RishabhOS running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
