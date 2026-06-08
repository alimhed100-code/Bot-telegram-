"""
ملف الإعدادات الرئيسي للبوت
"""

# توكن البوت - استبدلها بتوكن حقيقي
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# معرف البوت الإداري
ADMIN_IDS = [123456789]  # أضف معرفات الإداريين هنا

# قاعدة البيانات
DATABASE_PATH = "bot_database.db"

# الإعدادات الافتراضية
DEFAULT_SETTINGS = {
    "maintenance": False,
    "notify_new_user": False,
    "notify_parent_ref": True,
    "short_interface": False,
    "delete_inline": False,
    "preview_links": False,
    "copy_button": False,
    "admin_reply_without_request": False,
    "always_show_menu": False,
    "restrict_new_users_no_username": False
}

# رسائل البدء المتاحة
START_MESSAGES = {
    "default": "🤖 مرحباً بك في البوت!\n\nاختر كتاباً من الأزرار أدناه أو اكتب مشكلتك وسأساعدك في العثور على الحل.",
    "custom1": "أهلاً وسهلاً! 📚\n\nاستكشف مكتبتنا الضخمة من الكتب أو أخبرني عن احتياجاتك.",
    "custom2": "🎓 مرحباً!\n\nاختر من قائمتنا الشاملة أو ابحث عن إجابة لسؤالك."
}

# رسالة الصيانة
MAINTENANCE_MESSAGE = """
🔧 عذراً! البوت حالياً تحت الصيانة.

يرجى المحاولة لاحقاً. شكراً لصبرك! ⏳
"""

# عدد الأزرار والرسائل الأقصى
MAX_BUTTONS = 3000
MAX_MESSAGES = 6000
MAX_VARIABLES = 1

print("✅ تم تحميل الإعدادات بنجاح")
