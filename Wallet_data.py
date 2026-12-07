
# ============================================================
# 💾 پروژه: زمردکارت (ZomorrodCard) — فایل دیتابیس
# 🎯 هدف: توابع ذخیره و خواندن اطلاعات (کاربر، کیف پول، تراکنش)
# 🛠 کتابخانه‌ها: sqlite3, hashlib, datetime, secrets
# 👨‍💻 نویسنده: پوریا شهرآبادی (github.com/pourya-shahrabady)
# 📅 نسخه: 1.0
# 📄 مجوز: MIT
# 📚 برای مبتدیان: هر بخش با توضیح ساده مشخص شده
# ============================================================


# ------------------------------------------------------------
# 📚 بخش ۱: کتابخانه‌ها (ابزارهایی که این فایل استفاده می‌کنه)
# ------------------------------------------------------------

# --- ۱. SQLite: دیتابیس سبک و داخلی پایتون ---
# SQLite یه دیتابیس کامله که تو خود پایتون هست
# (نیازی به نصب جدا یا سرور نداره، فقط یه فایل wallet.db می‌سازه)
import sqlite3

# --- ۲. Hashlib: تبدیل رمز عبور به کد غیرقابل بازگشت ---
# با این کتابخانه رمزها رو هش می‌کنیم
# (هش = یه کد ۶۴ کاراکتری که ازش نمی‌شه رمز اصلی رو فهمید)
import hashlib

# --- ۳. تاریخ و زمان: برای ثبت زمان خطاها و تراکنش‌ها ---
from datetime import datetime

# --- ۴. ساخت کد پیگیری امن: برای شماره‌ی پیگیری تراکنش‌ها ---
# (به جای random استفاده می‌کنیم چون امن‌تره و قابل حدس نیست)
import secrets


# ═══════════════════════════════════════════════════════════
# 📝 ثبت خطاها در فایل error.txt (برای دیباگ بعدی)
# ═══════════════════════════════════════════════════════════
def log_error(error_message):
    """
    پیام خطا رو با تاریخ و ساعت تو فایل error.txt ذخیره می‌کنه.

    چرا لازمه؟ چون اگه برنامه خطا بده، می‌تونیم بعداً بریم ببینیم
    چی شده و درستش کنیم. (مثل دفترچه‌ای که دکتر یادداشت می‌نویسه)

    ورودی:
      error_message = متن خطا (مثلاً "خطا در دیتابیس")
    """

    # try/except: اگه حتی نوشتن خطا هم خطا داد، برنامه نترکه
    try:
        # open = باز کردن فایل error.txt
        # mode="a" = اضافه کن به آخر فایل (پاک نکن)
        # encoding="utf-8" = پشتیبانی از فارسی
        with open("error.txt", "a", encoding="utf-8") as f:

            # گرفتن زمان فعلی 
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # نوشتن خطا همراه با زمان
            f.write(f"[{timestamp}] {error_message}\n")

            # نوشتن یه خط جداکننده برای خواناتر شدن
            f.write("=" * 50 + "\n")

    except:
        # اگه حتی ثبت خطا هم خطا داد (مثلاً هارد پر بود)،
        # بی‌صدا ازش می‌گذریم — نمی‌خوایم برنامه به خاطر لاگ بترکه
        pass


# ═══════════════════════════════════════════════════════════
# 🔌 ساخت اتصال به دیتابیس SQLite
# ═══════════════════════════════════════════════════════════
def _connect():
    """
    یه اتصال جدید به دیتابیس wallet.db برمی‌گردونه.

    چرا اسمش با _ شروع شده؟
      چون قراره فقط داخل همین فایل (Wallet_data.py) استفاده بشه.
      (_ = private، یعنی «از بیرون فایل استفاده نکن»)

    timeout=30 چیه؟
      اگه دیتابیس توسط یه برنامه‌ی دیگه قفل شده باشه،
      تا ۳۰ ثانیه صبر می‌کنه و بعد خطا می‌ده.
      (بدون این، اگه دیتابیس قفل بود، فوری خطا می‌داد)

    خروجی:
      یه شیء اتصال (connection) که با execute / commit / close
      روش کار می‌کنیم
    """
    # sqlite3.connect = باز کردن فایل wallet.db
    # اگه فایل نباشه، خودش می‌سازدش
    return sqlite3.connect("wallet.db", timeout=30)


