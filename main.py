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

CONTACT_TEXT = """📞 <b>Contact Support</b>
• 08050962045
• 08143048068
"""

# --------------------------------------
# BOT CORE TEXTS
# --------------------------------------
WELCOME_TEXT = f"""👋 <b>Welcome to ScoreLaship Hub!</b>

I help students access:
• Verified scholarships  
• Free tech & online courses  
• Nigerian & international opportunities  
• Application guidance  

🔗 Join our community:
{COMMUNITY_LINK}

How can I assist you today?
"""

GREETING_TEXT = """👋 Hello! Welcome to <b>ScoreLaship Hub</b>.

I’m here to guide you toward verified opportunities and clear guidance.
Ask me about scholarships, tech programs, or how to get started.
"""

ABOUT_TEXT = """📘 <b>About ScoreLaship Hub</b>

Founded on <b>21st October, 2025</b>, ScoreLaship Hub was created to solve:
• Scattered scholarship information  
• False beliefs that scholarships are only for top students  
• Doubts about opportunity authenticity  
• Lack of application guidance  
• Discouragement due to CGPA or background (as low as <b>3.0</b> qualifies)

Our goal is to make opportunities accessible to every student.
"""

MISSION_VISION_TEXT = """🌍 <b>Vision</b>
To ensure Nigerian students have easy access to verified local and international educational opportunities.

🎯 <b>Mission</b>
To provide Nigerians with accurate scholarship updates and a supportive community for academic and personal growth.
"""

FOUNDER_TEXT = """👤 <b>Founder</b>

ScoreLaship Hub was founded by <b>Ābubakar</b>, a Biomedical Engineering student passionate about helping Nigerian students access real educational opportunities.
"""

FOUNDING_DATE_TEXT = """📅 <b>When We Started</b>

ScoreLaship Hub was officially founded on <b>21st October, 2025</b>.
"""

BENEFITS_TEXT = """🎓 <b>How You Benefit</b>

By joining ScoreLaship Hub, you get:
• Verified scholarship alerts  
• Free tech & online courses  
• Step-by-step application guidance  
• A supportive student community  

Many members have already secured opportunities.
"""

IMPACT_TEXT = """📊 <b>Our Impact So Far</b>

• 10 students secured real scholarships  
• Enrolled into free courses from <b>Google</b> and <b>Harvard</b>  
• Active students from <b>8 federal & state universities</b>  
• Expanding nationwide across Nigeria
"""

AVAILABLE_OPPORTUNITIES_TEXT = """📌 <b>Available Opportunities</b>

• Nigerian scholarships & fellowships  
• Fully funded international programs  
• Free tech & online courses  
• Leadership & volunteering opportunities  

Which are you interested in?
<b>Nigerian</b>, <b>International</b>, or <b>Tech</b>
"""

SECONDARY_TEXT = """🏫 <b>For Secondary School Students</b>

You can benefit from:
• Early scholarship awareness  
• Leadership & volunteering programs  
• Free learning resources  
• Preparation for future international opportunities  

Starting early gives you a strong advantage.
"""

CATEGORY_TECH_TEXT = """💻 <b>Tech Opportunities</b>

• Free courses from Google, Harvard & MIT  
• Beginner-friendly programs  
• Skill development opportunities  

Would you like current tech program links?
"""

CATEGORY_NIGERIAN_TEXT = """🇳🇬 <b>Nigerian Opportunities</b>

• Undergraduate scholarships  
• Fellowships & leadership programs  

Tell me your level so I can guide you better.
"""

CATEGORY_INTERNATIONAL_TEXT = """🌍 <b>International Opportunities</b>

• Fully funded scholarships  
• Exchange & leadership programs  
• Global fellowships  

Let me know your level (secondary / undergraduate / graduate).
"""

APPLICATION_GUIDE_TEXT = """📝 <b>How to Apply Successfully</b>

• Read eligibility carefully  
• Don’t disqualify yourself early  
• Prepare documents ahead  
• Follow instructions strictly  
• Apply early  

If you want, tell me your level and CGPA.
"""

