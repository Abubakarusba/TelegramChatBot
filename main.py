import os
import pytz
import telebot
from rapidfuzz import fuzz, process
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

# --------------------------------------
# ENV VARIABLES
# --------------------------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# --------------------------------------
# LINKS & CONTACTS
# --------------------------------------
COMMUNITY_LINK = "https://chat.whatsapp.com/LwPfFoi2T2O6oXuRXpoZfd?mode=wwt"
WHATSAPP_CHANNEL = "https://whatsapp.com/channel/0029Vb6iGWGGE56rtXCd1C1D"
TELEGRAM_GROUP = "https://t.me/+YuO_tsLPFy1jZTc0"

CONTACTS = """📞 <b>Contact Us</b>
• 08050962045
• 08143048068
"""

# --------------------------------------
# BOT TEXT CONTENT
# --------------------------------------
WELCOME_TEXT = f"""👋 <b>Welcome to ScoreLaship Bot!</b>

I help students access:
• Scholarships & fellowships
• Free tech & online courses
• International opportunities
• Application guidance

🔗 Join our community:
{COMMUNITY_LINK}

How can I help you today?
"""

GREETING_TEXT = """👋 Hello! Welcome to <b>ScoreLaship Hub</b>.

I’m here to help you discover verified opportunities and guide you step by step.

You can ask about scholarships, tech opportunities, how to apply, or becoming an ambassador.
"""

ABOUT_TEXT = """📘 <b>About ScoreLaship Hub</b>

Founded on <b>21st October, 2025</b>, ScoreLaship Hub was created to solve key challenges:
• Scattered scholarship information  
• Myths that scholarships are only for “very brilliant” students  
• Lack of trust in opportunity authenticity  
• Poor application guidance  
• Background or CGPA discouragement (as low as <b>3.0</b> qualifies)

We exist to change this narrative.
"""

MISSION_VISION_TEXT = """🌍 <b>Vision</b>
To ensure Nigerian students have easy access to verified local and international educational opportunities.

🎯 <b>Mission</b>
To provide Nigerians with accurate scholarship updates and a supportive community for academic and personal growth.
"""

IMPACT_TEXT = """📊 <b>Our Impact So Far</b>

• 10 students secured real scholarships  
• Enrollments into free courses from <b>Google</b> and <b>Harvard</b>  
• Students from <b>8 federal & state universities</b>  
• Expanding nationwide across Nigeria

Would you like to see current opportunities?
"""

AVAILABLE_OPPORTUNITIES_TEXT = """📌 <b>Available Opportunities</b>

• Nigerian scholarships & fellowships  
• Fully funded international programs  
• Free tech & online courses  
• Leadership & volunteering opportunities  

Tell me which you’re interested in:
<b>Nigerian</b>, <b>International</b>, or <b>Tech</b>.
"""

APPLICATION_GUIDE_TEXT = """📝 <b>How to Apply Successfully</b>

• Read eligibility carefully  
• Don’t disqualify yourself early  
• Prepare documents ahead  
• Follow instructions strictly  
• Apply early  

For tailored guidance, tell me your level and CGPA (if applicable).
"""

JOIN_TEXT = f"""🤝 <b>Join ScoreLaship Hub</b>

👉 WhatsApp Group:
{COMMUNITY_LINK}

👉 WhatsApp Channel:
{WHATSAPP_CHANNEL}

👉 Telegram Group:
{TELEGRAM_GROUP}

Stay informed. Stay prepared. Stay ahead.
"""

AMBASSADOR_TEXT = """🌟 <b>Become a ScoreLaship Hub Ambassador</b>

Ambassadors help:
• Share verified opportunities  
• Encourage student participation  
• Expand awareness on campus  

📞 For onboarding & next steps, contact:
• 08050962045  
• 08143048068
"""

CONTACT_TEXT = f"""📞 <b>Need human assistance?</b>

Please contact:
{CONTACTS}
"""

