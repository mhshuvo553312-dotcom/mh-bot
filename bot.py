import logging
import time
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TOKEN")
YOUTUBE = "https://youtube.com/@cybercarebd24"
CHANNEL = "https://t.me/mhall4321"
ADMINS = "1. @Hridoy_420x\n2. @hdshuvo1209"

logging.basicConfig(level=logging.INFO)
last_reply = {}

# Render কে জাগায় রাখার জন্য ছোট ওয়েবসাইট
def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"MH BOT is alive!")
        def log_message(self, *a): pass
    HTTPServer(("0.0.0.0", port), H).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("আসসালামু আলাইকুম! ❤️\nMH AUTO REPLY BOT-এ আপনাকে স্বাগতম।\n\nআমাদের সঙ্গে থাকার জন্য ধন্যবাদ।\nসব কমান্ড জানতে /help লিখুন।")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 MH AUTO REPLY BOT\n\n/start - Start Bot\n/help - Help\n/links - Official Links\n/youtube - YouTube Channel\n/channel - Telegram Channel\n/admin - Admin Contact\n/about - About Bot")

async def links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🔗 MH OFFICIAL LINKS\n\n📢 আমাদের টেলিগ্রাম অফিসিয়াল চ্যানেল\n👉 {CHANNEL}\n\n▶️ আমাদের YouTube চ্যানেলটি সাবস্ক্রাইব নাও\n👉 {YOUTUBE}\n\n👨‍💻 Admin Contact:\n{ADMINS}\n\n❤️ আমাদের সঙ্গে থাকার জন্য ধন্যবাদ!")

async def youtube(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"▶️ আমাদের YouTube চ্যানেলটি সাবস্ক্রাইব নাও!\n{YOUTUBE}")

async def channel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"📢 আমাদের টেলিগ্রাম অফিসিয়াল চ্যানেল:\n{CHANNEL}")

async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"👨‍💻 Admin Contact:\n{ADMINS}")

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 MH AUTO REPLY BOT\nSmart Group & Personal Auto Reply Assistant. ❤️")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.id != context.bot.id:
            await update.message.reply_text(f"স্বাগতম {member.full_name}! ❤️\nআমাদের গ্রুপে আপনাকে স্বাগতম।\nলিংক দেখতে /links লিখুন।")

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    msg = update.message.text.lower().strip()
    replies = {
        "hi": "Hello! ❤️ MH AUTO REPLY BOT-এ স্বাগতম।",
        "hello": "Hello! কেমন আছেন? 😊",
        "হাই": "হ্যালো! ❤️ স্বাগতম।",
        "হ্যালো": "আসসালামু আলাইকুম! কেমন আছেন?",
        "assalamu alaikum": "ওয়ালাইকুমুস সালাম। ❤️",
        "আসসালামু আলাইকুম": "ওয়ালাইকুমুস সালাম। ❤️",
        "কেমন আছেন": "আলহামদুলিল্লাহ! ভালো আছি। আপনি কেমন আছেন?",
        "how are you": "I'm fine, thank you! 😊",
        "thanks": "আপনাকেও ধন্যবাদ! ❤️",
        "ধন্যবাদ": "আপনাকে স্বাগতম! ❤️",
        "youtube": f"আমাদের YouTube চ্যানেল:\n{YOUTUBE}",
        "channel": f"আমাদের Telegram Channel:\n{CHANNEL}",
        "admin": f"Admin Contact:\n{ADMINS}",
        "links": f"Telegram Official Channel:\n{CHANNEL}\n\nYouTube Subscribe:\n{YOUTUBE}\n\nAdmin:\n{ADMINS}"
    }
    key = (update.effective_chat.id, update.effective_user.id)
    now = time.time()
    if now - last_reply.get(key, 0) < 30:
        return
    answer = replies.get(msg, "আপনার মেসেজটি পেয়েছি। ❤️\nMH AUTO REPLY BOT-এর সঙ্গে থাকার জন্য ধন্যবাদ।\nপ্রয়োজনীয় লিংক দেখতে /links লিখুন।")
    await update.message.reply_text(answer)
    last_reply[key] = now

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("links", links))
    app.add_handler(CommandHandler("youtube", youtube))
    app.add_handler(CommandHandler("channel", channel))
    app.add_handler(CommandHandler("admin", admin))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
    print("MH AUTO REPLY BOT is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