# ═══════════════════════════════════════════════════════════
# 🔐 هش کردن رمز عبور با SHA-256
# ═══════════════════════════════════════════════════════════
def _hash(pwd):
    """
    رمز عبور رو به یک رشته ۶۴ کاراکتری (هش) تبدیل می‌کنه.

    هش چیه؟
      یه تبدیل یک‌طرفه‌ست: از رمز اصلی، هش ساخته می‌شه.
      ولی از هش **نمی‌شه** رمز اصلی رو فهمید.
      (مثل اینکه گوشت رو چرخ کنی — دیگه نمی‌تونی به گوشت اولی برگردی)

    چرا هش می‌کنیم؟
      اگه دیتابیس هک بشه یا کسی فایل wallet.db رو باز کنه،
      فقط هش‌ها رو می‌بینه، نه رمزهای واقعی کاربران.

    ورودی:
      pwd = رمز عبور به صورت رشته (مثلاً "Hello123")

    خروجی:
      یه رشته ۶۴ کاراکتری از حروف و اعداد هگزا (0-9, a-f)
      مثال: "8a4b...f2c1"
    """
    # pwd.encode()              → تبدیل رشته به بایت (چون sha256 بایت می‌خواد)
    # hashlib.sha256(...)       → محاسبه‌ی هش SHA-256
    # .hexdigest()              → تبدیل به رشته‌ی ۶۴ کاراکتری هگزا
    return hashlib.sha256(pwd.encode()).hexdigest()


# ═══════════════════════════════════════════════════════════
# 🏗 ساخت جدول‌های دیتابیس
# ═══════════════════════════════════════════════════════════
def init_db():
    """
    دیتابیس رو آماده می‌کنه: سه جدول اصلی رو می‌سازه.

    جدول‌ها:
      ۱. users         → کاربران (نام کاربری، رمز هش‌شده)
      ۲. wallets       → کیف پول (شبا، CVV، تاریخ، موجودی)
      ۳. transactions  → تراکنش‌ها (واریز، برداشت، انتقال)

    چرا IF NOT EXISTS؟
      چون این تابع هر بار موقع شروع برنامه اجرا می‌شه.
      اگه جدول از قبل بود، دوباره ساخته نشه (خطا نده).
    """
    try:
        conn = _connect()
        c = conn.cursor()  # cursor = ابزار اجرای SQL

        # ─── جدول کاربران ───
        # id: خودکار زیاد می‌شه | username: یکتا | password: هش‌شده
        c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL)
        """)

        # ─── جدول کیف پول ───
        # user_id: به users.id وصل می‌شه | balance: پیش‌فرض ۰ | iban: یکتا
        c.execute("""
        CREATE TABLE IF NOT EXISTS wallets (
            user_id INTEGER PRIMARY KEY,
            balance REAL DEFAULT 0,
            card_name TEXT,
            expiry_date TEXT,
            cvv TEXT,
            iban TEXT UNIQUE)
        """)

        # ─── جدول تراکنش‌ها ───
        #  tracking:پیگیری کد 
        c.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            destination TEXT,
            tracking TEXT,
            date TEXT NOT NULL)
        """)

        conn.commit()   # ذخیره تغییرات (بدون این، هیچی ذخیره نمی‌شه)
        conn.close()    # آزاد کردن دیتابیس


    # ⚠️ خطای غیرمنتظره (مثلاً هارد پر بود یا دیتابیس خراب شد)
    except Exception as e:
        # خطا رو تو error.txt ثبت کن (برای دیباگ)
        log_error(f"init_db failed: {str(e)}")


    
# ═══════════════════════════════════════════════════════════
# 🎁 مقدار ثابت‌های برنامه
# ═══════════════════════════════════════════════════════════
gift = 100   # هدیه خوش‌آمدگویی به کاربر جدید (دلار)