# --------------------------------------
# NLP INTENT DEFINITIONS
# --------------------------------------
INTENTS = {
    "GREETING": ["hello", "hi", "hey", "good morning", "good afternoon"],
    "ABOUT": ["what is scorelaship", "about scorelaship", "who are you"],
    "MISSION": ["mission", "vision", "goal", "purpose"],
    "IMPACT": ["impact", "success", "helped", "secured scholarship"],
    "OPPORTUNITIES": ["opportunities", "available scholarships", "what do you share"],
    "APPLY": ["how to apply", "application process", "guide me", "help me apply"],
    "JOIN": ["join", "whatsapp", "telegram", "community"],
    "AMBASSADOR": ["ambassador", "representative", "campus lead"],
    "CONTACT": ["contact", "call", "phone", "support"]
}

INTENT_RESPONSE_MAP = {
    "GREETING": GREETING_TEXT,
    "ABOUT": ABOUT_TEXT,
    "MISSION": MISSION_VISION_TEXT,
    "IMPACT": IMPACT_TEXT,
    "OPPORTUNITIES": AVAILABLE_OPPORTUNITIES_TEXT,
    "APPLY": APPLICATION_GUIDE_TEXT,
    "JOIN": JOIN_TEXT,
    "AMBASSADOR": AMBASSADOR_TEXT,
    "CONTACT": CONTACT_TEXT
}

CONFIDENCE_THRESHOLD = 60

# --------------------------------------
# NLP INTENT MATCHER
# --------------------------------------
def detect_intent(user_text):
    best_intent = None
    best_score = 0

    for intent, phrases in INTENTS.items():
        match, score, _ = process.extractOne(
            user_text, phrases, scorer=fuzz.partial_ratio
        )
        if score > best_score:
            best_intent = intent
            best_score = score

    return best_intent if best_score >= CONFIDENCE_THRESHOLD else None

# --------------------------------------
# GROUP BROADCAST FUNCTIONS
# --------------------------------------
def send_message_to_group(text):
    try:
        bot.send_message(GROUP_CHAT_ID, text)
    except Exception as e:
        print("Error:", e)

def morning_nigeria():
    send_message_to_group("📢 <b>Nigerian Scholarships</b>\n\nStay tuned for verified opportunities.")

def afternoon_tech():
    send_message_to_group("💻 <b>Tech Opportunities</b>\n\nFree learning & career programs.")

def night_international():
    send_message_to_group("🌍 <b>International Programs</b>\n\nFully funded global opportunities.")

# --------------------------------------
# SCHEDULER
# --------------------------------------
def start_scheduler():
    tz = pytz.timezone("Africa/Lagos")
    scheduler = BackgroundScheduler(timezone=tz)
    scheduler.add_job(morning_nigeria, CronTrigger(hour=8, minute=30))
    scheduler.add_job(afternoon_tech, CronTrigger(hour=13, minute=30))
    scheduler.add_job(night_international, CronTrigger(hour=20, minute=30))
    scheduler.start()

# --------------------------------------
# PRIVATE CHAT HANDLER (NLP POWERED)
# --------------------------------------
@bot.message_handler(func=lambda m: m.chat.type == "private")
def handle_private_chat(message):
    user_text = message.text.lower()
    intent = detect_intent(user_text)

    if user_text in ["/start", "help"]:
        bot.send_message(message.chat.id, WELCOME_TEXT)
        return

    if intent and intent in INTENT_RESPONSE_MAP:
        bot.send_message(message.chat.id, INTENT_RESPONSE_MAP[intent])
    else:
        bot.send_message(
            message.chat.id,
            "🤔 I’m not fully sure I understand.\n\n"
            "You can ask about scholarships, applications, tech opportunities, or becoming an ambassador.\n"
            "Type <b>contact</b> for human assistance."
        )

# --------------------------------------
# MAIN
# --------------------------------------
if __name__ == "__main__":
    if not BOT_TOKEN or not GROUP_CHAT_ID:
        print("ERROR: Missing BOT_TOKEN or GROUP_CHAT_ID")
        exit()

    bot.delete_webhook()
    start_scheduler()
    print("Bot running with NLP intent detection...")
    bot.infinity_polling()
