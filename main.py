import os
import time
import pytz
import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

# --------------------------------------
# ENV VARIABLES
# --------------------------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")  # e.g., "-1001234567890"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# --------------------------------------
# SCORELASHIP HUB INFO (PRIVATE CHAT)
# --------------------------------------
COMMUNITY_LINK = "https://chat.whatsapp.com/LwPfFoi2T2O6oXuRXpoZfd?mode=wwt"

WELCOME_TEXT = f"""👋 <b>Welcome to ScoreLaship Hub!</b>

I help students discover:
• Scholarships & fellowships
• Free tech & online courses
• International opportunities

You can ask me:
• What is ScoreLaship Hub?
• How do I join?
• What opportunities do you share?
• Who can benefit?

🔗 Community link:
{COMMUNITY_LINK}
"""

ABOUT_TEXT = """📘 <b>What is ScoreLaship Hub?</b>

ScoreLaship Hub is a student-focused platform that shares verified:
• Nigerian & international scholarships
• Fellowships & leadership programs
• Free tech & online learning opportunities
• Volunteering & career-building programs
"""

JOIN_TEXT = f"""🤝 <b>How do I join?</b>

Join our active learning community here:
👉 {COMMUNITY_LINK}

Stay informed. Stay prepared. Stay ahead.
"""

OPPORTUNITIES_TEXT = """🎯 <b>What opportunities do we share?</b>

• Nigerian scholarships & fellowships
• Fully funded international programs
• Free online courses (MIT, Harvard, Stanford, etc.)
• Leadership & volunteering opportunities
"""

BENEFIT_TEXT = """👥 <b>Who can benefit?</b>

• Secondary school leavers
• Undergraduate & postgraduate students
• Fresh graduates
• Young professionals
"""

# --------------------------------------
# OPPORTUNITY LISTS (GROUP POSTS)
# --------------------------------------
NIGERIAN_SCHOLARSHIPS = [
    """🎓 <b>MRS Oil Nigeria Plc Scholarship 2025/2026</b>

<b>Who Can Apply:</b>
Undergraduate students

<b>Benefits:</b>
• Full scholarship till graduation
• Mentorship & stipends

<b>Deadline:</b>
31st January 2026

<b>Apply👇</b>
https://www.mrsoilnigplc.net/scholarship/index.html
""",

    """🇳🇬 <b>Dr. Fola Aina Fellowship Programme</b>

Leadership & mentorship programme for young Nigerians (21–35)

<b>Apply👇</b>
https://www.triolafoundation.com/fellowship
"""
]

FREE_TECH_OPPORTUNITIES = [
    """💻 <b>Free Online Courses from Top Universities</b>

• Harvard University  
https://online-learning.harvard.edu

• MIT OpenCourseWare  
https://ocw.mit.edu

• Stanford University  
https://online.stanford.edu  
https://www.coursera.org/stanford

• Yale University  
https://oyc.yale.edu

• Open University (UK)  
https://www.open.edu/openlearn
""",

    """🎓 <b>MIT Free Online Courses</b>

100% free learning from MIT.

👉 https://ocw.mit.edu/pages/get-started/
"""
]

INTERNATIONAL_SCHOLARSHIPS = [
    """🌍 <b>KFUPM Graduate Programs & Scholarship 2026</b>

Masters & PhD programs
Open to all nationalities

👉 https://cgis.kfupm.edu.sa/
""",

    """🇶🇦 <b>Hamad Bin Khalifa University Scholarship 2026</b>

Fully funded (Undergraduate, Masters & PhD)

👉 https://www.hbku.edu.qa/en/admissions
""",

    """🌐 <b>United Nations Volunteer Program 2026</b>

Allowance, accommodation, travel & health insurance

👉 https://app.unv.org/?language=LAN_ENG&type=online
"""
]

# --------------------------------------
# SEND MESSAGE TO GROUP
# --------------------------------------
def send_message_to_group(text):
    try:
        bot.send_message(GROUP_CHAT_ID, text)
        print("Message sent to group")
    except Exception as e:
        print("Error sending message:", e)

# --------------------------------------
# SCHEDULED JOBS
# --------------------------------------
def morning_nigeria():
    send_message_to_group(
        "📢 <b>Nigerian Scholarships & Fellowships</b>\n\n"
        + NIGERIAN_SCHOLARSHIPS[0]
    )

def afternoon_tech():
    send_message_to_group(
        "💻 <b>Free Tech & Online Learning Opportunities</b>\n\n"
        + FREE_TECH_OPPORTUNITIES[0]
    )

def night_international():
    send_message_to_group(
        "🌍 <b>International Scholarships & Programs</b>\n\n"
        + INTERNATIONAL_SCHOLARSHIPS[0]
    )

# --------------------------------------
# SCHEDULER (AFRICA/LAGOS)
# --------------------------------------
def start_scheduler():
    tz = pytz.timezone("Africa/Lagos")
    scheduler = BackgroundScheduler(timezone=tz)

    scheduler.add_job(morning_nigeria, CronTrigger(hour=8, minute=30))
    scheduler.add_job(afternoon_tech, CronTrigger(hour=13, minute=30))
    scheduler.add_job(night_international, CronTrigger(hour=20, minute=30))

    scheduler.start()
    print("Scheduler started (Africa/Lagos)")

# --------------------------------------
# PRIVATE CHAT HANDLER
# --------------------------------------
@bot.message_handler(func=lambda m: m.chat.type == "private")
def handle_private_chat(message):
    text = message.text.lower()

    if text in ["/start", "help"]:
        bot.send_message(message.chat.id, WELCOME_TEXT)

    elif "what is scorelaship" in text:
        bot.send_message(message.chat.id, ABOUT_TEXT)

    elif "join" in text:
        bot.send_message(message.chat.id, JOIN_TEXT)

    elif "opportunit" in text:
        bot.send_message(message.chat.id, OPPORTUNITIES_TEXT)

    elif "benefit" in text or "who can" in text:
        bot.send_message(message.chat.id, BENEFIT_TEXT)

    else:
        bot.send_message(
            message.chat.id,
            "❓ I didn’t understand that.\n\nType <b>help</b> to see what I can assist you with."
        )

# --------------------------------------
# MAIN BOT LOOP WITH RETRY
# --------------------------------------
if __name__ == "__main__":
    if not BOT_TOKEN or not GROUP_CHAT_ID:
        print("ERROR: BOT_TOKEN or GROUP_CHAT_ID missing!")
        exit()

    start_scheduler()
    print("Bot running...")

    while True:
        try:
            bot.infinity_polling(timeout=10, long_polling_timeout=30)
        except Exception as e:
            print(f"Polling error: {e}")
            print("Reconnecting in 5 seconds...")
            time.sleep(5)