# ═══════════════════════════════════════════════════════════
# 📝 ثبت‌نام کاربر جدید
# ═══════════════════════════════════════════════════════════
def register_user(username, password):
    """
    کاربر جدید رو تو دیتابیس ثبت می‌کنه.

    مراحل:
      ۱. چک می‌کنه نام کاربری تکراری نباشه
      ۲. رمز رو هش می‌کنه
      ۳. تو جدول users ذخیره می‌کنه
      ۴. براش کیف پول با موجودی هدیه می‌سازه

    خروجی: (موفق؟، پیام، شناسه کاربر)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── چک تکراری نبودن نام کاربری ───
        c.execute("SELECT id FROM users WHERE username=?", (username,))

        # ─── اگه نام کاربری تکراری بود ───
        if c.fetchone():
            conn.close()

            # خروجی: (موفق نبود، پیام، بدون شناسه)
            return False, "نام کاربری تکراری است", None

        # ─── هش کردن رمز (ذخیره‌ی امن) ───
        hashed = _hash(password)

        # ─── ذخیره کاربر در جدول users ───
        c.execute(
            "INSERT INTO users (username, password) VALUES (?,?)", (username, hashed)
        )

        # lastrowid = شناسه‌ای که دیتابیس خودکار داد (id کاربر جدید)
        uid = c.lastrowid

        # ─── ساخت کیف پول با موجودی هدیه ───
        c.execute(
            "INSERT INTO wallets (user_id, balance) VALUES (?,?)",
            (uid, gift),
        )

        # ─── اگه همه‌چیز موفق بود ───
        conn.commit()
        conn.close()

        # خروجی: (موفق، پیام، شناسه کاربر جدید)
        return True, "ثبت نام موفق", uid

    # ⚠️ اگه هر خطایی رخ داد (مثلاً دیتابیس قطع شد)
    except Exception as error:
        # خروجی: (موفق نبود، پیام خطا، بدون شناسه)
        log_error(f"register_user failed: {str(error)}")
        return False, f"خطای سیستمی: {str(error)}", None

# ═══════════════════════════════════════════════════════════
# 🔑 ورود کاربر
# ═══════════════════════════════════════════════════════════
def login_user(username, password):
    """
    نام کاربری و رمز رو با دیتابیس چک می‌کنه.

    مراحل:
      ۱. رمز ورودی رو هش می‌کنه
      ۲. تو جدول users دنبال کاربری با این نام و رمز می‌گرده
      ۳. اگه پیدا شد → ورود موفق + شناسه کاربر
      ۴. اگه پیدا نشد → پیام «نام کاربری یا رمز اشتباه»

    خروجی: (موفق؟، پیام، شناسه کاربر)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── هش کردن رمز ورودی ───
        # (چون تو دیتابیس رمز هش‌شده ذخیره شده، باید ورودی رو هم هش کنیم)
        hashed = _hash(password)

        # ─── جستجوی کاربر با نام و رمز ───
        c.execute(
            "SELECT id FROM users WHERE username=? AND password=?", (username, hashed)
        )

        # fetchone = یه ردیف (اگه پیدا شد) یا None (اگه نبود)
        row = c.fetchone()
        conn.close()


        return (

            # ─── اگه کاربر پیدا شد ───
            # خروجی: (موفق، پیام، شناسه کاربر)
            (True, "ورود موفق", row[0])
            if row
            
            # ─── اگه پیدا نشد ───
            # خروجی: (موفق نبود، پیام، بدون شناسه)
            else (False, "نام کاربری یا رمز اشتباه", None)
        )

    # ⚠️ خطای غیرمنتظره
    except Exception as error:
        # خروجی: فقط False (باگ! باید ۳ تا باشه)
        log_error(f"login_user failed: {str(error)}")
        return False


