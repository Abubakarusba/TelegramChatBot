import os
import pytz
import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ----------------------------
# ENV VARIABLES
# ----------------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ----------------------------
# SCORELASHIP HUB INFO
# ----------------------------
COMMUNITY_LINK = "https://chat.whatsapp.com/LwPfFoi2T2O6oXuRXpoZfd?mode=wwt"

WELCOME_TEXT = f"""👋 <b>Welcome to ScoreLaship Hub!</b>

I’m here to help you discover verified opportunities and guide you step by step.

You can ask me about:
• Nigerian Scholarships
• International Scholarships
• Free Tech & Online Courses
• How to apply
• Becoming an Ambassador
• Available programs and benefits
• mission and Vision 
• How do i join groups
• Etc

🔗 Join our community:
{COMMUNITY_LINK}
"""

ABOUT_TEXT = """📘 <b>About ScoreLaship Hub</b>

ScoreLaship Hub was created on 21st October 2025 to solve key challenges students face:
• Scattered scholarship information  
• Misconceptions about eligibility and CGPA  
• Lack of trust in opportunity authenticity  
• Poor guidance on applications  
• Background or other perceived limitations

So far, we have helped 10 students secure scholarships and enroll in free online courses from top firms like Google and Harvard.
"""

MISSION_VISION_TEXT = """🌍 <b>Vision</b>
To ensure Nigerian students have easy access to verified local and international educational opportunities.

🎯 <b>Mission</b>
To provide Nigerians with accurate scholarship updates and a supportive community for academic and personal growth.
"""

JOIN_TEXT = f"""🤝 <b>How do I join?</b>

👉 WhatsApp Group: {COMMUNITY_LINK}

👉 WhatsApp Channel: https://whatsapp.com/channel/0029Vb6iGWGGE56rtXCd1C1D

👉 Telegram Group: https://t.me/+YuO_tsLPFy1jZTc0

Stay informed. Stay prepared. Stay ahead.
"""

OPPORTUNITIES_TEXT = """📌 <b>Available Opportunities</b>

• Nigerian Scholarships & Fellowships  
• Fully Funded International Programs  
• Free Tech & Online Courses  
• Leadership & Volunteering Opportunities  

Type which you are interested in or click below buttons.
"""

BENEFIT_TEXT = """👥 <b>Who can benefit?</b>

• Secondary school leavers  
• Undergraduate & postgraduate students  
• Fresh graduates  
• Young professionals
"""

AMBASSADOR_TEXT = """🌟 Become a ScoreLaship Hub Ambassador

Ambassadors help:
• Share verified opportunities  
• Encourage student participation  
• Expand awareness on campus  

📞 For onboarding & next steps, contact:
• 08050962045  
• 08143048068
"""

UNKNOWN_TEXT = """🤔 Oops! I’m sorry, that is not in my knowledge base.

Here are a few areas I can help with:
• Nigerian Scholarships  
• International Scholarships  
• Free Tech & Online Courses  
• How to Apply  
• Ambassador Program  
Type one of these to explore!
"""

# ----------------------------
# OPPORTUNITY LISTS
# ----------------------------
NIGERIAN_SCHOLARSHIPS = [
    {
        "name": "MRS Oil Nigeria Plc Scholarship 2025/2026",
        "link": "https://www.mrsoilnigplc.net/scholarship/index.html"
    },
    {
        "name": "Dr. Fola Aina Fellowship Programme",
        "link": "https://www.triolafoundation.com/fellowship"
    }
]

FREE_TECH_OPPORTUNITIES = [
    {
        "name": "MIT Free Online Courses",
        "link": "https://ocw.mit.edu/pages/get-started/"
    },
    {
        "name": "Harvard Online Courses",
        "link": "https://online-learning.harvard.edu"
    }
]

INTERNATIONAL_SCHOLARSHIPS = [
    {
        "name": "KFUPM Graduate Programs & Scholarship 2026",
        "link": "https://cgis.kfupm.edu.sa/"
    },
    {
        "name": "Hamad Bin Khalifa University Scholarship 2026",
        "link": "https://www.hbku.edu.qa/en/admissions"
    },
    {
        "name": "United Nations Volunteer Program 2026",
        "link": "https://app.unv.org/?language=LAN_ENG&type=online"
    }
]

# ----------------------------
# SCHEDULED BROADCASTS
# ----------------------------
def send_message_to_group(text):
    try:
        bot.send_message(GROUP_CHAT_ID, text)
        print("Message sent")
    except Exception as e:
        print("Error sending message:", e)

