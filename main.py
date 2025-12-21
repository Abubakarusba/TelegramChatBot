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
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# --------------------------------------
# SCORELASHIP HUB INFO (ASSISTANT BRAIN)
# --------------------------------------
COMMUNITY_LINK = "https://chat.whatsapp.com/LwPfFoi2T2O6oXuRXpoZfd?mode=wwt"

ABOUT_TEXT = """👋 <b>Welcome to ScoreLaship Hub!</b>

ScoreLaship Hub is a student-focused opportunity platform dedicated to sharing:
• Scholarships (local & international)
• Fellowships & leadership programs
• Free tech & online courses
• Global opportunities for students & graduates
"""

JOIN_TEXT = f"""🤝 <b>How to Join ScoreLaship Hub</b>

You can join our active learning community using the link below:
👉 {COMMUNITY_LINK}

Stay updated, grow your network, and never miss an opportunity.
"""

OPPORTUNITIES_TEXT = """🎯 <b>What Opportunities Do We Share?</b>

• Nigerian scholarships & fellowships  
• International fully-funded programs  
• Free tech & online learning courses  
• Leadership & volunteering opportunities  
"""

BENEFIT_TEXT = """👥 <b>Who Can Benefit?</b>

• Secondary school leavers  
• Undergraduate & postgraduate students  
• Fresh graduates  
• Young professionals seeking growth  
"""

WELCOME_TEXT = f"""👋 <b>Hello!</b>

I’m the official assistant for <b>ScoreLaship Hub</b>.

You can ask me:
• What is ScoreLaship Hub?
• How do I join?
• What opportunities do you share?
• Who can benefit?

Or simply type <b>help</b> to get started.

🔗 Community link:
{COMMUNITY_LINK}
"""

# --------------------------------------
# FIXED OPPORTUNITY LISTS (UNCHANGED)
# --------------------------------------
NIGERIAN_SCHOLARSHIPS = [
    """🎓 <b>MRS Oil Nigeria Plc Scholarship 2025/2026</b>

<b>Who Can Apply:</b>
🎓 Undergraduate Students

<b>Deadline:</b>
📅 31st January 2026

<b>Apply👇</b>
https://www.mrsoilnigplc.net/scholarship/index.html
"""
]

FREE_TECH_OPPORTUNITIES = [
    """💻 <b>Free Online Courses (Harvard, MIT, Stanford, Yale)</b>

👉 https://online-learning.harvard.edu  
👉 https://ocw.mit.edu  
👉 https://online.stanford.edu  
👉 https://oyc.yale.edu  
"""
]

INTERNATIONAL_SCHOLARSHIPS = [
    """🌍 <b>International Opportunities</b>

KFUPM, Qatar HBKU, UN Volunteer Program
"""
]

# --------------------------------------
# GROUP MESSAGE FUNCTION
# --------------------------------------
def send_message_to_group(text):
    try:
        bot.send_message(GROUP_CHAT_ID, text)
        print("Message sent")
    except Exception as e:
        print("Error:", e)

# --------------------------------------
# SCHEDULED JOBS (UNCHANGED)
# --------------------------------------
def morning_nigeria():
    send_message_to_group("📢 <b>Nigerian Scholarships</b>\n\n" + NIGERIAN_SCHOLARSHIPS[0])

def afternoon_tech():
    send_message_to_group("💻 <b>Free Tech Oppo_