# ═══════════════════════════════════════════════════════════
# 💰 گرفتن موجودی کیف پول کاربر
# ═══════════════════════════════════════════════════════════
def get_balance(uid):
    """
    موجودی کیف پول کاربر رو از دیتابیس می‌خونه.

    ورودی:
      uid = شناسه کاربر

    خروجی:
      موجودی (عدد اعشاری) — اگه کاربر کیف پول نداشت، ۰ برمی‌گردونه
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── جستجوی موجودی با شناسه کاربر ───
        c.execute("SELECT balance FROM wallets WHERE user_id=?", (uid,))
        row = c.fetchone()
        conn.close()

        # ─── خروجی ───
        # اگه ردیف پیدا شد → row[0] = موجودی
        # اگه پیدا نشد → ۰ (کاربر کیف پول نداره)
        return row[0] if row else 0

    # ⚠️ اگه خطایی رخ داد (مثلاً دیتابیس قطع شد)
    except Exception as error:
        log_error(f"get_balance(user_id={uid}) failed: {str(error)}")

        # ─── خروجی: ۰ ───
        # (اگه خطا داد، برنامه نترکه و موجودی ۰ برگردون)
        return 0


# ═══════════════════════════════════════════════════════════
# 💾 به‌روزرسانی موجودی کیف پول
# ═══════════════════════════════════════════════════════════
def update_balance(uid, new_balance):
    """
    موجودی کیف پول کاربر رو با مقدار جدید عوض می‌کنه.

    ورودی:
      uid         = شناسه کاربر
      new_balance = موجودی جدید (مثلاً بعد از واریز یا برداشت)

    ⚠️ این تابع چیزی برنمی‌گردونه (void)
    (فقط مقدار رو تو دیتابیس ذخیره می‌کنه)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── آپدیت موجودی با شناسه کاربر ───
        c.execute("UPDATE wallets SET balance=? WHERE user_id=?", (new_balance, uid))

        # ذخیره تغییرات (بدون این، هیچی ذخیره نمی‌شه!)
        conn.commit()
        conn.close()

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"update_balance(user_id={uid}) failed: {str(error)}")
        try:
            conn.close()   # ← بستن اتصال حتی تو حالت خطا
        except:
            pass


# ═══════════════════════════════════════════════════════════
# 📝 ثبت یک تراکنش جدید در تاریخچه
# ═══════════════════════════════════════════════════════════
def add_transaction(uid, typ, amount, dest, tracking):
    """
    یک تراکنش جدید رو تو جدول transactions ذخیره می‌کنه.

    ورودی:
      uid      = شناسه کاربر
      typ      = نوع تراکنش (deposit / withdraw / transfer / receive)
      amount   = مبلغ
      dest     = مقصد (برای انتقال، شباى گیرنده — برای بقیه خالی)
      tracking = کد پیگیری (رشته تصادفی ۳۲ کاراکتری)

    ⚠️ این تابع چیزی برنمی‌گردونه (void)
    (فقط تراکنش رو ذخیره می‌کنه)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── گرفتن زمان فعلی ───
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # ─── درج تراکنش در جدول ───
        # ۶ تا ? داریم، ۶ تا مقدار هم می‌دیم (به همون ترتیب)
        c.execute(
            "INSERT INTO transactions (user_id, type, amount, destination, tracking, date) VALUES (?,?,?,?,?,?)",
            (uid, typ, amount, dest, tracking, now),
        )

        # ذخیره تغییرات (بدون این، تراکنش ثبت نمی‌شه!)
        conn.commit()
        conn.close()

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"add_transaction failed: {str(error)}")
        try:
            conn.close()   # ← بستن اتصال حتی تو حالت خطا
        except:
            pass

# ═══════════════════════════════════════════════════════════
# 🔍 چک می‌کنه نام کاربری قبلاً ثبت شده یا نه
# ═══════════════════════════════════════════════════════════
def is_username_exists(username):
    """
    بررسی می‌کنه آیا این نام کاربری تو دیتابیس هست یا نه.

    ورودی:
      username = نام کاربری مورد بررسی

    خروجی:
      True  → نام کاربری قبلاً ثبت شده
      False → نام کاربری آزاده (یا خطا رخ داد)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── جستجوی نام کاربری ───
        c.execute("SELECT id FROM users WHERE username = ?", (username,))
        row = c.fetchone()
        conn.close()

        # ─── خروجی ───
        # row is not None → اگه ردیفی پیدا شد (یعنی نام کاربری هست) → True
        # row is None     → اگه پیدا نشد (یعنی آزاده) → False
        return row is not None

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"is_username_exists: {str(error)}")

        # ─── خروجی: False ───
        # (اگه خطا داد، فرض کن نام کاربری آزاده نیست — برنامه نترکه)
        return True