AMBASSADOR_TEXT = """🌟 <b>Become a ScoreLaship Hub Ambassador</b>

Ambassadors help:
• Share verified opportunities  
• Encourage participation  
• Expand awareness on campus  

📞 For onboarding, contact:
• 08050962045  
• 08143048068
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

# --------------------------------------
# NLP INTENTS
# --------------------------------------
INTENTS = {
    "GREETING": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
    "ABOUT": ["about", "tell me more", "what is scorelaship"],
    "FOUNDER": ["founder", "who started", "who founded"],
    "FOUNDING_DATE": ["when founded", "when did you start", "what year"],
    "BENEFITS": ["how do i benefit", "what do i gain", "benefit"],
    "MISSION": ["mission", "vision"],
    "IMPACT": ["impact", "success", "helped"],
    "OPPORTUNITIES": ["what opportunities", "available opportunities"],
    "CATEGORY": ["tech", "nigerian", "international"],
    "SECONDARY": ["secondary school", "ssce"],
    "APPLY": ["apply", "application", "how do i apply"],
    "AMBASSADOR": ["ambassador", "represent"],
    "JOIN": ["join", "groups", "whatsapp", "telegram"],
    "CONTACT": ["contact", "call", "phone"]
}

INTENT_RESPONSE_MAP = {
    "GREETING": GREETING_TEXT,
    "ABOUT": ABOUT_TEXT,
    "FOUNDER": FOUNDER_TEXT,
    "FOUNDING_DATE": FOUNDING_DATE_TEXT,
    "BENEFITS": BENEFITS_TEXT,
    "MISSION": MISSION_VISION_TEXT,
    "IMPACT": IMPACT_TEXT,
    "OPPORTUNITIES": AVAILABLE_OPPORTUNITIES_TEXT,
    "SECONDARY": SECONDARY_TEXT,
    "APPLY": APPLICATION_GUIDE_TEXT,
    "AMBASSADOR": AMBASSADOR_TEXT,
    "JOIN": JOIN_TEXT,
    "CONTACT": CONTACT_TEXT
}

CONFIDENCE_THRESHOLD = 65

# --------------------------------------
# NLP ENGINE
# --------------------------------------
def detect_intent(text):
    best_intent = None
    best_score = 0
    for intent, phrases in INTENTS.items():
        match, score, _ = process.extractOne(text, phrases, scorer=fuzz.partial_ratio)
        if score > best_score:
            best_intent = intent
            best_score = score
    return best_intent if best_score >= CONFIDENCE_THRESHOLD else None

# --------------------------------------
# PRIVATE CHAT HANDLER
# --------------------------------------
@bot.message_handler(func=lambda m: m.chat.type == "private")
def handle_private_chat(message):
    chat_id = message.chat.id
    text = message.text.lower()

    if text in ["/start", "help"]:
        bot.send_message(chat_id, WELCOME_TEXT)
        return

    intent = detect_intent(text)

    if intent == "CATEGORY":
        if "tech" in text:
            bot.send_message(chat_id, CATEGORY_TECH_TEXT)
        elif "nigerian" in text:
            bot.send_message(chat_id, CATEGORY_NIGERIAN_TEXT)
        elif "international" in text:
            bot.send_message(chat_id, CATEGORY_INTERNATIONAL_TEXT)
        return

    if intent in INTENT_RESPONSE_MAP:
        bot.send_message(chat_id, INTENT_RESPONSE_MAP[intent])
    else:
        bot.send_message(
            chat_id,
            "🤔 I’m not fully sure I understand.\n\n"
            "You can ask about scholarships, tech opportunities, how to apply, or becoming an ambassador.\n"
            "Type <b>contact</b> for human support."
        )

# --------------------------------------
# GROUP BROADCAST (UNCHANGED)
# --------------------------------------
def send_message_to_group(text):
    try:
        bot.send_message(GROUP_CHAT_ID, text)
    except Exception as e:
        print("Error:", e)

def morning_nigeria():
    send_message_to_group("📢 <b>Nigerian Scholarships</b>\nStay tuned for verified opportunities.")

def afternoon_tech():
    send_message_to_group("💻 <b>Tech Opportunities</b>\nFree learning & career programs.")

def night_international():
    send_message_to_group("🌍 <b>International Programs</b>\nFully funded global opportunities.")

def start_scheduler():
    tz = pytz.timezone("Africa/Lagos")
    scheduler = BackgroundScheduler(timezone=tz)
    scheduler.add_job(morning_nigeria, CronTrigger(hour=8, minute=30))
    scheduler.add_job(afternoon_tech, CronTrigger(hour=13, minute=30))
    scheduler.add_job(night_international, CronTrigger(hour=20, minute=30))
    scheduler.start()

# --------------------------------------
# MAIN
# --------------------------------------
if __name__ == "__main__":
    if not BOT_TOKEN or not GROUP_CHAT_ID:
        print("ERROR: Missing BOT_TOKEN or GROUP_CHAT_ID")
        exit()

    bot.delete_webhook()
    start_scheduler()
    print("ScoreLaship Bot running with improved NLP...")
    bot.infinity_polling()