def morning_nigeria():
    text = "📢 <b>Nigerian Scholarships & Fellowships</b>\n\n"
    text += "\n".join([f"• {o['name']} – Apply: {o['link']}" for o in NIGERIAN_SCHOLARSHIPS])
    send_message_to_group(text)

def afternoon_tech():
    text = "💻 <b>Free Tech & Online Learning Opportunities</b>\n\n"
    text += "\n".join([f"• {o['name']} – Apply: {o['link']}" for o in FREE_TECH_OPPORTUNITIES])
    send_message_to_group(text)

def night_international():
    text = "🌍 <b>International Scholarships & Programs</b>\n\n"
    text += "\n".join([f"• {o['name']} – Apply: {o['link']}" for o in INTERNATIONAL_SCHOLARSHIPS])
    send_message_to_group(text)

def start_scheduler():
    tz = pytz.timezone("Africa/Lagos")
    scheduler = BackgroundScheduler(timezone=tz)
    scheduler.add_job(morning_nigeria, CronTrigger(hour=8, minute=30))
    scheduler.add_job(afternoon_tech, CronTrigger(hour=13, minute=30))
    scheduler.add_job(night_international, CronTrigger(hour=20, minute=30))
    scheduler.start()
    print("Scheduler started (Africa/Lagos)")

# ----------------------------
# HELPER: Create Inline Buttons
# ----------------------------
def create_opportunity_buttons(category):
    markup = InlineKeyboardMarkup()
    for o in category:
        markup.add(InlineKeyboardButton(o['name'], url=o['link']))
    return markup

# ----------------------------
# PRIVATE CHAT HANDLER WITH NLP
# ----------------------------
@bot.message_handler(func=lambda m: m.chat.type == "private")
def handle_private_chat(message):
    text = message.text.lower()

    # Greeting
    if any(g in text for g in ["hi", "hello", "hey"]):
        bot.send_message(message.chat.id, WELCOME_TEXT)
        return

    # Help
    if "help" in text:
        bot.send_message(message.chat.id, WELCOME_TEXT)
        return

    # About
    if "about" in text or "scorelaship hub" in text:
        bot.send_message(message.chat.id, ABOUT_TEXT)
        return

    # Mission & Vision
    if "mission" in text or "vision" in text:
        bot.send_message(message.chat.id, MISSION_VISION_TEXT)
        return

    # Ambassador
    if "ambassador" in text or "ambassadors" in text:
        bot.send_message(message.chat.id, AMBASSADOR_TEXT)
        return

    # Joining groups
    if "join" in text or "groups" in text:
        bot.send_message(message.chat.id, JOIN_TEXT)
        return

    # Who benefits
    if "benefit" in text or "who can" in text:
        bot.send_message(message.chat.id, BENEFIT_TEXT)
        return

    # Opportunities listing
    if "opportunities" in text or "available" in text or "tech" in text or "nigerian" in text or "international" in text:
        reply_text = OPPORTUNITIES_TEXT
        markup = InlineKeyboardMarkup()
        if "nigerian" in text:
            markup = create_opportunity_buttons(NIGERIAN_SCHOLARSHIPS)
        elif "tech" in text:
            markup = create_opportunity_buttons(FREE_TECH_OPPORTUNITIES)
        elif "international" in text:
            markup = create_opportunity_buttons(INTERNATIONAL_SCHOLARSHIPS)
        bot.send_message(message.chat.id, reply_text, reply_markup=markup)
        return

    # Application guidance
    if "apply" in text:
        bot.send_message(message.chat.id, "To apply for any opportunity, click the link beside it. Make sure your documents are ready, CGPA is verified, and you meet eligibility criteria. Need help with which opportunity to apply for? Type 'Opportunities'.")
        return

    # Contact human support
    if "contact" in text or "human" in text:
        bot.send_message(message.chat.id, "📞 Need human assistance?\n• 08050962045\n• 08143048068")
        return

    # Unknown queries
    bot.send_message(message.chat.id, UNKNOWN_TEXT)

# ----------------------------
# MAIN
# ----------------------------
if __name__ == "__main__":
    if not BOT_TOKEN or not GROUP_CHAT_ID:
        print("ERROR: BOT_TOKEN or GROUP_CHAT_ID missing!")
        exit()

    bot.delete_webhook()
    start_scheduler()
    print("Bot running...")
    bot.infinity_polling()