# ═══════════════════════════════════════════════════════════
# 📝 به‌روزرسانی اطلاعات کارت (نام، تاریخ، CVV، شبا)
# ═══════════════════════════════════════════════════════════
def update_wallet_info(uid, card_name=None, expiry_date=None, cvv=None, iban=None):
    """
    اطلاعات کارت کاربر رو آپدیت می‌کنه.

    ورودی:
      uid         = شناسه کاربر
      card_name   = نام دارنده کارت (اختیاری)
      expiry_date = تاریخ انقضا (اختیاری)
      cvv         = کد CVV (اختیاری)
      iban        = شماره شبا (اختیاری)

    نکته:
      فقط فیلدهایی که مقدارشون None نباشه آپدیت می‌شن.
      (اگه card_name=None بدی، نام کارت عوض نمی‌شه)

    خروجی: (موفق؟، پیام)
      (True, "اطلاعات با موفقیت ذخیره شد")
      (False, "این شماره شبا قبلاً توسط کاربر دیگری ثبت شده است")
      (False, "خطای سیستمی")
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # 📝 آپدیت فیلدها (فقط اونایی که None نیستن)
        try:
            if card_name is not None:
                c.execute(
                    "UPDATE wallets SET card_name=? WHERE user_id=?", (card_name, uid)
                )
            if expiry_date is not None:
                c.execute(
                    "UPDATE wallets SET expiry_date=? WHERE user_id=?",
                    (expiry_date, uid),
                )
            if cvv is not None:
                c.execute("UPDATE wallets SET cvv=? WHERE user_id=?", (cvv, uid))
            if iban is not None:
                c.execute("UPDATE wallets SET iban=? WHERE user_id=?", (iban, uid))

            # ذخیره تغییرات
            conn.commit()

            # ─── خروجی: موفقیت ───
            return (True, "اطلاعات با موفقیت ذخیره شد")

        # ⚠️ خطای شباى تکراری (UNIQUE constraint)
        except sqlite3.IntegrityError:
            # ─── خروجی: شبا تکراریه ───
            return (False, "این شماره شبا قبلاً توسط کاربر دیگری ثبت شده است")

        # 🧹 بستن اتصال (در هر حالتی)
        finally:
            conn.close()

    # ⚠️ خطای غیرمنتظره
    except Exception as error:
        log_error(f"update_wallet_info failed: {str(error)}")

        # ─── خروجی: خطای سیستمی ───
        return (False, "خطای سیستمی")


# ═══════════════════════════════════════════════════════════
# 💳 گرفتن اطلاعات کارت کیف پول کاربر
# ═══════════════════════════════════════════════════════════
def get_wallet_info(uid):
    """
    اطلاعات کارت کاربر رو از دیتابیس می‌خونه.

    ورودی:
      uid = شناسه کاربر

    خروجی:
      یه دیکشنری با ۴ کلید:
        card_name   = نام دارنده کارت (یا None)
        expiry_date = تاریخ انقضا (یا None)
        cvv         = کد CVV (یا None)
        iban        = شماره شبا (یا None)

      اگه خطا رخ بده → دیکشنری خالی {} برمی‌گردونه
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── گرفتن ۴ ستون از جدول wallets ───
        c.execute(
            "SELECT card_name, expiry_date, cvv, iban FROM wallets WHERE user_id=?",
            (uid,),
        )
        row = c.fetchone()
        conn.close()

        # ─── خروجی: دیکشنری با ۴ کلید ───
        # اگه row وجود داشت → هر مقدار از row گرفته می‌شه
        # اگه row وجود نداشت (None) → همه‌ی مقدارها None می‌شن
        return {
            "card_name": row[0] if row else None,
            "expiry_date": row[1] if row else None,
            "cvv": row[2] if row else None,
            "iban": row[3] if row else None,
        }

    # ⚠️ اگه خطایی رخ داد (مثلاً دیتابیس قطع شد)
    except Exception as error:
        log_error(f"get_wallet_info failed: {str(error)}")

        # ─── خروجی: دیکشنری خالی ───
        # (تا برنامه‌ی اصلی نترکه؛ بعداً با .get() مقادیر None می‌شن)
        return {}


