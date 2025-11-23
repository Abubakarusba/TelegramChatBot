import os
import time
import pytz
import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

# --------------------------------------
# ENV VARIABLES (Render will set these)
# --------------------------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")  # Example: "-1001234567890"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# --------------------------------------
# FIXED PYTHON LISTS (EDIT THESE)
# --------------------------------------

NIGERIAN_SCHOLARSHIPS = [
    "🎓 *Nigerian Scholarship Update 1*\nDeadline: Nov 30\nApply: https://example.com",
    "🎓 *Nigerian Scholarship Update 2*\nFor Undergraduates\nApply: https://example.com/2",
]

FREE_TECH_OPPORTUNITIES = [
    "💻 Free Tech Opportunity 1\nOpen to youth 18–35\nLink: https://example.com/tech1",
    "💻 Free Tech Opportunity 2\nWeb dev + cloud\nLink: https://example.com/tech2",
]

INTERNATIONAL_SCHOLARSHIPS = [
    "🌍 International Scholarship 1\nFully funded\nApply: https://example.com/int1",
    "🌍 International Scholarship 2\nOpen to Africans\nApply: https://example.com/int2",
]

# --------------------------------------
# FUNCTION TO SEND MESSAGES
# --------------------------------------
def send_message_to_group(text):
    try:
        bot.send_message(GROUP_CHAT_ID, text)
        print("Message sent:", text)
    except Exception as e:
        print("Error sending message:", e)

# --------------------------------------
# JOBS
# --------------------------------------
def morning_nigeria():
    send_message_to_group("📢 *Nigerian Undergraduate Scholarships*\n\n" + NIGERIAN_SCHOLARSHIPS[0])

def afternoon_tech():
    send_message_to_group("💻 *Free Tech Opportunities (Youth)*\n\n" + FREE_TECH_OPPORTUNITIES[0])

def night_international():
    send_message_to_group("🌍 *International Scholarships*\n\n" + INTERNATIONAL_SCHOLARSHIPS[0])

# --------------------------------------
# SCHEDULER (Africa/Lagos Time)
# --------------------------------------
def start_scheduler():
    tz = pytz.timezone("Africa/Lagos")
    scheduler = BackgroundScheduler(timezone=tz)

    scheduler.add_job(morning_nigeria, CronTrigger(hour=8, minute=30))
    scheduler.add_job(afternoon_tech, CronTrigger(hour=13, minute=30))
    scheduler.add_job(night_international, CronTrigger(hour=20, minute=30))

    scheduler.start()
    print("Scheduler started for Africa/Lagos timezone")

# --------------------------------------
# BOT LOOP
# --------------------------------------
if __name__ == "__main__":
    if not BOT_TOKEN or not GROUP_CHAT_ID:
        print("ERROR: BOT_TOKEN or GROUP_CHAT_ID missing from environment!")
        exit()

    start_scheduler()

    print("Bot running...")
    while True:
        time.sleep(60)