# ═══════════════════════════════════════════════════════════
# 🔄 انتقال وجه بین دو کاربر (کارت به کارت)
# ═══════════════════════════════════════════════════════════
def transfer_funds(from_uid, to_iban, amount, sender_name):
    """
    انتقال وجه از یک کاربر به کاربر دیگه با شماره شبا.

    ورودی:
      from_uid    = شناسه فرستنده
      to_iban     = شماره شبای گیرنده
      amount      = مبلغ انتقال
      sender_name = نام فرستنده (برای نمایش در تاریخچه گیرنده)

    مراحل:
      ۱. پیدا کردن گیرنده با شبا
      ۲. چک نبودن انتقال به خود
      ۳. چک موجودی کافی فرستنده
      ۴. کم کردن از فرستنده و اضافه کردن به گیرنده
      ۵. ثبت دو تراکنش (transfer برای فرستنده، receive برای گیرنده)

    خروجی: (موفق؟، پیام، موجودی جدید فرستنده، کد پیگیری)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── پیدا کردن گیرنده با شماره شبا ───
        c.execute("SELECT user_id FROM wallets WHERE iban=?", (to_iban,))
        row = c.fetchone()

        # ─── اگه گیرنده پیدا نشد ───
        if not row:
            conn.close()
            # خروجی: (موفق نبود، پیام، بدون موجودی، بدون کد پیگیری)
            return False, "گیرنده یافت نشد", None, None

        # شناسه گیرنده
        to_uid = row[0]

        # ─── چک انتقال به خود ───
        if from_uid == to_uid:
            conn.close()
            return False, "انتقال به خود", None, None

        # ─── چک موجودی فرستنده ───
        c.execute("SELECT balance FROM wallets WHERE user_id=?", (from_uid,))
        bal = c.fetchone()[0]
        if bal < amount:
            conn.close()
            return False, "موجودی کافی نیست", None, None

        # 💸 انجام انتقال
        # کم کردن از فرستنده
        c.execute(
            "UPDATE wallets SET balance=balance-? WHERE user_id=?", (amount, from_uid)
        )
        # اضافه کردن به گیرنده
        c.execute(
            "UPDATE wallets SET balance=balance+? WHERE user_id=?", (amount, to_uid)
        )

        # ساخت کد پیگیری یکتا
        tracking = secrets.token_hex(16)

        # گرفتن زمان فعلی
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # ─── ثبت تراکنش فرستنده (transfer) ───
        c.execute(
            "INSERT INTO transactions (user_id, type, amount, destination, tracking, date) VALUES (?,?,?,?,?,?)",
            (from_uid, "transfer", amount, f"IBAN:{to_iban}", tracking, now),
        )

        # ─── ثبت تراکنش گیرنده (receive) ───
        c.execute(
            "INSERT INTO transactions (user_id, type, amount, destination, tracking, date) VALUES (?,?,?,?,?,?)",
            (to_uid, "receive", amount, sender_name, tracking, now),
        )

        # ─── گرفتن موجودی جدید فرستنده ───
        c.execute("SELECT balance FROM wallets WHERE user_id=?", (from_uid,))
        new_bal = c.fetchone()[0]

        conn.commit()
        conn.close()

        # خروجی: (موفق، پیام، موجودی جدید، کد پیگیری)
        return True, "انتقال موفق", new_bal, tracking

    # ⚠️ خطای غیرمنتظره
    except Exception as error:
        log_error(f"transfer_funds failed: {str(error)}")
        # خروجی: (موفق نبود، پیام، بدون موجودی، بدون کد پیگیری)
        return False, "عملیات ناموفق بود", None, None


# ═══════════════════════════════════════════════════════════
# 🏦 چک می‌کنه شماره شبا قبلاً ثبت شده یا نه
# ═══════════════════════════════════════════════════════════
def is_iban_registered(iban):
    """
    بررسی می‌کنه آیا این شماره شبا تو دیتابیس (جدول wallets) هست یا نه.

    ورودی:
      iban = شماره شباى مورد بررسی

    خروجی:
      True  → شبا قبلاً توسط یک کاربر ثبت شده
      False → شبا آزاده (یا خطا رخ داد)
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── جستجوی شبا در جدول wallets ───
        c.execute("SELECT user_id FROM wallets WHERE iban = ?", (iban,))
        row = c.fetchone()
        conn.close()

        # ─── خروجی ───
        # row is not None → اگه ردیفی پیدا شد (یعنی شبا ثبت شده) → True
        # row is None     → اگه پیدا نشد (یعنی آزاده) → False
        return row is not None

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"is_iban_registered: {str(error)}")

        # ─── خروجی: False ───
        # (اگه خطا داد، فرض کن شبا آزاده — برنامه نترکه)
        return False



# ═══════════════════════════════════════════════════════════
# 🔁 چک می‌کنه شبا توسط کاربر دیگه‌ای ثبت نشده باشه
# ═══════════════════════════════════════════════════════════
def is_iban_duplicate(iban, user_id):
    """
    بررسی می‌کنه آیا این شماره شبا قبلاً توسط **کاربر دیگری** ثبت شده یا نه.

    ورودی:
      iban    = شماره شباى مورد بررسی
      user_id = شناسه کاربر فعلی (خود کاربر)

    خروجی:
      True  → این شبا قبلاً توسط کاربر دیگه‌ای ثبت شده (تکراریه)
      False → این شبا برای کاربر دیگه‌ای ثبت نشده (آزاده) یا خطا رخ داد
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── جستجوی شبا در جدول wallets ───
        # شرط: شبا برابر باشه و user_id مخالف کاربر فعلی باشه
        # (یعنی دنبال شبایی می‌گردیم که مال کاربر دیگه‌ای باشه)
        c.execute(
            "SELECT user_id FROM wallets WHERE iban = ? AND user_id != ?",
            (iban, user_id),
        )
        row = c.fetchone()
        conn.close()

        # ─── خروجی ───
        # row is not None → اگه ردیفی پیدا شد (یعنی کاربر دیگه‌ای این شبا رو داره) → True
        # row is None     → اگه پیدا نشد (یعنی آزاده) → False
        return row is not None

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"is_iban_duplicate failed: {str(error)}")

        # ─── خروجی: False ───
        # (اگه خطا داد، فرض کن تکراری نیست تا برنامه نترکه)
        return False


# ═══════════════════════════════════════════════════════════
# 📜 گرفتن تاریخچه تراکنش‌های کاربر
# ═══════════════════════════════════════════════════════════
def get_user_transactions(user_id, limit=50):
    """
    آخرین تراکنش‌های کاربر رو از دیتابیس می‌خونه.

    ورودی:
      user_id = شناسه کاربر
      limit   = حداکثر تعداد تراکنش (پیش‌فرض ۵۰ تا)

    خروجی:
      یه لیست از تاپل‌ها، هر تاپل شامل ۵ مقدار:
        (type, amount, destination, tracking, date)

      ترتیب: از جدیدترین به قدیمی‌ترین (ORDER BY id DESC)

      اگه خطا رخ بده → لیست خالی [] برمی‌گردونه
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # ─── گرفتن تراکنش‌ها با ترتیب نزولی ───
        # ORDER BY id DESC = جدیدترین اول
        # LIMIT ? = فقط limit تا (پیش‌فرض ۵۰)
        c.execute(
            "SELECT type, amount, destination, tracking, date FROM transactions WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (user_id, limit),
        )

        # fetchall = همه‌ی ردیف‌ها رو یه جا برمی‌گردونه
        rows = c.fetchall()
        conn.close()

        # ─── خروجی: لیست تاپل‌ها ───
        return rows

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"get_user_transactions failed: {str(error)}")

        # ─── خروجی: لیست خالی ───
        # (تا ZomorrodCard.py بتونه با for روش حلقه بزنه و خطا نده)
        return []


# ═══════════════════════════════════════════════════════════
# 📊 گرفتن آمار ماهانه درآمد و هزینه (برای صفحه آمار)
# ═══════════════════════════════════════════════════════════
def get_monthly_stats(user_id, year, period_type="first_6"):
    """
    آمار درآمد و هزینه کاربر رو برای هر ماه از یک نیم‌سال برمی‌گردونه.

    ورودی:
      user_id     = شناسه کاربر
      year        = سال (مثلاً 2025)
      period_type = "first_6" (نیم‌سال اول: ژانویه تا ژوئن) یا
                    "second_6" (نیم‌سال دوم: جولای تا دسامبر)

    خروجی:
      یه تاپل ۳تایی:
        months   = لیست اسم ماه‌ها (مثلاً ["Jan", "Feb", ...])
        incomes  = لیست مبالغ درآمد هر ماه
        expenses = لیست مبالغ هزینه هر ماه

      اگه خطا رخ بده → ([], [], [])
    """
    try:
        conn = _connect()
        c = conn.cursor()

        # 📅 تعیین محدوده ماه‌ها (نیم‌سال اول یا دوم)
        if period_type == "first_6":
            month_range = range(1, 7)      # ۱ تا ۶ (ژانویه تا ژوئن)
        else:
            month_range = range(7, 13)     # ۷ تا ۱۲ (جولای تا دسامبر)

        # ─── لیست‌های خروجی (اول خالی، بعداً پر می‌شن) ───
        months = []
        incomes = []
        expenses = []

        # ─── اسم ماه‌ها (برای نمایش روی نمودار) ───
        month_names = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
        ]

        # 🔁 حلقه روی هر ماه (۶ بار)
        for month in month_range:

            # ─── محاسبه درآمد ماه ───
            # درآمد = deposit (واریز) یا receive (دریافت)
            # strftime('%Y', date) = سال | strftime('%m', date) = ماه
            # f"{month:02d}" = ماه دو رقمی (مثل "01" به جای "1")
            c.execute(
                """
                SELECT SUM(amount) FROM transactions
                WHERE user_id = ?
                AND (type = 'deposit' OR type = 'receive')
                AND strftime('%Y', date) = ?
                AND strftime('%m', date) = ?
            """,
                (user_id, str(year), f"{month:02d}"),
            )
            row_inc = c.fetchone()

            # اگه هیچ تراکنشی نبود، SUM مقدار None برمی‌گردونه → ۰ بذار
            inc_amount = row_inc[0] if row_inc[0] is not None else 0

            # ─── محاسبه هزینه ماه ───
            # هزینه = withdraw (برداشت) یا transfer (انتقال)
            c.execute(
                """
                SELECT SUM(amount) FROM transactions
                WHERE user_id = ?
                AND (type = 'withdraw' OR type = 'transfer')
                AND strftime('%Y', date) = ?
                AND strftime('%m', date) = ?
            """,
                (user_id, str(year), f"{month:02d}"),
            )
            row_exp = c.fetchone()
            exp_amount = row_exp[0] if row_exp[0] is not None else 0

            # ─── اضافه کردن به لیست‌ها ───
            # month_names[month-1] چون ایندکس از ۰ شروع می‌شه
            months.append(month_names[month - 1])
            incomes.append(inc_amount)
            expenses.append(exp_amount)

        conn.close()

        # ─── خروجی: سه لیست ───
        return months, incomes, expenses

    # ⚠️ اگه خطایی رخ داد
    except Exception as error:
        log_error(f"get_monthly_stats failed: {str(error)}")

        # ─── خروجی: سه لیست خالی ───
        # (تا ZomorrodCard.py بتونه نمودار خالی رسم کنه و خطا نده)
        return [], [], []


