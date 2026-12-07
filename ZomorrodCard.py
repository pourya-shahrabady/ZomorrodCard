# ============================================================
# 📱 پروژه: زمردکارت (ZomorrodCard)
# 🎯 هدف: کیف پول دیجیتال با رابط گرافیکی
# 🛠 کتابخانه‌ها: customtkinter, sqlite (از Wallet_data), matplotlib
# 👨‍💻 نویسنده: پوریا شهرآبادی (github.com/pourya-shahrabady)
# 📅 نسخه: 1.0
# 📄 مجوز: MITنسخه: 1.0
# 📚 برای مبتدیان: هر بخش با توضیح ساده مشخص شده
# ============================================================


# ------------------------------------------------------------
# 📚 بخش ۱: کتابخانه‌ها (ابزارهایی که برنامه ازشون استفاده می‌کنه)
# ------------------------------------------------------------

# --- ۱. CustomTkinter: کتابخانه‌ی ساخت پنجره و دکمه و ظاهر برنامه ---
# نسخه‌ی مدرن و زیبای Tkinter هست که تم تاریک/روشن داره
import customtkinter as ctk

# --- ۲. توابع دیتابیس: ذخیره و خواندن اطلاعات کاربران و تراکنش‌ها ---
# علامت * یعنی همه‌ی توابع داخل این فایل رو یکجا می‌خوایم
# (مثل login_user, register_user, get_balance, add_transaction و...)
from Wallet_data import *

# --- ۳. پیام‌باکس: برای نمایش پیام‌های خطا، موفقیت و تأیید به کاربر ---
from CTkMessagebox import CTkMessagebox

# --- ۴. ابزارهای بررسی متن (Regex): برای اعتبارسنجی نام کاربری، رمز، شبا و... ---
# fullmatch = کل متن باید با الگو یکی باشه
# search    = یه بخش از متن با الگو یکی باشه کافیه
# match     = از اول متن با الگو مقایسه کنه
from re import fullmatch, search, match

# --- ۵. ابزار تاریخ و زمان: برای گرفتن تاریخ امروز و ثبت زمان تراکنش‌ها ---
from datetime import datetime

# --- ۶. ساخت کد پیگیری امن: برای ساختن شماره‌ی پیگیری تصادفی تراکنش‌ها ---
# (به جای random استفاده می‌کنیم چون امن‌تره و قابل حدس نیست)
import secrets

# ------------------------------------------------------------
# 📊 بخش ۲: کتابخانه‌های رسم نمودار (برای صفحه‌ی آمار)
# ------------------------------------------------------------

# --- ۷. Matplotlib: کتابخانه‌ی رسم نمودار ---
import matplotlib

# می‌گیم فقط نمودار رو داخل عکس ذخیره کن، پنجره‌ی جدا باز نکن
# (چون می‌خوایم نمودار رو داخل برنامه‌ی خودمون نشون بدیم، نه یه پنجره‌ی جدا)
matplotlib.use("Agg")  # جلوگیری از باز شدن پنجره اضافی

# pyplot = ابزار اصلی رسم نمودار
import matplotlib.pyplot as plt

# numpy = ابزار کار با آرایه‌ها و اعداد (matplotlib بهش نیاز داره)
import numpy as np

# io = ابزار کار با داده‌ها در حافظه (به جای فایل روی هارد)
# ازش استفاده می‌کنیم تا نمودار رو مستقیم به عکس تبدیل کنیم
import io

# --- ۸. Pillow (PIL): کتابخانه‌ی کار با تصاویر ---
# Image    = باز کردن و تغییر اندازه‌ی عکس
# ImageTk  = تبدیل عکس به شکلی که Tkinter بتونه نشون بده
from PIL import Image, ImageTk


class Wallet:
    """قلب برنامه - همه‌ی صفحه‌ها رو می‌سازه و مدیریت می‌کنه"""
    def __init__(self, root):
        """
        🎬 سازنده (Constructor) - اولین تابعی که موقع ساخت کلاس اجرا می‌شه

        وظیفه‌اش آماده‌سازی اولیه‌ی برنامه‌ست:
          ۱. ذخیره‌ی پنجره‌ی اصلی
          ۲. تنظیم آیکون برنامه
          ۳. تنظیمات پنجره (اندازه، تم، عنوان)
          ۴. آماده‌سازی متغیرهای حالت (مثل شناسه‌ی کاربر)
          ۵. بارگذاری تصاویر آیکون چشم
          ۶. ساختن دیتابیس (اگه وجود نداشته باشه)
          ۷. نمایش صفحه‌ی ورود

        ورودی:
          root = پنجره‌ی اصلی برنامه (CTk یا Tk)
        """

        self.root = root # پنجره‌ی اصلی رو نگه می‌داریم تا از هر متدی بهش دسترسی داشته باشیم
        
        # --- آیکون برنامه ---
        try:
            icon_image = Image.open("./bank-card-security.png")
            icon_image = icon_image.resize((48, 48), Image.Resampling.LANCZOS)
            self.icon_photo = ImageTk.PhotoImage(icon_image)

            # ۲۰۰ms صبر می‌کنیم چون پنجره هنوز کامل ساخته نشده
            self.root.after(200, lambda: self.root.iconphoto(False, self.icon_photo))

            # نگه داشتن مرجع عکس وگرنه پایتون پاکش می‌کنه و آیکون محو می‌شه
            self.root._icon_ref = self.icon_photo
        except:
            pass # اگه فایل نبود، برنامه نترکه
        
        self.window_config() # تنظیمات پنجره (اندازه، تم، عنوان)
        
        # شناسه‌ی کاربری که وارد شده. تا قبل از ورود None هست
        # (بعد از ورود موفق، این مقدار با شناسه‌ی واقعی از دیتابیس پر می‌شه)
        self.current_user_id = None


        self.qavanin_tayid = False# آیا کاربر قوانین رو پذیرفته؟
        
        # --- ۴ آیکون چشم (چون ۲ حالت تم × ۲ حالت باز/بسته داریم) ---
        # برای مخفی/نمایش اطلاعات کارت استفاده می‌شن
        try:
            self.eye_open_light = ctk.CTkImage(Image.open("./eye-1 b.png"), size=(24, 24))
            self.eye_open_dark = ctk.CTkImage(Image.open("./eye-1.png"), size=(24, 24))
            self.eye_closed_light = ctk.CTkImage(Image.open("./eye-2 b.png"), size=(24, 24))
            self.eye_closed_dark = ctk.CTkImage(Image.open("./eye-2.png"), size=(24, 24))
        except:
            self.eye_open_light = None
            self.eye_open_dark = None
            self.eye_closed_light = None
            self.eye_closed_dark = None
        # True = اطلاعات کارت مخفی (شماره شبا و CVV با ● پوشیده‌ن)
        # چرا پیش‌فرض مخفی؟ چون امنیت مهم‌تره
        self.card_details_hidden = True

        init_db() # اول دیتابیس بساز
        self.show_login_page()# بعد صفحه ورود رو نشون بده

# ============================================================
# ⚙️ تنظیمات پنجره (اندازه، موقعیت، تم، عنوان)
# ============================================================
    def window_config(self):
        """
        ⚙️ تنظیمات اولیه‌ی پنجره‌ی اصلی
        اندازه، موقعیت، تم، رنگ و عنوان رو تعیین می‌کنه
        """

        # اندازه و موقعیت پنجره
        # 410x700 = عرض×ارتفاع (پیکسل)
        # +600+50 = فاصله از چپ و بالا (موقعیت روی صفحه)
        self.root.geometry("410x700+600+50")
        ctk.set_appearance_mode("dark")   # تم تاریک پیش‌فرض (بعداً با دکمه‌ی تغییر تم عوض می‌شه)
        ctk.set_default_color_theme("green")    # تم رنگی سبز (رنگ دکمه‌ها و ویجت‌ها)
        self.root.configure(fg_color=("#F5F7FA", "#0A0A0A")) #رنگ پس‌زمینه پنجره. تاپل یعنی: رنگ اول برای تم روشن، رنگ دوم برای تم تیره.
        self.root.title("ZomorrodCard")    # عنوانی که بالای پنجره نوشته می‌شه


# ============================================================
# 📝 ثبت خطاها در فایل error.txt
# ============================================================
    def error(self, error_message):
        """📝 ثبت خطاها در فایل error.txt برای پیگیری بعدی"""

        try:
            # mode="a" یعنی اضافه کن به آخر فایل (پاک نکن)
            # encoding="utf-8" برای پشتیبانی از فارسی
            with open("error.txt", mode="a", encoding="utf-8") as file:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")#زمان فعلی
                file.write(f"[{timestamp}] {error_message}\n")# نوشتن خطا همراه با زمان
                file.write("=" * 50 + "\n")# خط جداکننده برای خوانایی بهتر
        except Exception:
            pass
# ============================================================
# 🌓 تغییر تم بین روشن و تیره
# ============================================================
    def toggle_theme(self):
        """🌓 تغییر تم بین روشن و تیره"""

        # اگه تاریکه → روشن کن، اگه روشنه → تیره کن
        if ctk.get_appearance_mode() == "Dark":
            ctk.set_appearance_mode("Light")
        else:
            ctk.set_appearance_mode("Dark")

        # (خورشید ↔ ماه)آیکون خود دکمه تم رو عوض کن (اگه داری)
        if hasattr(self, "theme_toggle_btn"):
            if ctk.get_appearance_mode() == "Dark":
                img = self.sun_image
            else:
                img = self.moon_image
            if img is not None:
                self.theme_toggle_btn.configure(image=img)

        # عکس دکمه چشم رو هم به‌روز کن (چون رنگ آیکون چشم با تم فرق داره)
        if hasattr(self, "toggle_visibility_btn"):
            self._update_eye_image()

# ============================================================
# 🧹 پاک کردن پنجره قبل از رفتن به صفحه جدید
# ============================================================
    def clear_window(self):
        """🧹 پاک کردن همه‌ی ویجت‌های پنجره (قبل از رفتن به صفحه جدید)"""

        # winfo_children = لیست همه‌ی ویجت‌های داخل پنجره
        # destroy = نابود کردن (حذف کامل)
        for widget in self.root.winfo_children():
            widget.destroy()

# ============================================================
# 🔐 صفحه ورود و ثبت‌نام (Login + Register)
# ============================================================
    def show_login_page(self):

        """
        🔐 نمایش صفحه‌ی ورود و ثبت‌نام
        این صفحه دو بخش داره: ورود (login) و ثبت‌نام (register)
        """
        # open page
        self.clear_window()# پاک کردن صفحه قبلی

        # font
        lale_font = ("Lalezar", 27, "bold")# عنوان بزرگ
        lale_font2 = ("Lalezar", 21, "bold")# عنوان متوسط
        vazir = ("Vazirmatn", 10)# متن خطاها (کوچک)
        beh = ("BehdadFont", 14, "normal")
        vaz = ("Vazirmatn", 13)# متن داخل ورودی‌ها
        btn_font = ("Lalezar", 20)# متن دکمه‌ها
        # Frame اصلی: کل صفحه رو می‌پوشونه
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=0,
            width=400,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)
        # frame1: کارت وسط صفحه که محتوا توشه
        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=10,
            border_color=("#E2E6EA", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=25, pady=15, fill="y")
        # عنوان اصلی «زمردکارت»
        self.titel_label = ctk.CTkLabel(
            master=self.frame1,
            text="زمردکارت",
            font=lale_font,
            text_color=("#3CC412", "#53FC18"),
        )
        self.titel_label.pack(side=ctk.TOP, pady=10, padx=0)
        # ============================================================
        # 🔑 بخش ورود (Login) - frame2
        # ============================================================
        self.frame2 = ctk.CTkFrame(
            master=self.frame1,
            fg_color=("#D6DADD", "#222222"),
            corner_radius=10,
            border_color=("#D6DADD", "#222222"),
            height=100,
            width=200,
            border_width=3,
        )
        self.frame2.pack(pady=(5, 10), padx=20, expand=True)
        # عنوان «ورود»
        self.login_label = ctk.CTkLabel(
            master=self.frame2,
            text="ورود",
            font=lale_font2,
            text_color=("#3CC412", "#53FC18"),
        )
        self.login_label.pack(side=ctk.TOP, pady=5, padx=0)
        # --- ورودی نام کاربری (ورود) ---
        self.login_username_entry = ctk.CTkEntry(
            master=self.frame2,
            fg_color=("#FAFAFA", "#333333"),
            placeholder_text="User name:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            corner_radius=10,
            width=280,
            height=40,
            font=vaz,
            text_color=("#000000", "#FFFFFF"),
            border_color="#2E7D32",
            border_width=2,
        )
        self.login_username_entry.pack(side=ctk.TOP, pady=(0), padx=20)
        # هر بار کلید رها شد، اعتبارسنجی کن (فوری بازخورد بده)
        self.login_username_entry.bind("<KeyRelease>", self.tayid_username_login)

        # لیبل خطای نام کاربری (اگه خطا داشت، اینجا نمایش داده می‌شه)
        self.username_login_error_label = ctk.CTkLabel(
            self.frame2,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            fg_color=("#D6DADD", "#222222"),
            width=15,
            padx=70,
            justify="left",
        )
        self.username_login_error_label.pack(pady=2, anchor="center", padx=0)
        # --- ورودی رمز عبور (ورود) ---
        self.login_password_entry = ctk.CTkEntry(
            master=self.frame2,
            fg_color=("#FAFAFA", "#333333"),
            placeholder_text="Password:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            corner_radius=10,
            width=280,
            height=40,
            font=vaz,
            text_color=("#000000", "#FFFFFF"),
            border_color="#2E7D32",
            border_width=2,
            show="●",# 🔒 رمز مخفی
        )
        self.login_password_entry.pack(pady=(10), padx=(20))
        self.login_password_entry.bind("<KeyRelease>", self.tayid_password_login)

        # لیبل خطای رمز عبور (ورود)
        self.password_login_error_label = ctk.CTkLabel(
            self.frame2,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            fg_color=("#D6DADD", "#222222"),
            width=15,
            padx=70,
            justify="left",
        )
        self.password_login_error_label.pack(pady=2, anchor="center", padx=0)

        # 📝 بخش ثبت‌نام (Register) - frame3
        self.frame3 = ctk.CTkFrame(
            master=self.frame1,
            fg_color=("#D6DADD", "#222222"),
            corner_radius=10,
            border_color=("#D6DADD", "#222222"),
            height=100,
            width=200,
            border_width=3,
        )
        self.frame3.pack(pady=(5, 20), padx=20, expand=True)

        self.sign_up_label = ctk.CTkLabel(
            master=self.frame3,
            text="ثبت نام",
            font=lale_font2,
            text_color=("#3CC412", "#53FC18"),
        )
        self.sign_up_label.pack(side=ctk.TOP, pady=5, padx=0)
        
        # --- ورودی نام کاربری (ثبت‌نام) ---
        self.register_username_entry = ctk.CTkEntry(
            master=self.frame3,
            fg_color=("#FAFAFA", "#333333"),
            placeholder_text="User name:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            corner_radius=10,
            width=280,
            height=40,
            font=vaz,
            text_color=("#000000", "#FFFFFF"),
            border_color="#2E7D32",
            border_width=2,
        )
        self.register_username_entry.pack(side=ctk.TOP, pady=(0, 10), padx=20)
        self.register_username_entry.bind("<KeyRelease>", self.tayid_username_register)
        self.username_register_error_label = ctk.CTkLabel(
            self.frame3,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            fg_color=("#D6DADD", "#222222"),
            width=15,
            padx=70,
            justify="left",
        )
        self.username_register_error_label.pack(pady=2, anchor="center", padx=0)
        # --- ورودی رمز عبور (ثبت‌نام) ---
        self.register_password_entry = ctk.CTkEntry(
            master=self.frame3,
            fg_color=("#FAFAFA", "#333333"),
            placeholder_text="Password:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            corner_radius=10,
            width=280,
            height=40,
            font=vaz,
            text_color=("#000000", "#FFFFFF"),
            border_color="#2E7D32",
            border_width=2,
            show="●",# 🔒 رمز مخفی
        )
        self.register_password_entry.pack(pady=(10), padx=(20))
        self.register_password_entry.bind("<KeyRelease>", self.tayid_password_register)
        self.password_register_error_label = ctk.CTkLabel(
            self.frame3,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            fg_color=("#D6DADD", "#222222"),
            width=15,
            padx=70,
            justify="left",
        )
        self.password_register_error_label.pack(pady=2, anchor="center", padx=0)
        # ============================================================
        # 🔘 دکمه‌ها
        # ============================================================

        # دکمه «ورود»
        self.login_btn = ctk.CTkButton(
            master=self.frame2,
            font=btn_font,
            text_color="#000000",
            height=40,
            width=280,
            text="ورود",
            border_width=2,
            border_color="#000000",
            corner_radius=10,
            fg_color=("#3CC412", "#53FC18"),
            hover_color=("#36B010", "#3CC412"),
            command=self.click_login,
        )
        self.login_btn.pack(pady=(10), padx=20)
        # دکمه «ثبت نام» 
        self.register_btn = ctk.CTkButton(
            master=self.frame3,
            font=btn_font,
            text_color="#000000",
            height=40,
            width=280,
            text="ثبت نام",
            border_width=2,
            border_color="#000000",
            corner_radius=10,
            fg_color=("#3CC412", "#53FC18"),
            hover_color=("#36B010", "#3CC412"),
            command=self.click_register,
        )
        self.register_btn.pack(pady=(10), padx=20)

        # --- دکمه قوانین (📃 / ✅) ---
        # اگه قوانین پذیرفته شده: ✅ و رنگ سبز
        # اگه نه: 📃 و رنگ عادی
        self.button_qavanin = ctk.CTkButton(
            self.frame3,
            text="✅" if self.qavanin_tayid else "📃",
            font=("Lalezar", 16, "bold"),
            width=5,
            fg_color="transparent", # پس‌زمینه شفاف
            border_width=0,
            border_color="#53FC18",
            text_color=(
                ("#36B010", "#53FC18") if self.qavanin_tayid else ("#000000", "#FFFFFF")
            ),
            hover_color="#222222",
            command=self.show_qavanin,
        )
        self.button_qavanin.place(x=12, y=180)
        # افکت‌های هاور روی دکمه قوانین (تغییر رنگ موقع ماوس)
        if not self.qavanin_tayid:
            self.button_qavanin.bind(
                "<Button-1>",# کلیک
                lambda e: self.button_qavanin.configure(
                    text_color=("#50CA2A", "#53FC18")
                ),
            )
            self.button_qavanin.bind(
                "<Enter>",# ماوس وارد شد
                lambda e: self.button_qavanin.configure(
                    text_color=("#50CA2A", "#53FC18")
                ),
            )
            self.button_qavanin.bind(
                "<Leave>",# ماوس خارج شد → رنگ به حالت اول
                lambda e: self.button_qavanin.configure(
                    text_color=("#000000", "#FFFFFF")
                ),
            )
        else:
            self.button_qavanin.bind(
                "<Button-1>",# کلیک → سبز
                lambda e: self.button_qavanin.configure(
                    text_color=("#50CA2A", "#53FC18")
                ),
            )
            self.button_qavanin.bind(
                "<Enter>",# ماوس وارد شد → سبز
                lambda e: self.button_qavanin.configure(
                    text_color=("#50CA2A", "#53FC18")
                ),
            )
            self.button_qavanin.bind(
                "<Leave>",# ماوس خارج شد → بازم سبز (چون پذیرفته شده)
                lambda e: self.button_qavanin.configure(
                    text_color=("#50CA2A", "#53FC18")
                ),
            )


# ============================================================
# ✅ اعتبارسنجی نام کاربری (صفحه ورود)
# ============================================================
    def tayid_username_login(self, event=None):
        """
        بررسی می‌کنه نام کاربری وارد شده معتبر باشه.
        قوانین:
        ✅ خالی نباشه
        ✅ فاصله نداشته باشه
        ✅ بین ۳ تا ۲۰ کاراکتر باشه
        ✅ با حرف انگلیسی شروع بشه
        ✅ فقط حروف، اعداد و _ داشته باشه
        خروجی: True = درسته، False = ایراد داره
        """

        # گرفتن متن وارد شده از ورودی
        username = self.login_username_entry.get()
        # --- قانون ۱: خالی نباشه ---
        if username == "": 
            self.username_login_error_label.configure(
                text="لطفا نام کاربری  را وارد کنید"
            )
            self.login_username_entry.configure(border_color=("#FF1744", "#FF1744"))# قرمز
            self.username_login_error_label.update()
            return False
        # --- قانون ۲: فاصله نداشته باشه ---
        elif " " in username:
            self.username_login_error_label.configure(
                text="نام کاربری نمی‌تواند شامل فاصله باشد"
            )
            self.login_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_login_error_label.update()
            return False
        # --- قانون ۳: طول بین ۳ تا ۲۰ کاراکتر ---
        elif len(username) < 3 or len(username) > 20:
            self.username_login_error_label.configure(
                text="نام کاربری باید بین ۳ تا ۲۰ کاراکتر باشد"
            )
            self.login_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_login_error_label.update()
            return False
        # --- قانون ۴: الگوی Regex ---
        elif not fullmatch(r"^[A-Za-z][A-Za-z0-9_]*$", username):
            self.username_login_error_label.configure(
                text="فقط حروف انگلیسی، اعداد و زیرخط مجاز است"
            )
            self.login_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_login_error_label.update()
            return False
        # --- همه‌ی قوانین رد شدن → معتبره ✅ ---
        else:
            self.username_login_error_label.configure(text="")# خطا رو پاک کن
            self.login_username_entry.configure(border_color=("#3DC515", "#53FC18"))
            self.username_login_error_label.update() 
            return True
# ============================================================
# 🔒 اعتبارسنجی رمز عبور (ورود)
# ============================================================
    def tayid_password_login(self, event=None):
        """
        🔒 اعتبارسنجی رمز عبور در صفحه‌ی ورود.
        قوانین:
        ✅ خالی نباشه
        ✅ فقط حروف انگلیسی، اعداد و کاراکترهای خاص (!@#$%...)
        ✅ حداقل ۸ کاراکتر
        ✅ حداقل یک حرف کوچک (a-z)
        ✅ حداقل یک حرف بزرگ (A-Z)
        ✅ حداقل یک عدد (0-9)
        ✅ حداقل یک کاراکتر خاص
        ❌ فاصله نداشته باشه
        خروجی: True = معتبر، False = ایراد داره
        """


        password = self.login_password_entry.get()

        # --- قانون ۱: خالی نباشه ---
        if password == "":
            self.password_login_error_label.configure(text="لطفا رمز عبور را وارد کنید")
            self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.password_login_error_label.update()
            return False

        # --- قانون ۲: فقط کاراکترهای مجاز ---
        elif not fullmatch(r"^[A-Za-z0-9!@#$%^&*(),.?\":{}|<>]+$", password):
            self.password_login_error_label.configure(
                text="فقط حروف انگلیسی، اعداد و کاراکترهای خاص مجاز است"
            )
            self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.password_login_error_label.update()
            return False
        # --- از اینجا به بعد: کاراکترها مجاز هستن، حالا قوانین محتوا رو چک کن ---
        else:
            # --- قانون ۳: حداقل ۸ کاراکتر ---
            if len(password) < 8:
                self.password_login_error_label.configure(
                    text="رمز عبور باید حداقل ۸ کاراکتر داشته باشد."
                )
                self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
                self.password_login_error_label.update()
                return False
            # --- قانون ۴: حداقل یک حرف کوچک (a-z) ---
            elif not search(r"[a-z]", password):
                self.password_login_error_label.configure(
                    text="رمز عبور باید حداقل شامل یک حرف کوچک باشد."
                )
                self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
                self.password_login_error_label.update()
                return False
            # --- قانون ۵: حداقل یک حرف بزرگ (A-Z) ---
            elif not search(r"[A-Z]", password):
                self.password_login_error_label.configure(
                    text=" رمز عبور باید حداقل شامل یک حرف بزرگ باشد."
                )
                self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
                self.password_login_error_label.update()
                return False
            # --- قانون ۶: حداقل یک عدد (0-9) ---
            elif not search(r"[0-9]", password):
                self.password_login_error_label.configure(
                    text="رمز عبور باید حاوی اعداد باشد"
                )
                self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
                self.password_login_error_label.update()
                return False
            # --- قانون ۷: حداقل یک کاراکتر خاص ---
            elif not search(r"[!@#$%^&*(),.?\":{}|<>]", password):
                self.password_login_error_label.configure(
                    text="رمز عبور باید حداقل شامل یک کاراکتر چت خاص باشد."
                )
                self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
                self.password_login_error_label.update()
                return False
            # --- قانون ۸: فاصله نداشته باشه ---
            elif " " in password:
                self.password_login_error_label.configure(
                    text="رمز عبور نمی‌تواند شامل فاصله باشد."
                )
                self.login_password_entry.configure(border_color=("#FF1744", "#FF1744"))
                self.password_login_error_label.update()
                return False
            # --- همه‌ی قوانین رد شدن → معتبر ✅ ---
            else:
                self.password_login_error_label.configure(text="")
                self.login_password_entry.configure(border_color=("#3DC515", "#53FC18"))
                self.password_login_error_label.update()
                return True

# ============================================================
# 🔑 دکمه ورود: چک اعتبار + اتصال به دیتابیس
# ============================================================
    def click_login(self):
        """
        🔑 وقتی کاربر دکمه «ورود» رو می‌زنه این تابع اجرا می‌شه
        مراحل:
        ۱. اعتبارسنجی نام کاربری و رمز
        ۲. چک کردن اطلاعات با دیتابیس (login_user)
        ۳. اگه درست بود → صفحه اصلی
        ۴. اگه غلط بود → پیام خطا + پاک کردن ورودی‌ها
        """

        # font
        vazir = ("Vazirmatn", 15)
        # --- مرحله ۱: اعتبارسنجی هر دو فیلد ---
        pass_tayid = self.tayid_password_login()
        user_tayid = self.tayid_username_login()
        # --- مرحله ۲: اگه هر دو معتبر بودن، برو دیتابیس رو چک کن ---
        if pass_tayid and user_tayid:
            username = self.login_username_entry.get()
            password = self.login_password_entry.get()

            # login_user از Wallet_data میاد
            # اگه درست باشه: success=True و uid (شناسه کاربر)
            # اگه غلط باشه: success=False و پیام خطا
            success, msg, uid = login_user(username, password)
            if success:
                # --- ورود موفق ---
                self.current_user_id = uid # ذخیره شناسه برای استفاده‌های بعدی
                self.current_username = username # ذخیره نام (برای نمایش در هدر)
                self.show_main_page() # برو به صفحه اصلی
            else:
                # --- ورود ناموفق: پیام خطا ---


                # ⚠️ نکته: به دلایل امنیتی نمی‌گیم «رمز غلطه» یا «کاربر نیست»
                #    فقط می‌گیم «یکیشون اشتباهه» تا کسی نتونه کاربران رو حدس بزنه
                CTkMessagebox(
                    master=self.frame1,
                    title="خطا",
                    message="نام کاربری یا رمز اشتباه است",
                    icon="cancel",
                    option_1="باشه",
                    fg_color=("#D6DADD", "#181818"),
                    bg_color=("#E2E6EA", "#0A0A0A"),
                    button_color=("#F44336", "#D32F2F"),# قرمز
                    button_hover_color="#B71C1C",
                    cancel_button_color="#444444",
                    corner_radius=15,
                    width=380,
                    height=200,
                    text_color=("#000000", "#FFFFFF"),
                    title_color=("#3CC412", "#53FC18"),
                    font=vazir,
                )
                # --- پاک کردن ورودی‌ها برای تلاش دوباره ---
                # delete(0, "end") = از کاراکتر ۰ تا آخر پاک کن
                self.login_password_entry.delete(0, "end")
                self.login_username_entry.delete(0, "end")
                # برگردوندن رنگ حاشیه به حالت عادی (سبز تیره)
                self.login_password_entry.configure(border_color="#2E7D32")
                self.login_username_entry.configure(border_color="#2E7D32")
        else:
            pass
# ============================================================
# ✅ اعتبارسنجی نام کاربری (صفحه ثبتنام)
# ============================================================
    def tayid_username_register(self, event=None):

        """
        📝 اعتبارسنجی نام کاربری در صفحه‌ی ثبت‌نام
        مثل نسخه‌ی ورود، ولی **یک قانون اضافه** داره:
        ✅ چک می‌کنه نام کاربری قبلاً تو دیتابیس ثبت نشده باشه
        """
        username = self.register_username_entry.get()
        # --- قانون ۱: خالی نباشه ---
        if username == "":
            self.username_register_error_label.configure(
                text="لطفا نام کاربری  را وارد کنید"
            )
            self.register_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_register_error_label.update()
            return False
        # --- قانون ۲: فاصله نداشته باشه ---
        elif " " in username:
            self.username_register_error_label.configure(
                text="نام کاربری نمی‌تواند شامل فاصله باشد"
            )
            self.register_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_register_error_label.update()
            return False
        # --- قانون ۳: بین ۳ تا ۲۰ کاراکتر ---
        elif len(username) < 3 or len(username) > 20:
            self.username_register_error_label.configure(
                text="نام کاربری باید بین ۳ تا ۲۰ کاراکتر باشد"
            )
            self.register_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_register_error_label.update()
            return False
        # --- قانون ۴: الگوی Regex ---
        elif not fullmatch(r"^[A-Za-z][A-Za-z0-9_]*$", username):
            self.username_register_error_label.configure(
                text="فقط حروف انگلیسی، اعداد و زیرخط مجاز است "
            )
            self.register_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.username_register_error_label.update()
            return False
        # --- قانون ۵ (مخصوص ثبت‌نام): تکراری نباشه ---
        # is_username_exists از Wallet_data میاد و دیتابیس رو چک می‌کنه
        elif is_username_exists(username):
            self.username_register_error_label.configure(
                text="این نام کاربری قبلاً ثبت شده است"
            )
            self.register_username_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        # --- همه‌ی قوانین رد شدن → معتبر ✅ ---
        else:
            self.username_register_error_label.configure(text="")
            self.register_username_entry.configure(border_color=("#3DC515", "#53FC18"))
            self.username_register_error_label.update()
            return True
# ============================================================
# 🔒 اعتبارسنجی رمز عبور (ثبت‌نام)
# ============================================================
    def tayid_password_register(self, event=None):
        """
        🔒 اعتبارسنجی رمز عبور در ثبت‌نام
        مثل نسخه‌ی ورود، ولی **یک قانون اضافه**:
        ❌ نباید ۳ بار پشت سر هم یه کاراکتر تکرار بشه
            (مثل «aaa» یا «111») → پسورد ضعیفه
        """

        password = self.register_password_entry.get()
        # --- قانون ۱: خالی نباشه ---
        if password == "":
            self.password_register_error_label.configure(
                text="لطفا رمز عبور را وارد کنید"
            )
            self.register_password_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.password_register_error_label.update()
            return False
        # --- قانون ۲: فقط کاراکترهای مجاز ---
        elif not fullmatch(r"^[A-Za-z0-9!@#$%^&*(),.?\":{}|<>]+$", password):
            self.password_register_error_label.configure(
                text="فقط حروف انگلیسی، اعداد و کاراکترهای خاص مجاز است"
            )
            self.register_password_entry.configure(border_color=("#FF1744", "#FF1744"))
            self.password_register_error_label.update()
            return False
         # --- از اینجا: کاراکترها مجازن، حالا محتوا رو چک کن ---
        else:
            # --- قانون ۳: حداقل ۸ کاراکتر ---
            if len(password) < 8:
                self.password_register_error_label.configure(
                    text="رمز عبور باید حداقل ۸ کاراکتر داشته باشد."
                )
                self.register_password_entry.configure(
                    border_color=("#FF1744", "#FF1744")
                )
                self.password_register_error_label.update()
                return False
            # --- قانون ۴ (مخصوص ثبت‌نام): بدون کاراکتر تکراری ۳باره ---
            elif search(r"(.)\1{2,}", password):
                self.password_register_error_label.configure(
                    text="رمز نباید حروف تکراری داشته باشد"
                )
                self.register_password_entry.configure(
                    border_color=("#FF1744", "#FF1744")
                )
                return False
            # --- قانون ۵: حداقل یک حرف کوچک (a-z) ---
            elif not search(r"[a-z]", password):
                self.password_register_error_label.configure(
                    text="رمز عبور باید حداقل شامل یک حرف کوچک باشد."
                )
                self.register_password_entry.configure(
                    border_color=("#FF1744", "#FF1744")
                )
                self.password_register_error_label.update()
                return False
            # --- قانون ۶: حداقل یک حرف بزرگ (A-Z) ---
            elif not search(r"[A-Z]", password):
                self.password_register_error_label.configure(
                    text=" رمز عبور باید حداقل شامل یک حرف بزرگ باشد."
                )
                self.register_password_entry.configure(
                    border_color=("#FF1744", "#FF1744")
                )
                self.password_register_error_label.update()
                return False
            # --- قانون ۷: حداقل یک عدد (0-9) ---
            elif not search(r"[0-9]", password):
                self.password_register_error_label.configure(
                    text="رمز عبور باید حاوی اعداد باشد"
                )
                self.register_password_entry.configure(border_color="#FF1744")
                self.password_register_error_label.update()
                return False
            # --- قانون ۸: حداقل یک کاراکتر خاص ---
            elif not search(r"[!@#$%^&*(),.?\":{}|<>]", password):
                self.password_register_error_label.configure(
                    text="رمز عبور باید حداقل شامل یک کاراکتر چت خاص باشد."
                )
                self.register_password_entry.configure(
                    border_color=("#FF1744", "#FF1744")
                )
                self.password_register_error_label.update()
                return False
            # --- قانون ۹: فاصله نداشته باشه ---
            elif " " in password:
                self.password_register_error_label.configure(
                    text="رمز عبور نمی‌تواند شامل فاصله باشد."
                )
                self.register_password_entry.configure(
                    border_color=("#FF1744", "#FF1744")
                )
                self.password_register_error_label.update()
                return False
            # --- معتبر ✅ ---
            else:
                self.password_register_error_label.configure(text="")
                self.register_password_entry.configure(
                    border_color=("#3DC515", "#53FC18")
                )
                self.password_register_error_label.update()
                return True

# ============================================================
# 📝 دکمه ثبت‌نام: چک قوانین + اعتبارسنجی + ذخیره در دیتابیس
# ============================================================
    def click_register(self):
        """
        📝 وقتی کاربر دکمه «ثبت نام» رو می‌زنه این تابع اجرا می‌شه
        مراحل:
        ۱. اعتبارسنجی نام کاربری و رمز
        ۲. چک کردن پذیرش قوانین
        ۳. ذخیره در دیتابیس (register_user)
        ۴. نمایش پیام موفقیت یا خطا
        """
        # font
        vazir = ("Vazirmatn", 15)

        # try/except: اگه هرجای این تابع خطای غیرمنتظره داد،
        # برنامه نترکه و فقط پیام «خطای سیستمی» نشون بده
        try:
            # --- مرحله ۱: اعتبارسنجی فیلدها ---
            user_ok = self.tayid_username_register()
            pass_ok = self.tayid_password_register()

            # --- مرحله ۲: چک پذیرش قوانین ---
            # اگه کاربر هنوز قوانین رو قبول نکرده، ثبت‌نام نکن
            # (حتی اگه فیلدها معتبر باشن)
            if not self.qavanin_tayid:
                CTkMessagebox(
                    title="خطا",
                    message="برای ثبت‌نام، ابتدا باید قوانین و مقررات را مطالعه کرده و آن را تأیید کنید.",
                    icon="cancel",
                    option_1="باشه",
                    fg_color=("#D6DADD", "#181818"),
                    bg_color=("#E2E6EA", "#0A0A0A"),
                    button_color=("#F44336", "#D32F2F"),
                    button_hover_color="#B71C1C",
                    corner_radius=15,
                    width=400,
                    height=220,
                    text_color=("#000000", "#FFFFFF"),
                    title_color=("#3CC412", "#53FC18"),
                    font=vazir,
                )
                return # ← از تابع خارج شو، دیگه ادامه نده
            
            # --- مرحله ۳: اگه هر دو فیلد معتبر بودن، برو دیتابیس ---
            if user_ok and pass_ok:
                username = self.register_username_entry.get()
                password = self.register_password_entry.get()

                # register_user از Wallet_data میاد
                # خروجی: success (موفق/ناموفق), msg (پیام), uid (شناسه)
                success, msg, uid = register_user(username, password)
                if success:
                    # ================================================
                    # ✅ ثبت‌نام موفق
                    # ================================================
                    CTkMessagebox(
                        master=self.frame1,
                        title="موفقیت",
                        message="ثبت نام شما با موفقیت انجام شد.",
                        icon="check",
                        option_1="باشه",
                        fg_color=("#D6DADD", "#181818"),
                        bg_color=("#E2E6EA", "#0A0A0A"),
                        button_color=("#50CA2A", "#53FC18"),
                        button_hover_color=("#36B010", "#3CC412"),
                        corner_radius=15,
                        width=380,
                        height=200,
                        text_color=("#000000", "#FFFFFF"),
                        title_color=("#3CC412", "#53FC18"),
                        font=vazir,
                    )
                    # --- پاک کردن فیلدهای ثبت‌نام ---
                    self.register_username_entry.delete(0, "end")
                    self.register_password_entry.delete(0, "end")
                    # --- 🎁 تجربه کاربری خوب (UX): نام کاربری رو خودکار بذار تو صفحه ورود ---
                    # تا کاربر مجبور نباشه دوباره تایپش کنه
                    self.login_username_entry.delete(0, "end")
                    self.login_username_entry.insert(0, username)
                    self.login_username_entry.configure(
                        border_color=("#3DC515", "#53FC18") # حاشیه سبز = معتبر
                    )
                    self.qavanin_tayid = False  # ← ✅ ریست پذیرش قوانین برای کاربر بعدی
                else:
                    # ================================================
                    # ❌ ثبت‌نام ناموفق (احتمالاً نام کاربری تکراری)
                    # ================================================
                    CTkMessagebox(
                        master=self.frame1,
                        title="خطا",
                        message="این نام کاربری قبلاً ثبت شده است",
                        icon="cancel",
                        option_1="باشه",
                        fg_color=("#D6DADD", "#181818"),
                        bg_color=("#E2E6EA", "#0A0A0A"),
                        button_color=("#F44336", "#D32F2F"),
                        button_hover_color="#B71C1C",
                        corner_radius=15,
                        width=380,
                        height=200,
                        text_color=("#000000", "#FFFFFF"),
                        title_color=("#3CC412", "#53FC18"),
                        font=vazir,
                    )
                    # پاک کردن فیلدها برای تلاش دوباره
                    self.register_username_entry.delete(0, "end")
                    self.register_password_entry.delete(0, "end")
                    # برگردوندن رنگ حاشیه به حالت عادی
                    self.register_username_entry.configure(border_color="#2E7D32")
                    self.register_password_entry.configure(border_color="#2E7D32")

        # --- ⚠️ اگه خطای غیرمنتظره‌ای رخ داد (مثلاً دیتابیس خراب شد) ---
        except Exception as e:

            # خطا رو تو فایل error.txt ثبت کن (برای دیباگ بعدی)
            self.error(f"خطای در ثبت‌ نام: {str(e)}")
            # به کاربر پیام عمومی بده (جزئیات فنی رو نشون نده)
            CTkMessagebox(
                title="خطای سیستمی",
                message="مشکلی در سیستم پیش آمده. لطفاً بعداً تلاش کنید.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )
# ═══════════════════════════════════════════════════════════
# 📜 نمایش صفحه‌ی قوانین و مقررات (متن کامل ۱۲ ماده)
# ═══════════════════════════════════════════════════════════
    def show_qavanin(self):
        """
        📜 نمایش صفحه‌ی قوانین و مقررات
        کاربر متن رو می‌خونه و با دکمه «✅ خواندم و قبول کردم» برمی‌گرده به صفحه ورود
        (و مقدار qavanin_tayid رو True می‌کنه)
        """
        self.clear_window()
        # فونت‌ها
        lale = ("Lalezar", 26, "bold")
        vazir_font13 = ("Vazirmatn", 13)
        btn_font = ("Lalezar", 20)
        # Frame  →  frame1  →  scroll (قابل اسکرول) → card (محتوا)
        self.Frame = ctk.CTkFrame(
            master=self.root, fg_color=("#F5F7FA", "#0A0A0A"), corner_radius=0
        )
        self.Frame.pack(pady=10, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=10,
            border_color=("#E2E6EA", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=0, pady=15, fill="y")

        # ============================================================
        # ❌ دکمه بستن (ضربدر) - بالای گوشه
        # ============================================================
        self.close_btn = ctk.CTkButton(
            self.frame1,
            text="✕",
            font=("Arial", 20, "bold"),
            width=30,
            height=30,
            fg_color="transparent",
            text_color=("#222222", "#FFFFFF"),
            hover_color="#181818",
            corner_radius=20,
            command=self.show_login_page,
        )
        self.close_btn.place(x=335, y=5)
        # افکت هاور: موقع رفتن ماوس روی ✕، رنگش روشن‌تر شه
        self.close_btn.bind(
            "<Enter>", lambda e: self.close_btn.configure(text_color="#555555")
        )
        self.close_btn.bind(
            "<Leave>",
            lambda e: self.close_btn.configure(text_color=("#222222", "#ffffff")),
        )

        # 📌 عنوان صفحه
        self.title = ctk.CTkLabel(
            self.frame1,
            text="📜 قوانین و مقررات",
            font=lale,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.title.pack(pady=(30, 10))

        # 📜 ناحیه‌ی اسکرول‌پذیر (متن قوانین طولانیه، باید بشه اسکرول کرد)
        self.scroll = ctk.CTkScrollableFrame(
            self.frame1,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=15,
            width=340,
            height=400,
        )
        self.scroll.pack(expand=True, fill="both", padx=5, pady=20)

        # 📄 متن کامل قوانین (۱۲ ماده)
        terms_text = """
📌 قوانین جامع کیف پول زمردکارت
(ZomorrodCard)

ماده ۱ – تعاریف و کلیات▫️
۱-۱. کیف پول زمردکارت یک سرویس
 .ذخیره‌سازی و انتقال وجه دیجیتال
تحت قوانین جمهوری اسلامی ایران است
۱-۲. کاربر شخص حقیقی یا حقوقی است
که با ثبت‌نام در این سرویس،
.تمام مواد این قوانین را پذیرفته باشد
۱-۳.  زمردکارت مسئول نگهداری
.فنی و امنیت سرویس است

ماده ۲ – ثبت‌نام و احراز هویت▫️
۲-۱. کاربر مسئول صحت اطلاعات
.وارد شده در مرحله ثبت‌نام است
۲-۲. ،نام کاربری باید منحصر به فرد
و شامل حروف انگلیسی (A-Z, a-z)
.اعداد (0-9) و زیرخط (_) باشد
۲-۳. طول نام کاربری حداقل ۳ و
. حداکثر ۲۰ کاراکتر و اولین کاراکتر حرف باشد
۲-۴. رمز عبور حداقل ۸ کاراکتر،
شامل حروف بزرگ، کوچک، اعداد
.و کاراکترهای خاص (!@#$%^&*) باشد
۲-۵. .هر کاربر فقط مجاز به یک حساب است
.حساب‌های تکراری مسدود می‌شوند

ماده ۳ – حریم خصوصی و حفاظت داده▫️
۳-۱. اطلاعات شخصی نزد ما محفوظ است
و به اشخاص ثالث داده نمی‌شود
.مگر به حکم مرجع قضایی
۳-۲. رمزها با SHA-256 هش می‌شوند
.و حتی کارکنان به رمز اصلی دسترسی ندارند
۳-۳. شماره شبا و CVV با رمزنگاری
.پیشرفته در دیتابیس ذخیره می‌گردند
۳-۴. آدرس IP و لاگ فعالیت‌ها
.برای اهداف امنیتی ذخیره می‌شود
۳-۵. کاربر می‌تواند درخواست حذف
اطلاعات خود را بدهد (به جز تراکنش‌های مالی
.(که ۱۰ سال باید نگهداری شوند

ماده ۴ – امنیت حساب کاربری▫️
۴-۱. .کاربر مسئول حفظ محرمانگی رمز خود است
۴-۲. در صورت فراموشی رمز، قابل بازیابی نیست
.(به دلیل هش بودن رمز)
۴-۳. ،در صورت نفوذ یا فعالیت غیرمجاز
.حساب بلافاصله مسدود می‌شود
۴-۴. رمزهای ضعیف (مثل 12345678)
.در اولویت مسدودیت قرار دارند

ماده ۵ – تراکنش‌های مالی▫️
۵-۱. همه تراکنش‌ها در سرورهای امن ثبت می‌شوند
.و دارای کد رهگیری یکتا هستند
۵-۲. تراکنش‌ها غیرقابل بازگشت هستند
مگر در صورت خطای فنی سیستم
.که توسط پشتیبانی تأیید شود
۵-۳. حداقل مبلغ تراکنش ۵۰ دلار
.و حداکثر مبلغ ۵۰,۰۰۰,۰۰۰ دلار است
۵-۴. قبل از انتقال، صحت شماره شبا گیرنده
.بر عهده کاربر است
۵-۵. هیچ کارمزدی دریافت نمی‌شود
.(تا زمان اعلام تغییرات جدید)

ماده ۶ – محدودیت‌ها و تخلفات▫️
۶-۱. ،هرگونه نفوذ، استخراج اطلاعات
دزدی یا تراکنش‌های جعلی و تقلبی
.پیگرد قانونی دارد
۶-۲. استفاده از شماره شباهای جعلی،
نامعتبر یا متعلق به دیگران بدون اجازه ممنوع
۶-۳. در صورت تخلف، حساب بدون اخطار حذف
.و موجودی آن ضبط می‌شود

ماده ۷ – مسئولیت‌ها و سلب مسئولیت▫️
۷-۱.  زمردکارت مسئولیتی در قبال
.ضرر ناشی از افشای رمز توسط کاربر ندارد
۷-۲. در صورت بروز مشکل فنی (قطع سرور،
،(حمله سایبری، آتش‌سوزی در مرکز داده
.حداکثر ظرف ۴۸ ساعت رفع می‌شود
۷-۳. مسئولیتی در قبال تأخیر در پردازش
به دلیل مشکل اینترنت کاربر
.یا بانک مقصد نداریم
۷-۴. کاربر با پذیرش این قوانین،
از هرگونه ادعای خسارت مالی یا معنوی
.علیه زمردکارت صرف نظر می‌کند

ماده ۸ – تغییر قوانین و به‌روزرسانی‌ها▫️
۸-۱.  زمردکارت حق دارد هر زمان
.این قوانین را بدون اطلاع قبلی به‌روزرسانی کند
۸-۲. ادامه استفاده از سرویس پس از به‌روزرسانی
.به معنی پذیرش کامل تغییرات است
۸-۳. تاریخ آخرین بازنگری در انتهای صفحه درج می‌شود
.و کاربران موظف به بررسی دوره‌ای هستند

ماده ۹ – تعلیق، بستن و حذف حساب▫️
۹-۱. ،اگر کاربر بیش از ۲ سال فعالیت نداشته باشد
درمی‌آید (Sleep) حساب به حالت غیرفعال
۹-۲. کاربر می‌تواند درخواست حذف حساب
.را به پشتیبانی ارسال کند
۹-۳. پس از حذف، همه اطلاعات (به جز تراکنش‌های مالی
.که برای ممیزی ۱۰ سال نگهداری می‌شود) پاک می‌گردد
۹-۴.  ،زمردکارت حق دارد بدون ذکر دلیل
.حساب هر کاربر را لغو کند

ماده ۱۰ – قوانین حاکم و حل اختلاف▫️
۱۰-۱. .مرجع حل اختلاف، دادگاه‌های شهر تهران است
۱۰-۲. .قوانین جمهوری اسلامی ایران بر این قرارداد حاکم است
۱۰-۳. استفاده از این سرویس به معنی
.اقامت دعوی در مراجع قضایی ایران است

ماده ۱۱ – پشتیبانی و ارتباط با ما▫️
ایمیل: support@zomorrod.com
تلفن: ۰۹۹۲۴۹۹۷۶۱۹ (ساعت ۹ تا ۱۷ روزهای غیرتعطیل)
تلگرام: @zomorrod_support

ماده ۱۲ – پذیرش و امضا▫️
«با کلیک روی دکمه «✅ خواندم و قبول کردم
کاربر تأیید می‌کند که تمام مواد فوق را
.مطالعه و درک کرده و بدون قید و شرط می‌پذیرد

---
تاریخ آخرین بازنگری: ۱۴۰۴/۰۲/۱۵
نسخه: ۱.۱
تأیید شده توسط: تیم حقوقی زمردکارت

"""
        # کارت داخل ناحیه اسکرول (پس‌زمینه‌ی متن)
        self.card = ctk.CTkFrame(
            self.scroll, fg_color=("#D6DADD", "#222222"), corner_radius=10
        )
        self.card.pack(fill="both", padx=5, pady=10, expand=True)
        # نمایش متن قوانین
        self.text_label = ctk.CTkLabel(
            self.card,
            text=terms_text,
            font=vazir_font13,
            text_color=("#000000", "#CCCCCC"),
            wraplength=360,
            justify="right",
        )
        self.text_label.pack(padx=0, pady=20)

        # ✅ دکمه «خواندم و قبول کردم»
        #   → qavanin_tayid رو True می‌کنه
        #   → برمی‌گرده به صفحه ورود
        self.accept_btn = ctk.CTkButton(
            self.card,
            text="✅ خواندم و قبول کردم",
            font=btn_font,
            text_color="#000000",
            height=40,
            width=260,
            border_width=2,
            border_color="#000000",
            corner_radius=10,
            fg_color=("#50CA2A", "#53FC18"),
            hover_color=("#36B010", "#3CC412"),
            command=self.accept_terms_and_back,
        )
        self.accept_btn.pack(pady=(0, 20), padx=10)

    # ═══════════════════════════════════════════════════════════
    # ✅ پذیرش قوانین و بازگشت به صفحه ورود
    # ═══════════════════════════════════════════════════════════
    def accept_terms_and_back(self):
        """پرچم پذیرش قوانین رو True می‌کنه و برمی‌گرده به صفحه ورود"""
        self.qavanin_tayid = True
        self.show_login_page()

    # ═══════════════════════════════════════════════════════════
    # 👁 تغییر وضعیت نمایش اطلاعات کارت (مخفی ↔ پیدا)
    # ═══════════════════════════════════════════════════════════
    def toggle_card_details(self):
        """برعکس کردن وضعیت مخفی/پیدا + به‌روزرسانی نمایش و آیکون چشم"""
        # not یعنی برعکسش کن: True→False، False→True
        self.card_details_hidden = not self.card_details_hidden
        # نمایش متن‌ها (شبا، CVV، تاریخ) رو به‌روز کن
        self.update_card_visibility()
        # آیکون دکمه چشم (باز/بسته) رو هم عوض کن
        self._update_eye_image()

    # ═══════════════════════════════════════════════════════════
    # 👁 به‌روزرسانی آیکون چشم (بر اساس وضعیت مخفی/پیدا و تم)
    # ═══════════════════════════════════════════════════════════
    def _update_eye_image(self):
        """
        آیکون دکمه چشم رو بر اساس دو چیز انتخاب می‌کنه:
        ۱. وضعیت: اطلاعات مخفیه یا پیدا؟
        ۲. تم فعلی: روشن یا تیره؟
        """

        # تم فعلی برنامه (Light یا Dark)
        current_theme = ctk.get_appearance_mode()
        if self.card_details_hidden:
            # مخفی → چشم باز
            img = (
                self.eye_open_light if current_theme == "Light" else self.eye_open_dark
            )
        else:
            # پیدا → چشم خط خورده
            img = (
                self.eye_closed_light
                if current_theme == "Light"
                else self.eye_closed_dark
            )
        # آیکون دکمه رو با تصویر انتخاب‌شده عوض کن
        if img is not None:
            self.toggle_visibility_btn.configure(image=img)
# ═══════════════════════════════════════════════════════════
# 🙈 نمایش یا مخفی کردن اطلاعات کارت (شبا، CVV، تاریخ، نام)
# ═══════════════════════════════════════════════════════════
    def update_card_visibility(self):

        """
        بر اساس پرچم card_details_hidden، اطلاعات کارت رو نشون می‌ده یا با ● می‌پوشونه
        (برای امنیت، وقتی کاربر تو جمع هست، اطلاعاتش لو نره)
        """
        if self.card_details_hidden:
            # 🔒 حالت مخفی: همه‌چیز با ● پوشیده می‌شه


            starred_name = "●" * len(self.original_card_name)# نام دارنده کارت: به تعداد حروفش ● بذار (طولش هم لو نره)
            self.card_name_label.configure(text=starred_name, font=("Vazirmatn", 8))

            iban = self.original_iban
            # ─── شماره شبا: ۴ رقم اول و ۴ رقم آخر نشون داده می‌شه، بقیه ● ───
            if len(iban) >= 8:
                masked_iban = iban[:4] + "●" * (len(iban) - 8) + iban[-4:]
            else:
                # اگه شبا کمتر از ۸ رقم بود، همه‌ش رو ● کن
                masked_iban = "●●●●●●●●●●●●●●●●●●●●"
            self.Shaba_display.configure(
                text=masked_iban, font=("Arial", 14)
            )  
            # CVV: به تعداد رقم‌هاش ● (تعداد رقم‌ها هم مهم نیست لو بره) 
            masked_cvv = "●" * len(self.original_cvv)
            self.cvv_label.configure(text=f"CVV: {masked_cvv}", font=("Vazirmatn", 10))

            # تاریخ انقضا: همیشه ثابت ●●/●● (چون قالبش معلومه)
            self.expiry_label.configure(text="●●/●●", font=("Arial", 10))

        else:
            # 👁 حالت پیدا: اطلاعات واقعی نشون داده می‌شه
            
            # نام واقعی دارنده کارت (فونت بزرگ‌تر چون حالا دیده می‌شه)
            self.card_name_label.configure(
                text=self.original_card_name, font=("Vazirmatn", 12)
            )
            # شماره شبای کامل (فونت بزرگ و پررنگ)
            self.Shaba_display.configure(
                text=self.original_iban, font=("Arial", 16, "bold")
            )
            # CVV واقعی
            self.cvv_label.configure(
                text=f"CVV: {self.original_cvv}", font=("Vazirmatn", 10)
            )
            # تاریخ انقضای واقعی
            self.expiry_label.configure(
                text=self.original_expiry, font=("Arial", 12, "bold")
            )
# ═══════════════════════════════════════════════════════════
# 🏠 صفحه اصلی: کارت بانکی، موجودی، و دکمه‌های عملیات
# ═══════════════════════════════════════════════════════════
    def show_main_page(self):
        """
        صفحه‌ی اصلی بعد از ورود موفق نمایش داده می‌شه.
        شامل: هدر (خروج/مدیریت/تم)، کارت بانکی، موجودی، و ۵ دکمه عملیات
        """

        # پاک کردن صفحه قبلی
        self.clear_window()

        # ─── فونت‌ها ───
        vazir = ("Vazirmatn", 12)
        vazir3 = ("Vazirmatn", 10)
        lale_font = ("Lalezar", 14, "bold")
        btn = ("Lalezar", 12, "bold")
        mod = ("Lalezar", 14, "bold")
        titel_font = ("Lalezar", 24, "bold")
        btn_font = ("Lalezar", 16)
        vazir14 = ("Vazirmatn", 14, "bold")


        # ============================================================
        # 📥 بخش ۱: خواندن اطلاعات کارت از دیتابیس
        # ============================================================
        # get_wallet_info ممکنه None برگردونه، or {} تضمین می‌کنه دیکشنری باشه
        wallet_info = (
            get_wallet_info(self.current_user_id) or {}
        )  

        # ─── شماره شبا ───
        # isinstance(..., str) = چک کن رشته باشه (شاید None باشه)
        # .strip() = فاصله‌های اضافی رو حذف کن
        # اگه خالی بود → مقدار پیش‌فرض بذار (تا برنامه خراب نشه)
        raw_iban = wallet_info.get("iban")
        self.original_iban = raw_iban.strip() if isinstance(raw_iban, str) else ""
        if not self.original_iban:
            self.original_iban = "XX●●●●●●●●●●●●●●●●●●123"

        # ─── CVV ───
        raw_cvv = wallet_info.get("cvv")
        self.original_cvv = raw_cvv.strip() if isinstance(raw_cvv, str) else ""
        if not self.original_cvv:
            self.original_cvv = "●●●"

        # ─── تاریخ انقضا ───
        raw_expiry = wallet_info.get("expiry_date")
        self.original_expiry = raw_expiry.strip() if isinstance(raw_expiry, str) else ""
        if not self.original_expiry:
            self.original_expiry = "MM/YY"

        # ─── نام دارنده کارت ───
        raw_card_name = wallet_info.get("card_name")
        self.original_card_name = (
            raw_card_name.strip() if isinstance(raw_card_name, str) else ""
        )
        if not self.original_card_name:
            self.original_card_name = "name"

        # ============================================================
        # 🗂 بخش ۲: ساختار فریم‌های اصلی
        # Frame → frame1 → (top_frame + card + frame_butten)
        # ============================================================
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=10,
            width=400,
            border_width=0,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)
        # ============================================================
        # 🔝 بخش ۳: هدر بالای صفحه (خروج / مدیریت / تم / نام کاربر)
        # ============================================================
        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=10,
            border_color=("#D6DADD", "#181818"),
            border_width=0,
        )
        self.frame1.pack(expand=True, padx=0, pady=15, fill="y")

        self.top_frame = ctk.CTkFrame(
            master=self.frame1, fg_color=("#D6DADD", "#181818"), corner_radius=10
        )
        self.top_frame.pack(pady=10, fill="x", side="top")

        # ─── دکمه خروج (سمت چپ) ───
        self.button_khoroje = ctk.CTkButton(
            master=self.top_frame,
            font=btn,
            text="خروج",
            width=40,
            height=40,
            fg_color="transparent",
            text_color=("#EF4444", "#F87171"),
            hover_color=("#D1D1D6", "#3A3A3C"),
            corner_radius=20,
            command=self.show_login_page,
        )
        self.button_khoroje.pack(side="left", padx=3)

        # ─── دکمه مدیریت (سمت راست) ───
        self.manage_btn = ctk.CTkButton(
            self.top_frame,
            text="مدیریت",
            width=40,
            height=40,
            font=mod,
            fg_color="transparent",
            text_color=("#6B7280", "#9CA3AF"),
            hover_color=("#D1D1D6", "#3A3A3C"),
            corner_radius=20,
            command=self.show_account_management_page,
        )
        self.manage_btn.pack(side="right", padx=0)

        # ─── دکمه تغییر تم (خورشید/ماه) ───
        try:
            self.sun_image = ctk.CTkImage(Image.open("./sun.png"), size=(20, 20))
        except:
            self.sun_image = None
        try:
            self.moon_image = ctk.CTkImage(Image.open("./moon.png"), size=(20, 20))
        except:
            self.moon_image = None
        self.theme_toggle_btn = ctk.CTkButton(
            self.top_frame,
            image=(
                self.sun_image
                if ctk.get_appearance_mode() == "Dark"
                else self.moon_image
            ),
            text="",
            width=35,
            height=35,
            font=vazir,
            fg_color="transparent",
            text_color=("#6B7280", "#9CA3AF"),
            hover_color=("#D1D1D6", "#3A3A3C"),
            corner_radius=15,
            command=self.toggle_theme,
        )
        self.theme_toggle_btn.pack(side="right", padx=0)

        # ─── نام کاربر ───
        self.name_page = ctk.CTkLabel(
            master=self.top_frame,
            text=f"name : {self.current_username}",
            font=vazir3,
            text_color=("#174C06", "#A5D6A7"),
        )
        self.name_page.pack(side="left", padx=5)

        # 💳 بخش ۴: کارت بانکی گرافیکی
        self.card = ctk.CTkFrame(
            self.frame1,
            fg_color=("#F5F7FA", "#0D0D0D"),
            corner_radius=20,
            border_width=2,
            border_color=("#3CC412", "#53FC18"),
        )
        self.card.pack(pady=(20, 20), padx=10, expand=True)

        # ─── ردیف بالای کارت: آیکون 💳 + اسم «زمردکارت» ───
        self.name_card = ctk.CTkFrame(
            self.card,
            fg_color=("#F5F7FA", "#0D0D0D"),
            corner_radius=10,
            border_width=0,
            border_color=("#3CC412", "#53FC18"),
        )
        self.name_card.pack(pady=(10, 0), padx=10, fill="x", expand=True)

        self.card_label = ctk.CTkLabel(
            self.name_card,
            text="💳",
            font=("Arial", 28),
            text_color=("#3CC412", "#53FC18"),
            corner_radius=10,
        )
        self.card_label.pack(side="left", padx=5, pady=(0))

        # ⚠️ اینجا با فاصله‌های خالی راست‌چین شده - می‌شد با anchor="e" تمیزتر کرد
        self.esmeKart = ctk.CTkLabel(
            self.name_card,
            text="                                          زمردکارت",
            font=titel_font,
            width=270,
            text_color=("#3CC412", "#53FC18"),
            corner_radius=10,
        )

        self.esmeKart.pack(anchor="e", padx=5, pady=(5, 0))


        # ─── خط جداکننده ───
        self.line = ctk.CTkFrame(
            self.card, fg_color=("#3CC412", "#53FC18"), height=2, corner_radius=10
        )
        self.line.pack(fill="x", padx=15, pady=5)

        # ─── ردیف شماره شبا + دکمه چشم ───
        self.card_number_frame = ctk.CTkFrame(
            self.card, fg_color="transparent", corner_radius=10
        )
        self.card_number_frame.pack(fill="x", padx=15, pady=5)

        self.Shaba_display = ctk.CTkLabel(
            self.card_number_frame,
            text="",
            font=("Arial", 16, "bold"),
            text_color=("#000000", "#FFFFFF"),
            fg_color=("#F5F7FA", "#0D0D0D"),
            corner_radius=10,
            width=250,
        )
        self.Shaba_display.pack(side="left", padx=5, fill="x", expand=True)

        # ─── انتخاب آیکون چشم بر اساس وضعیت و تم ───
        current_theme = ctk.get_appearance_mode() 
        
        if self.card_details_hidden:  
            if current_theme == "Light":
                btn_image = self.eye_open_light
            else:
                btn_image = self.eye_open_dark
        else:  
            if current_theme == "Light":
                btn_image = self.eye_closed_light
            else:
                btn_image = self.eye_closed_dark

        # دکمه چشم (مخفی/نمایش شبا)
        self.toggle_visibility_btn = ctk.CTkButton(
            self.card_number_frame,
            image=btn_image,
            text="",  
            width=30,
            height=30,
            fg_color="transparent",
            hover_color=("#CBD5E1", "#475569"),
            command=self.toggle_card_details,
        )
        self.toggle_visibility_btn.pack(side="right", padx=(1, 5))
        
        # ─── ردیف اطلاعات: نام + تاریخ انقضا + CVV ───
        self.etelaat_frame = ctk.CTkFrame(
            self.card, fg_color="transparent", corner_radius=10
        )
        self.etelaat_frame.pack(fill="x", padx=10, pady=5)

        # نام دارنده کارت (چپ‌چین)
        self.card_name_label = ctk.CTkLabel(
            self.etelaat_frame,
            text="",
            font=("Vazirmatn", 12),
            fg_color=("#F5F7FA", "#0D0D0D"),
            text_color=("#000000", "#FFFFFF"),
            corner_radius=10,
            width=150,
            anchor="w",
        )
        self.card_name_label.pack(side="left")

        # CVV (راست‌چین)
        self.cvv_label = ctk.CTkLabel(
            self.etelaat_frame,
            text="",
            font=("Vazirmatn", 10),
            text_color="#818181",
            fg_color=("#F5F7FA", "#0D0D0D"),
            corner_radius=10,
            width=100,
            anchor="e",
        )
        self.cvv_label.pack(side="right", padx=5)

        # تاریخ انقضا (کنار CVV)
        self.expiry_label = ctk.CTkLabel(
            self.etelaat_frame,
            text="",
            font=("Arial", 12, "bold"),
            text_color=("#000000", "#FFFFFF"),
            fg_color=("#F5F7FA", "#0D0D0D"),
            corner_radius=10,
            width=50,
        )
        self.expiry_label.pack(side="right")


        # ============================================================
        # 💰 بخش ۵: نمایش موجودی
        # ============================================================
        balance = get_balance(self.current_user_id)
        self.pool = balance

        self.pool_frame = ctk.CTkFrame(
            self.card, fg_color=("#3CC412", "#53FC18"), corner_radius=10
        )
        self.pool_frame.pack(fill="x", padx=10, pady=15)

        self.matne_Mojodi = ctk.CTkLabel(
            self.pool_frame,
            text="موجودی",
            font=vazir14,
            text_color=("#ffffff", "#000000"),
            corner_radius=10,
        )
        self.matne_Mojodi.pack(pady=(8, 0))

        self.adad_Mojodi = ctk.CTkLabel(
            self.pool_frame,
            text=f"${self.pool:,.2f}",# f"${self.pool:,.2f}" → مثلاً $1,234.56 (با کاما و دو رقم اعشار)
            font=("Arial", 20, "bold"),
            text_color=("#ffffff", "#000000"),
            corner_radius=10,
        )
        self.adad_Mojodi.pack(pady=(0, 8))




        self.update_card_visibility()

        
        # ============================================================
        # 🔘 بخش ۶: دکمه‌های عملیات (واریز/برداشت/تاریخچه/انتقال/آمار)
        # ============================================================
        self.frame_butten = ctk.CTkFrame(
            master=self.frame1, fg_color="transparent", corner_radius=10
        )
        self.frame_butten.pack(fill="x", padx=10, pady=10, expand=True)

        # ۳ ردیف برای دکمه‌ها
        self.butten_frame1 = ctk.CTkFrame(
            master=self.frame_butten,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=15,
            height=60,
        )
        self.butten_frame1.pack(fill="x", pady=5, expand=True)
        self.butten_frame2 = ctk.CTkFrame(
            master=self.frame_butten,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=15,
            height=60,
        )
        self.butten_frame2.pack(fill="x", pady=5, expand=True)

        self.butten_frame3 = ctk.CTkFrame(
            master=self.frame_butten,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=15,
            height=60,
        )
        self.butten_frame3.pack(fill="x", pady=5, expand=True)

        # ─── دکمه واریز (ردیف ۱) ───
        self.button_deposit = ctk.CTkButton(
            master=self.butten_frame1,
            font=btn_font,
            height=80,
            width=150,
            text="💰\nواریز",
            text_color=("#000000", "#FFFFFF"),
            border_width=0,
            border_color=("#ffffff", "#000000"),
            corner_radius=12,
            fg_color=("#D1D1D6", "#2C2C2E"),
            hover_color=("#C7C7CC", "#3A3A3C"),
            command=self.show_deposit_page,
        )
        self.button_deposit.pack(side="left", expand=True, fill="both", padx=5)

        # ─── دکمه برداشت (ردیف ۲) ───
        self.button_withdraw = ctk.CTkButton(
            master=self.butten_frame2,
            font=btn_font,
            height=80,
            width=150,
            text="💸\nبرداشت",
            text_color=("#000000", "#FFFFFF"),
            border_width=0,
            border_color=("#ffffff", "#000000"),
            corner_radius=12,
            fg_color=("#D1D1D6", "#2C2C2E"),
            hover_color=("#C7C7CC", "#3A3A3C"),
            command=self.show_withdraw_page,
        )
        self.button_withdraw.pack(side="left", expand=True, fill="both", padx=5)

        # ─── دکمه تاریخچه (ردیف ۲) ───
        self.button_History = ctk.CTkButton(
            master=self.butten_frame2,
            font=btn_font,
            height=80,
            width=150,
            text="📜\nتاریخچه",
            text_color=("#000000", "#FFFFFF"),
            border_width=0,
            border_color=("#ffffff", "#000000"),
            corner_radius=12,
            fg_color=("#D1D1D6", "#2C2C2E"),
            hover_color=("#C7C7CC", "#3A3A3C"),
            command=self.show_history_page,
        )
        self.button_History.pack(side="left", expand=True, fill="both", padx=5)

        # ─── دکمه انتقال (ردیف ۱) ───
        self.button_transfer = ctk.CTkButton(
            master=self.butten_frame1,
            font=btn_font,
            height=80,
            width=150,
            text="🔄\nانتقال",
            text_color=("#000000", "#FFFFFF"),
            border_width=0,
            border_color=("#ffffff", "#000000"),
            corner_radius=12,
            fg_color=("#D1D1D6", "#2C2C2E"),
            hover_color=("#C7C7CC", "#3A3A3C"),
            command=self.show_transfer_page,
        )
        self.button_transfer.pack(side="left", expand=True, fill="both", padx=5)

        # ─── دکمه آمار (ردیف ۳ - تمام عرض) ───
        self.button_statistics = ctk.CTkButton(
            master=self.butten_frame3,
            font=btn_font,
            height=80,
            width=150,
            text="📊 آمار",
            text_color=("#000000", "#FFFFFF"),
            border_width=0,
            border_color=("#ffffff", "#000000"),
            corner_radius=12,
            fg_color=("#D1D1D6", "#2C2C2E"),
            hover_color=("#C7C7CC", "#3A3A3C"),
            command=self.show_amar_page,
        )
        self.button_statistics.pack(expand=True, fill="x", padx=5)

# ═══════════════════════════════════════════════════════════
# ⚙️ صفحه مدیریت حساب (ویرایش نام، تاریخ، CVV، شبا)
# ═══════════════════════════════════════════════════════════
    def show_account_management_page(self):
        """
        صفحه‌ی مدیریت حساب: کاربر می‌تونه اطلاعات کارتش رو ویرایش کنه
        شامل ۴ فیلد: نام دارنده، تاریخ انقضا، CVV، شماره شبا
        (شماره شبا فقط یک بار قابل ثبت است و بعد از ثبت قفل می‌شه)
        """

        # پاک کردن صفحه قبلی
        self.clear_window()


        # ─── فونت‌ها ───
        vazir = ("Vazirmatn", 15)
        lale_font = ("Lalezar", 18, "bold")
        btn_font = ("Lalezar", 20)
        small_font = ("Lalezar", 12)
        titel_font = ("Lalezar", 20, "bold")


        # ============================================================
        # 🗂 ساختار فریم‌ها
        # Frame → frame1 → (top_frame + form_frame قابل اسکرول)
        # ============================================================
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=0,
            width=400,
        )
        self.Frame.pack(pady=10, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=10,
            border_color=("#D6DADD", "#181818"),
            border_width=5,
            width=340,
        )
        self.frame1.pack(expand=True, padx=15, pady=15, fill="y")

        # 🔝 هدر: دکمه بازگشت + عنوان
        self.top_frame = ctk.CTkFrame(
            master=self.frame1, fg_color=("#D6DADD", "#181818"), corner_radius=10
        )
        self.top_frame.pack(pady=10, fill="x", side="top")
        
        # ─── دکمه بازگشت (برگشت به صفحه اصلی) ───
        self.back_btn = ctk.CTkButton(
            self.top_frame,
            text="← بازگشت",
            font=small_font,
            border_width=1,
            border_color=("#777777", "#333333"),
            width=80,
            height=35,
            fg_color=("#777777", "#333333"),
            text_color="#FFFFFF",
            hover_color="#444444",
            corner_radius=10,
            command=self.show_main_page,
        )
        self.back_btn.pack(side="left", padx=10)

        # افکت هاور: موقع رفتن ماوس، رنگ سبز شه (تو کد اصلی ۶ بار bind شده بود!)
        self.back_btn.bind(
            "<Button-1>",
            lambda e: self.back_btn.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Button-1>",
            lambda e: self.back_btn.configure(border_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Enter>",
            lambda e: self.back_btn.configure(border_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Leave>",
            lambda e: self.back_btn.configure(border_color=("#777777", "#333333")),
        )
        self.back_btn.bind(
            "<Enter>",
            lambda e: self.back_btn.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Leave>", lambda e: self.back_btn.configure(text_color="#FFFFFF")
        )


        # ─── عنوان صفحه ───
        self.titel = ctk.CTkLabel(
            self.top_frame,
            text="مدیریت حساب",
            font=titel_font,
            text_color=("#50CA2A", "#53FC18"),
            corner_radius=10,
        )
        self.titel.pack(side="right", padx=20)

        # ============================================================
        # 📝 فرم قابل اسکرول (چون ۴ فیلد + دکمه، جا کمه)
        # ============================================================
        self.form_frame = ctk.CTkScrollableFrame(
            self.frame1,
            fg_color=("#D6DADD", "#181818"),
            height=600,
            width=340,
            corner_radius=10,
        )
        self.form_frame.pack(fill="both", expand=True, pady=10, padx=(10, 5))

        # 📛 فیلد ۱: نام دارنده کارت
        self.name_card = ctk.CTkLabel(
            self.form_frame,
            text="نام دارنده کارت:",
            font=vazir,
            text_color=("#000000", "#FFFFFF"),
            corner_radius=10,
        )
        self.name_card.pack(anchor="w", pady=(10, 5))

        self.card_name_entry = ctk.CTkEntry(
            self.form_frame,
            placeholder_text="نام روی کارت",
            corner_radius=10,
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            font=vazir,
            width=340,
            height=40,
            border_color=("#2E7D32", "#53FC18"),
            border_width=2,
        )
        self.card_name_entry.pack(fill="x", pady=5)
        # هر بار کلید رها شد، اعتبارسنجی کن
        self.card_name_entry.bind("<KeyRelease>", self.tayid_name)

        # لیبل خطای نام (اول خالی)
        self.name_error = ctk.CTkLabel(
            self.form_frame,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            corner_radius=10,
        )
        self.name_error.pack(anchor="w", pady=(2, 5))


        # 📅 فیلد ۲: تاریخ انقضا (MM/YY)
        self.Tarikh = ctk.CTkLabel(
            self.form_frame,
            text="تاریخ انقضا (MM/YY):",
            font=vazir,
            text_color=("#000000", "#FFFFFF"),
            corner_radius=10,
        )
        self.Tarikh.pack(anchor="w", pady=(10, 5))

        self.Tarikh_entry = ctk.CTkEntry(
            self.form_frame,
            placeholder_text="مثال: 12/28",
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            font=vazir,
            width=340,
            height=40,
            border_color=("#2E7D32", "#53FC18"),
            border_width=2,
            corner_radius=10,
        )
        self.Tarikh_entry.pack(fill="x", pady=5)
        self.Tarikh_entry.bind("<KeyRelease>", self.tayid_Tarikh)

        self.Tarikh_error = ctk.CTkLabel(
            self.form_frame,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            corner_radius=10,
        )
        self.Tarikh_error.pack(anchor="w", pady=(2, 5))

        # 🔢 فیلد ۳: CVV (۳ یا ۴ رقم پشت کارت)
        self.cvv_card = ctk.CTkLabel(
            self.form_frame,
            text="CVV:",
            font=vazir,
            text_color=("#000000", "#FFFFFF"),
            corner_radius=10,
        )
        self.cvv_card.pack(anchor="w", pady=(10, 5))

        self.cvv_entry = ctk.CTkEntry(
            self.form_frame,
            placeholder_text="۳ یا ۴ رقم پشت کارت",
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            font=vazir,
            width=340,
            height=40,
            show="●", # رمز مخفی
            border_color=("#2E7D32", "#53FC18"),
            border_width=2,
            corner_radius=10,
        )
        self.cvv_entry.pack(fill="x", pady=5)
        self.cvv_entry.bind("<KeyRelease>", self.tayid_cvv)

        self.cvv_error = ctk.CTkLabel(
            self.form_frame,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            corner_radius=10,
        )
        self.cvv_error.pack(anchor="w", pady=(2, 5))

        # 🏦 فیلد ۴: شماره شبا (IBAN)
        self.shaba_card = ctk.CTkLabel(
            self.form_frame,
            text="شماره شبا (IBAN):",
            font=vazir,
            text_color=("#000000", "#FFFFFF"),
            corner_radius=10,
        )
        self.shaba_card.pack(anchor="w", pady=(10, 5))


        # فریم ردیفی: ورودی + دکمه ثبت شبا (کنار هم)
        self.shaba_frame = ctk.CTkFrame(
            self.form_frame, fg_color="transparent", corner_radius=10
        )
        self.shaba_frame.pack(fill="x", pady=5)

        self.shaba_entry = ctk.CTkEntry(
            self.shaba_frame,
            placeholder_text="IR... (کمتر از34 رقم)",
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            font=vazir,
            width=270,
            height=40,
            border_color=("#2E7D32", "#53FC18"),
            border_width=2,
            corner_radius=10,
        )
        self.shaba_entry.pack(side="left", padx=(0, 10))
        self.shaba_entry.bind("<KeyRelease>", self.tayid_shaba)

        # دکمه «ثبت شبا» (نارنجی)
        self.save_shaba_btn = ctk.CTkButton(
            self.shaba_frame,
            text="ثبت شبا",
            width=80,
            height=40,
            font=("Lalezar", 12),
            hover_color="#FFA500",
            corner_radius=10,
            fg_color="#FF8C00",
            text_color="#FFFFFF",
            command=self.save_iban,
        )
        self.save_shaba_btn.pack(side="left")

        self.shaba_error = ctk.CTkLabel(
            self.form_frame,
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            corner_radius=10,
        )
        self.shaba_error.pack(anchor="w", pady=(2, 5))

        # ============================================================
        # 📥 پر کردن فیلدها با اطلاعات قبلی (از دیتابیس)
        # ============================================================
        wallet_info = get_wallet_info(self.current_user_id) or {}

        # اگه نام قبلاً ذخیره شده بود، تو ورودی بذار و حاشیه رو سبز کن
        if wallet_info.get("card_name"):
            self.card_name_entry.insert(0, wallet_info["card_name"])
            self.card_name_entry.configure(border_color=("#3CC412", "#53FC18"))

        # تاریخ انقضا
        if wallet_info.get("expiry_date"):
            self.Tarikh_entry.insert(0, wallet_info["expiry_date"])
            self.Tarikh_entry.configure(border_color=("#3CC412", "#53FC18"))

        # CVV
        if wallet_info.get("cvv"):
            self.cvv_entry.insert(0, wallet_info["cvv"])
            self.cvv_entry.configure(border_color=("#3CC412", "#53FC18"))

        # شبا
        if wallet_info.get("iban"):
            self.shaba_entry.insert(0, wallet_info["iban"])
            self.shaba_entry.configure(border_color=("#3CC412", "#53FC18"))

        # ============================================================
        # 🔒 شبا فقط یک بار قابل ثبت است
        # ============================================================
        if wallet_info.get("iban"):
            # قبلاً ثبت شده → قفلش کن
            self.shaba_entry.configure(state="disabled")
            self.save_shaba_btn.configure(state="disabled", fg_color="#888888")
            self.shaba_error.configure(
                text="✅ شماره شبا قبلاً ثبت شده است", text_color=("#3CC412", "#53FC18")
            )
        else:
            # هنوز ثبت نشده → اجازه بده ثبت کنه
            self.shaba_entry.configure(state="normal")
            self.save_shaba_btn.configure(state="normal", fg_color="#FF8C00")


        # 💾 دکمه ذخیره همه اطلاعات
        self.save_btn = ctk.CTkButton(
            self.form_frame,
            text="💾 ذخیره تمام اطلاعات",
            command=self.save_all,
            fg_color=("#50CA2A", "#53FC18"),
            text_color="#000000",
            hover_color=("#36B010", "#3CC412"),
            height=45,
            corner_radius=10,
            border_width=2,
            border_color="#000000",
            font=btn_font,
        )
        self.save_btn.pack(pady=30, fill="x")

# ═══════════════════════════════════════════════════════════
# 📛 اعتبارسنجی نام دارنده کارت (حداقل ۳ حرف، خالی نباشه)
# ═══════════════════════════════════════════════════════════
    def tayid_name(self, event=None):
        """بررسی می‌کنه نام دارنده کارت خالی نباشه و حداقل ۳ حرف داشته باشه"""

        # گرفتن متن وارد شده
        name = self.card_name_entry.get().strip()

        # --- قانون ۱: خالی نباشه ---
        if not name:
            self.name_error.configure(text="نام دارنده کارت نمی تواند خالی باشد")
            self.card_name_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۲: حداقل ۳ حرف ---
        elif len(name) < 3:
            self.name_error.configure(text="نام باید حداقل ۳ حرف باشد")
            self.card_name_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- معتبر ✅ ---
        else:
            self.name_error.configure(text="")
            self.card_name_entry.configure(border_color=("#3CC412", "#53FC18"))
            return True


# ═══════════════════════════════════════════════════════════
# 📅 اعتبارسنجی تاریخ انقضای کارت (فرمت MM/YY + بررسی منقضی شدن)
# ═══════════════════════════════════════════════════════════
    def tayid_Tarikh(self, event=None):

        """
        بررسی می‌کنه تاریخ انقضا معتبر باشه:
        ✅ خالی نباشه
        ✅ دقیقاً ۴ رقم باشه (بعد از حذف /)
        ✅ فقط عدد باشه
        ✅ ماه بین ۰۱ تا ۱۲ باشه
        ✅ تاریخ نگذشته باشه (کارت منقضی نشده باشه)
        """

        # گرفتن متن و حذف «/» تا فقط ۴ رقم بمونه
        # مثال: "12/28" → "1228"
        Tarikh = self.Tarikh_entry.get().replace("/", "")

        # --- قانون ۱: خالی نباشه ---
        if not Tarikh:
            self.Tarikh_error.configure(text="تاریخ انقضا نمی تواند خالی باشد")
            self.Tarikh_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۲: دقیقاً ۴ رقم (MM + YY) ---
        elif len(Tarikh) != 4:
            self.Tarikh_error.configure(text="تاریخ باید به صورت MM/YY باشد")
            self.Tarikh_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۳: فقط عدد باشه ---
        elif not Tarikh.isdigit():
            self.Tarikh_error.configure(text="تاریخ فقط عدد باشد")
            self.Tarikh_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- از اینجا: فرمت درسته، حالا محتوا رو چک کن ---
        else:
            # جدا کردن ماه و سال
            month = int(Tarikh[:2])
            year = int(Tarikh[2:])
            # گرفتن تاریخ امروز (سال و ماه)
            current_year = int(datetime.now().strftime("%y"))
            current_month = int(datetime.now().strftime("%m"))

            # --- قانون ۴: ماه بین ۱ تا ۱۲ ---
            if month < 1 or month > 12:
                self.Tarikh_error.configure(text="ماه باید بین 01 تا 12 باشد")
                self.Tarikh_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- قانون ۵: کارت منقضی نشده باشه ---
            # شرط منقضی شدن:
            #   - سال کمتر از امسال
            #   - یا سال مساوی و ماه کمتر از ماه جاری
            elif year < current_year or (
                year == current_year and month < current_month
            ):
                self.Tarikh_error.configure(text="کارت منقضی شده است")
                self.Tarikh_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- معتبر ✅ ---
            else:
                self.Tarikh_error.configure(text="")
                self.Tarikh_entry.configure(border_color=("#3CC412", "#53FC18"))
                return True


# ═══════════════════════════════════════════════════════════
# 🔢 اعتبارسنجی CVV کارت (۳ یا ۴ رقم عددی)
# ═══════════════════════════════════════════════════════════
    def tayid_cvv(self, event=None):
        """
        بررسی می‌کنه CVV معتبر باشه:
        ✅ خالی نباشه
        ✅ دقیقاً ۳ یا ۴ رقم باشه
        ✅ فقط عدد باشه
        """

        cvv = self.cvv_entry.get()

        # --- قانون ۱: خالی نباشه ---
        if not cvv:
            self.cvv_error.configure(text="CVV نمی تواند خالی باشد")
            self.cvv_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        
        # --- قانون ۲: دقیقاً ۳ یا ۴ رقم ---
        elif len(cvv) not in [3, 4]:
            self.cvv_error.configure(text="CVV باید ۳ یا ۴ رقم باشد")
            self.cvv_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۳: فقط عدد باشه ---
        elif not cvv.isdigit():
            self.cvv_error.configure(text="CVV فقط عدد باشد")
            self.cvv_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- معتبر ✅ ---
        else:
            self.cvv_error.configure(text="")
            self.cvv_entry.configure(border_color=("#3CC412", "#53FC18"))
            return True

# ═══════════════════════════════════════════════════════════
# 🏦 اعتبارسنجی شماره شبا (IBAN) - پشتیبانی از ۴۰ کشور
# ═══════════════════════════════════════════════════════════
    def tayid_shaba(self, event=None):

        """
        بررسی می‌کنه شماره شبا معتبر باشه:
        ✅ خالی نباشه
        ✅ حداکثر ۳۴ رقم باشه
        ✅ فقط حروف و اعداد داشته باشه (بدون علامت خاص)
        ✅ با الگوی کشور مربوطه (IR, US, DE و...) بخونه
        """

        # ─── تمیزکاری اولیه ───
        # replace(" ", "") → حذف فاصله‌ها
        # upper() → همه‌ی حروف بزرگ (ir → IR)
        shaba = self.shaba_entry.get().replace(" ", "").upper()
        
        # --- خالی نباشه ---  
        if not shaba:
            self.shaba_error.configure(text="شماره شبا نمی تواند خالی باشد")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        
        # --- حداکثر ۳۴ رقم (استاندارد IBAN) ---
        elif len(shaba) > 34:
            self.shaba_error.configure(text="لطفاً شبا را حداکثر ۳۴ رقم وارد کنید")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        
        # --- فقط حروف و اعداد (بدون علامت خاص) ---
        elif search(r"[-!@#$%^&*()+,_.?/\":{}|<>]", shaba): 
            self.shaba_error.configure(text="شماره شبا علائم نامعتبر دارد")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        else:
            # دو حرف اول = کد کشور (IR, US, DE و...)
            country_code = shaba[:2]

            # دیکشنری الگوها: کلید = کد کشور، مقدار = Regex مربوطه
            shaba_patterns = {

            # ─── نمونه‌های مهم (ساختار کلی) ───
                # ^IR         → با IR شروع شه
                # [0-9]{2}    → بعدش ۲ رقم (کد کنترلی)
                # [0-9]{22}   → و ۲۲ رقم آخر (شماره حساب)
                
                "IR": r"^IR[0-9]{2}[0-9]{22}$", #ایران
                "US": r"^US[0-9]{2}[0-9]{10}$",
                "GB": r"^GB[0-9]{2}[A-Z]{4}[0-9]{14}$",
                "DE": r"^DE[0-9]{2}[0-9]{18}$",
                "FR": r"^FR[0-9]{2}[0-9]{10}[A-Z0-9]{11}$",
                "CA": r"^CA[0-9]{2}[0-9]{16}$",
                "AU": r"^AU[0-9]{2}[0-9]{14}$",
                "AE": r"^AE[0-9]{2}[0-9]{19}$",
                "SA": r"^SA[0-9]{2}[0-9]{22}$",
                "TR": r"^TR[0-9]{2}[0-9]{24}$",
                "IQ": r"^IQ[0-9]{2}[A-Z]{4}[0-9]{15}$",
                "AF": r"^AF[0-9]{2}[0-9]{16}$",
                "PK": r"^PK[0-9]{2}[A-Z]{4}[0-9]{16}$",
                "IN": r"^IN[0-9]{2}[0-9]{18}$",
                "CN": r"^CN[0-9]{2}[0-9]{20}$",
                "JP": r"^JP[0-9]{2}[0-9]{18}$",
                "KR": r"^KR[0-9]{2}[0-9]{20}$",
                "RU": r"^RU[0-9]{2}[0-9]{31}$",
                "BR": r"^BR[0-9]{2}[0-9]{23}[A-Z][0-9]{6}$",
                "ZA": r"^ZA[0-9]{2}[0-9]{22}$",
                "EG": r"^EG[0-9]{2}[0-9]{25}$",
                "IL": r"^IL[0-9]{2}[0-9]{19}$",
                "CH": r"^CH[0-9]{2}[0-9]{16}$",
                "SE": r"^SE[0-9]{2}[0-9]{22}$",
                "NO": r"^NO[0-9]{2}[0-9]{13}$",
                "DK": r"^DK[0-9]{2}[0-9]{16}$",
                "NL": r"^NL[0-9]{2}[A-Z]{4}[0-9]{10}$",
                "BE": r"^BE[0-9]{2}[0-9]{14}$",
                "AT": r"^AT[0-9]{2}[0-9]{18}$",
                "ES": r"^ES[0-9]{2}[0-9]{22}$",
                "IT": r"^IT[0-9]{2}[A-Z][0-9]{10}[A-Z0-9]{12}$",
                "GR": r"^GR[0-9]{2}[0-9]{25}$",
                "NZ": r"^NZ[0-9]{2}[0-9]{20}$",
                "MY": r"^MY[0-9]{2}[0-9]{18}$",
                "SG": r"^SG[0-9]{2}[0-9]{17}$",
                "ID": r"^ID[0-9]{2}[0-9]{18}$",
                "TH": r"^TH[0-9]{2}[0-9]{21}$",
                "VN": r"^VN[0-9]{2}[0-9]{18}$",
                "PH": r"^PH[0-9]{2}[0-9]{20}$",
                "PL": r"^PL[0-9]{2}[0-9]{24}$",
                "CZ": r"^CZ[0-9]{2}[0-9]{20}$",
            }

            # ─── اگه کد کشور تو لیست بود، با الگوی خودش چک کن ───
            if country_code in shaba_patterns:
                if fullmatch(shaba_patterns[country_code], shaba):

                    # ─── معتبر ✅ ───
                    self.shaba_error.configure(text=" ")
                    self.shaba_entry.configure(border_color=("#3CC412", "#53FC18"))
                    return True
                else:

                    # ─── فرمت اشتباه برای این کشور ───
                    self.shaba_error.configure(text="شماره شبا معتبر نیست")
                    self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
                    return False
            else:

                # ─── کد کشور تو لیست نیست (مثل XX, ZZ و...) ───
                self.shaba_error.configure(text="شماره شبا معتبر نیست")
                self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

# ═══════════════════════════════════════════════════════════
# 🏦 ثبت شماره شبا (فقط یک بار، بعد از تأیید کاربر)
# ═══════════════════════════════════════════════════════════
    def save_iban(self):

        """
        شماره شبا رو ذخیره می‌کنه - ولی با ۴ لایه امنیتی:
        ۱. چک می‌کنه کاربر قبلاً شبا ثبت نکرده باشه
        ۲. اعتبارسنجی فرمت شبا (tayid_shaba)
        ۳. چک می‌کنه شبا توسط کاربر دیگه‌ای ثبت نشده باشه
        ۴. تأیید نهایی از کاربر می‌گیره
        """

        vazir = ("Vazirmatn", 15)

        # ═══════════════════════════════════════════════════════
        # 🚫 لایه ۱: اگه قبلاً شبا ثبت شده، اجازه نده
        # ═══════════════════════════════════════════════════════
        if (get_wallet_info(self.current_user_id) or {}).get("iban"):
            CTkMessagebox(
                master=self.frame1,
                title="خطا",
                message="شماره شبا قبلاً ثبت شده است.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )
            return # ← از تابع خارج شو
    
        # ═══════════════════════════════════════════════════════
        # ✅ لایه ۲: اعتبارسنجی فرمت شبا
        # ═══════════════════════════════════════════════════════
        if not self.tayid_shaba():
            return

        # ─── تمیزکاری نهایی ───
        shaba = self.shaba_entry.get().replace(" ", "").upper()

        # ═══════════════════════════════════════════════════════
        # 🚫 لایه ۳: چک تکراری نبودن (کاربر دیگه‌ای ثبتش نکرده باشه)
        # ═══════════════════════════════════════════════════════
        # is_iban_duplicate از Wallet_data میاد
        # True یعنی یه کاربر دیگه همین شبا رو داره
        if is_iban_duplicate(shaba, self.current_user_id):
            CTkMessagebox(
                master=self.frame1,
                title="خطا",
                message="این شماره شبا قبلاً توسط کاربر دیگری ثبت شده است.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )
            return

        # ═══════════════════════════════════════════════════════
        # ❓ لایه ۴: تأیید نهایی از کاربر (چون فقط یک بار ممکنه)
        # ═══════════════════════════════════════════════════════
        confirm = CTkMessagebox(
            title="تأیید ثبت شبا",
            message="آیا مطمئن هستید؟ این عمل فقط یک بار ممکن است.",
            icon="question",
            option_1="بله",
            option_2="خیر",
            fg_color=("#D6DADD", "#181818"),
            bg_color=("#E2E6EA", "#0A0A0A"),
            button_color="#999999", # خاکستری (نه سبز، نه قرمز)
            button_text_color=("#FFFFFF", "#000000"),
            cancel_button_color="#444444",
            button_hover_color="#6D6D6D",
            corner_radius=15,
            width=400,
            height=220,
            text_color=("#000000", "#FFFFFF"),
            title_color=("#3CC412", "#53FC18"),
            font=vazir,
        )

        # confirm.get() = متنی که کاربر انتخاب کرده
        # اگه «خیر» زد → ادامه نده
        if confirm.get() != "بله":
            return

        # ═══════════════════════════════════════════════════════
        # 💾 ذخیره در دیتابیس
        # ═══════════════════════════════════════════════════════
        update_wallet_info(self.current_user_id, iban=shaba)
        CTkMessagebox(
            master=self.frame1,
            title="موفقیت",
            message="شماره شبا با موفقیت ثبت شد.",
            icon="check",
            option_1="باشه",
            fg_color=("#D6DADD", "#181818"),
            bg_color=("#E2E6EA", "#0A0A0A"),
            button_color=("#50CA2A", "#53FC18"),
            button_hover_color=("#36B010", "#3CC412"),
            corner_radius=15,
            width=380,
            height=200,
            text_color=("#000000", "#FFFFFF"),
            title_color=("#3CC412", "#53FC18"),
            font=vazir,
        )
        self.shaba_entry.configure(state="disabled")
        self.save_shaba_btn.configure(state="disabled", fg_color="#888888")
        self.shaba_error.configure(
            text="✅ شماره شبا ثبت شد", text_color=("#3CC412", "#53FC18")
        )

# ═══════════════════════════════════════════════════════════
# 💾 ذخیره تمام اطلاعات کارت (نام، تاریخ، CVV، شبا)
# ═══════════════════════════════════════════════════════════
    def save_all(self):
        """
        وقتی کاربر دکمه «💾 ذخیره تمام اطلاعات» رو می‌زنه:
        ۱. هر ۴ فیلد رو اعتبارسنجی می‌کنه
        ۲. اگه همه معتبر بودن، تو دیتابیس ذخیره می‌کنه
        ۳. برمی‌گرده به صفحه اصلی
        (شبا فقط اگه قبلاً ثبت نشده باشه، تو این مرحله ثبت می‌شه)
        """

        # ✅ مرحله ۱: اعتبارسنجی هر ۴ فیلد
        # هر تابع True/False برمی‌گردونه و پیام خطاش کنار فیلد نمایش داده می‌شه
        name_ok = self.tayid_name()
        expiry_ok = self.tayid_Tarikh()
        cvv_ok = self.tayid_cvv()
        iban_ok = self.tayid_shaba()

        # 💾 مرحله ۲: اگه همه معتبر بودن → ذخیره در دیتابیس
        if name_ok and expiry_ok and cvv_ok and iban_ok:

            # گرفتن مقادیر از ورودی‌ها
            name = self.card_name_entry.get()
            Tarikh = self.Tarikh_entry.get()
            cvv = self.cvv_entry.get()
            shaba = self.shaba_entry.get().replace(" ", "").upper()
            wallet_info = get_wallet_info(self.current_user_id) or {}

            # چک کردن اینکه قبلاً شبا ثبت شده یا نه
            if wallet_info.get("iban"):

                # ─── شبا قبلاً ثبت شده → فقط ۳ فیلد دیگه رو آپدیت کن ───
                # (شبا رو تغییر نمی‌دیم چون یک بار ثبتش کافیه)
                update_wallet_info(
                    self.current_user_id, card_name=name, expiry_date=Tarikh, cvv=cvv
                )
            else:
                # ─── شبا هنوز ثبت نشده → همه ۴ فیلد رو ذخیره کن ───
                update_wallet_info(
                    self.current_user_id,
                    card_name=name,
                    expiry_date=Tarikh,
                    cvv=cvv,
                    iban=shaba,
                )

                # بعد از ذخیره، ورودی شبا و دکمه‌اش رو قفل کن
                # (چون دیگه قابل تغییر نیست)
                self.shaba_entry.configure(state="disabled")
                self.save_shaba_btn.configure(state="disabled", fg_color="#888888")
                self.shaba_error.configure(
                    text="✅ شماره شبا ثبت شد", text_color=("#3CC412", "#53FC18")
                )

            # ─── برگشت به صفحه اصلی برای دیدن تغییرات ───
            self.show_main_page()

        # ❌ مرحله ۳: اگه حداقل یک فیلد معتبر نبود
        else:
            vazir = ("Vazirmatn", 15)
            CTkMessagebox(
                title="خطا",
                message="لطفاً اطلاعات را به درستی وارد کنید.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                cancel_button_color="#444444",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )

# ═══════════════════════════════════════════════════════════
# 💰 صفحه واریز وجه (ورودی مبلغ + دکمه‌های میانبر + دکمه واریز)
# ═══════════════════════════════════════════════════════════
    def show_deposit_page(self):
        """
        صفحه‌ی واریز: کاربر مبلغ دلاری رو وارد می‌کنه (یا از دکمه‌های میانبر انتخاب می‌کنه)
        و با دکمه «واریز» به موجودیش اضافه می‌شه
        """

        # پاک کردن صفحه قبلی
        self.clear_window()

        # ─── فونت‌ها ───
        vazir = ("Vazirmatn", 15)
        titel_font = ("Lalezar", 20, "bold")
        btn = ("Lalezar", 12, "bold")
        btn_font = ("Lalezar", 20)

        # 🗂 ساختار فریم‌ها
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=0,
            width=400,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=10,
            border_color=("#E2E6EA", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=0, pady=15, fill="y")

        # 🔝 هدر: دکمه بازگشت + عنوان «واریز وجه»
        self.top_frame = ctk.CTkFrame(
            master=self.frame1, fg_color=("#E2E6EA", "#181818"), corner_radius=10
        )
        self.top_frame.pack(pady=10, fill="x", side="top")

        # ─── دکمه بازگشت ───
        self.button_Sign_out = ctk.CTkButton(
            master=self.top_frame,
            text="← بازگشت",
            font=btn,
            width=80,
            height=35,
            border_width=1,
            border_color=("#777777", "#333333"),
            text_color="#FFFFFF",
            hover_color="#444444",
            fg_color=("#777777", "#333333"),
            corner_radius=10,
            command=self.show_main_page,
        )
        self.button_Sign_out.pack(side="left", padx=10)

        # افکت هاور (کلیک و ورود/خروج ماوس → سبز، خروج → سفید)
        self.button_Sign_out.bind(
            "<Button-1>",
            lambda e: self.button_Sign_out.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.button_Sign_out.bind(
            "<Button-1>",
            lambda e: self.button_Sign_out.configure(
                border_color=("#50CA2A", "#53FC18")
            ),
        )
        self.button_Sign_out.bind(
            "<Enter>",
            lambda e: self.button_Sign_out.configure(
                border_color=("#50CA2A", "#53FC18")
            ),
        )
        self.button_Sign_out.bind(
            "<Leave>",
            lambda e: self.button_Sign_out.configure(
                border_color=("#777777", "#333333")
            ),
        )
        self.button_Sign_out.bind(
            "<Enter>",
            lambda e: self.button_Sign_out.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.button_Sign_out.bind(
            "<Leave>", lambda e: self.button_Sign_out.configure(text_color="#FFFFFF")
        )
        
        # ─── عنوان صفحه ───
        self.Deposit_label = ctk.CTkLabel(
            master=self.top_frame,
            text="واریز وجه",
            font=titel_font,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.Deposit_label.pack(pady=(5, 10), side="right", padx=10)

        # 💵 بخش ورودی مبلغ + دکمه‌های میانبر
        self.many_frame = ctk.CTkFrame(
            master=self.frame1,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=15,
            height=90,
        )
        self.many_frame.pack(pady=(20, 30), padx=10, fill="x")

        # ─── ورودی مبلغ (به دلار) ───
        self.deposit_entry = ctk.CTkEntry(
            master=self.many_frame,
            font=vazir,
            text_color=("#000000", "#ffffff"),
            width=320,
            height=40,
            fg_color=("#FAFAFA", "#222222"),
            placeholder_text="مبلغ به دلار:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            border_color="#2E7D32",
        )
        self.deposit_entry.pack(padx=(20), fill="x")
        # هر بار کلید رها شد → اعتبارسنجی فوری
        self.deposit_entry.bind("<KeyRelease>", self.tayid_deposit)
        self.quick_amount_frame = ctk.CTkFrame(self.many_frame, fg_color="transparent")
        self.quick_amount_frame.pack(fill="x", padx=20, pady=5)

        # ─── فریم دکمه‌های میانبر (۵۰، ۱۰۰، ۲۰۰، ۵۰۰ دلار) ───
        def set_amount(value):
            """پاک کردن ورودی و نوشتن مقدار جدید (برای دکمه‌های میانبر)"""
            self.deposit_entry.delete(0, "end")
            self.deposit_entry.insert(0, str(value))

        # ─── ساخت ۴ دکمه میانبر ───
        # نکته: از lambda v=val استفاده کردیم تا هر دکمه مقدار خودش رو بفرسته
        # (اگه مستقیم val می‌ذاشتیم، همه‌ی دکمه‌ها آخرین مقدار رو می‌گرفتن!)
        quick_values = [50, 100, 200, 500]
        for val in quick_values:
            btn = ctk.CTkButton(
                self.quick_amount_frame,
                text=f"${val}",
                width=60,
                height=30,
                fg_color=("#D1D1D6", "#2C2C2E"),
                text_color=("#000000", "#FFFFFF"),
                hover_color=("#C7C7CC", "#3A3A3C"),
                corner_radius=5,
                command=lambda v=val: set_amount(v),
            )
            btn.pack(side="left", padx=3, expand=True)

        # ─── لیبل خطای مبلغ ───
        self.deposit_error = ctk.CTkLabel(
            self.many_frame, text="", font=vazir, text_color=("#FF1744", "#FF1744")
        )
        self.deposit_error.pack(anchor="center", pady=(0))

        # 🔘 بخش دکمه «واریز»
        self.butten_frame = ctk.CTkFrame(
            master=self.frame1,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=15,
            height=90,
        )
        self.butten_frame.pack(pady=10, padx=30, fill="x")

        self.button_deposit = ctk.CTkButton(
            master=self.butten_frame,
            font=btn_font,
            text_color="#000000",
            height=50,
            width=280,
            text="واریز",
            border_width=2,
            border_color="#000000",
            corner_radius=10,
            fg_color=("#50CA2A", "#53FC18"),
            hover_color="#3CC412",
            command=self.click_deposit,
        )
        self.button_deposit.pack(pady=(5, 30), fill="x")

# ═══════════════════════════════════════════════════════════
# 💵 اعتبارسنجی مبلغ واریز (خالی نباشه، عدد باشه، بین ۵۰ تا ۵۰ میلیون)
# ═══════════════════════════════════════════════════════════
    def tayid_deposit(self, event=None):
        """
        بررسی می‌کنه مبلغ واریز معتبر باشه:
        ✅ خالی نباشه
        ✅ فقط عدد باشه (نقطه اعشار مجازه)
        ✅ بیشتر از صفر باشه
        ✅ حداقل ۵۰ دلار باشه
        ✅ حداکثر ۵۰,۰۰۰,۰۰۰ دلار باشه
        """

        pool = self.deposit_entry.get()

        # --- قانون ۱: خالی نباشه ---
        if not pool:
            self.deposit_error.configure(text="مبلغ واریز نمی تواند خالی باشد")
            self.deposit_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۲: فقط عدد باشه (نقطه اعشار مجازه) ---
        elif not pool.replace(".", "").isdigit():
            self.deposit_error.configure(text="مبلغ فقط می تواند عدد باشد")
            self.deposit_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۳: بیشتر از صفر ---
        elif float(pool) <= 0:
            self.deposit_error.configure(text="مبلغ واریز باید بیشتر از صفر باشد")
            self.deposit_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۴: حداقل ۵۰ دلار (طبق قوانین برنامه) ---
        elif float(pool) < 50:
            self.deposit_error.configure(text="حداقل مبلغ واریز ۵۰ دلار است")
            self.deposit_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۵: حداکثر ۵۰ میلیون دلار (طبق قوانین برنامه) ---
        elif float(pool) > 50000000:
            self.deposit_error.configure(text="حداکثر مبلغ واریز ۵۰,۰۰۰,۰۰۰ دلار است")
            self.deposit_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- معتبر ✅ ---
        else:
            self.deposit_error.configure(text="")
            self.deposit_entry.configure(border_color=("#3CC412", "#53FC18"))
            return True


# ═══════════════════════════════════════════════════════════
# 💰 انجام عملیات واریز (تأیید + افزایش موجودی + ثبت تراکنش)
# ═══════════════════════════════════════════════════════════
    def click_deposit(self):
        """
        وقتی کاربر دکمه «واریز» رو می‌زنه:
        ۱. اعتبارسنجی مبلغ (tayid_deposit)
        ۲. گرفتن تأیید از کاربر
        ۳. افزایش موجودی در دیتابیس
        ۴. ثبت تراکنش با کد پیگیری یکتا
        ۵. نمایش رسید واریز
        """

        vazir = ("Vazirmatn", 15)

        # try/except: اگه دیتابیس خطا داد، برنامه نترکه
        try:

            # ✅ مرحله ۱: اعتبارسنجی مبلغ
            # اگه مبلغ نامعتبر بود، خودش پیام خطا داده → دیگه ادامه نده
            if not self.tayid_deposit():
                return

            # تبدیل به عدد اعشاری برای محاسبات
            amount = float(self.deposit_entry.get())

            # ❓ مرحله ۲: گرفتن تأیید از کاربر
            # f"{amount:,.2f}" → فرمت پول: کاما برای هزارگان، ۲ رقم اعشار
            confirm_msg = CTkMessagebox(
                title="تأیید واریز",
                message=f"آیا از واریز {amount:,.2f} دلار مطمئن هستید؟",
                icon="question",
                option_1="بله",
                option_2="خیر",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color="#50CA2A",
                button_hover_color=("#36B010", "#3CC412"),
                button_text_color=("#FFFFFF", "#000000"),
                cancel_button_color="#444444",  # دکمه خیر خاکستری
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color="#53FC18",
                font=vazir,
            )

            # 💾 مرحله ۳: انجام واریز
            if confirm_msg.get() == "بله":

                # موجودی فعلی رو از دیتابیس بگیر
                current = get_balance(self.current_user_id)

                # موجودی جدید رو حساب کن
                new_balance = current + amount

                # ذخیره موجودی جدید در دیتابیس
                update_balance(self.current_user_id, new_balance)

                # ─── ساخت کد پیگیری یکتا ───
                # secrets.token_hex(16) = یک رشته تصادفی ۳۲ کاراکتری
                # (امن و قابل حدس نیست - بهتر از random)
                tracking = secrets.token_hex(16)

                # ─── ثبت تراکنش در تاریخچه ───
                # پارامترها: شناسه کاربر، نوع (deposit)، مبلغ، توضیح خالی، کد پیگیری
                add_transaction(self.current_user_id, "deposit", amount, "", tracking)

                # ─── آپدیت متغیر داخلی موجودی ───
                self.pool = new_balance

                # ─── نمایش رسید واریز ───
                self.show_deposit_ResidVariz(amount, tracking)
            else:

                # 🚫 کاربر لغو کرد
                self.deposit_error.configure(
                    text="عملیات لغو شد", text_color=("#6B7280", "#9CA3AF")
                )
                self.deposit_entry.configure(border_color="#2E7D32")

        # ═══════════════════════════════════════════════════════
        # ⚠️ خطای غیرمنتظره (مثلاً قطع اتصال دیتابیس)
        # ═══════════════════════════════════════════════════════
        except Exception as e:

            # خطا رو تو error.txt ثبت کن (برای دیباگ)
            self.error(f"خطا در عملیات واریز:  {str(e)}")

            # به کاربر پیام مهربون بده (جزئیات فنی رو نشون نده)
            CTkMessagebox(
                title="خطای سیستمی",
                message="مشکلی در سیستم پیش آمده. لطفاً بعداً تلاش کنید.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )
            return

# ═══════════════════════════════════════════════════════════
# 🧾 نمایش رسید واریز موفق (مبلغ + کد پیگیری + تاریخ)
# ═══════════════════════════════════════════════════════════
    def show_deposit_ResidVariz(self, pool, tracking):
        """
        بعد از واریز موفق، رسید رو نمایش می‌ده:
        ✓ آیکون سبز بزرگ
        ✓ مبلغ واریزی
        ✓ تاریخ و ساعت
        ✓ اطلاعات تراکنش (نوع، گیرنده، کد پیگیری، وضعیت)
        ✓ شماره پشتیبانی
        """

        # پاک کردن صفحه (به جای self.clear_window، مستقیم ویجت‌ها رو پاک می‌کنه)
        for widget in self.root.winfo_children():
            widget.destroy()

        # ─── فونت‌ها ───
        lale = ("Lalezar", 26, "bold")
        lale_zar = ("Lalezar", 28, "bold")
        vazir = ("Vazirmatn", 14)
        vazir2 = ("Vazirmatn", 13)
        vazir3 = ("Vazirmatn", 13, "bold")
        vazir4 = ("Vazirmatn", 11)

        # 🗂 فریم اصلی رسید
        receipt_frame = ctk.CTkFrame(
            self.root, fg_color=("#F5F7FA", "#0A0A0A"), corner_radius=0
        )
        receipt_frame.pack(fill="y", expand=True)

        # ─── دکمه بستن ✕ (بالا گوشه) ───
        close_btn = ctk.CTkButton(
            receipt_frame,
            text="✕",
            font=("Arial", 20, "bold"),
            width=40,
            height=40,
            fg_color="transparent",
            text_color=("#000000", "#FFFFFF"),
            hover=True,
            corner_radius=20,
            command=self.show_deposit_page, # برگشت به صفحه واریز
        )
        close_btn.place(x=350, y=20)

        # افکت هاور: موقع رفتن ماوس، رنگ ✕ خاکستری روشن شه
        close_btn.bind("<Enter>", lambda e: close_btn.configure(text_color="#555555"))
        close_btn.bind(
            "<Leave>", lambda e: close_btn.configure(text_color=("#000000", "#ffffff"))
        )

        # 📦 فریم محتوا (وسط صفحه)
        content_frame = ctk.CTkFrame(receipt_frame, fg_color="transparent")
        content_frame.pack(expand=True, padx=30, pady=50)

        # ─── آیکون ✓ بزرگ سبز ───
        success_icon = ctk.CTkLabel(
            content_frame,
            text="✓",
            font=("Arial", 79, "bold"),
            text_color=("#50CA2A", "#53FC18"),
            width=350,
        )
        success_icon.pack(pady=(0, 10))

        # ─── عنوان «پرداخت موفق» ───
        success_title = ctk.CTkLabel(
            content_frame,
            text="پرداخت موفق",
            font=lale,
            text_color=("#50CA2A", "#53FC18"),
        )
        success_title.pack(pady=5)

        # ─── خط جداکننده ───
        separator = ctk.CTkFrame(
            content_frame, height=1, fg_color=("#777777", "#333333")
        )
        separator.pack(fill="x", pady=20)

        # ─── مبلغ واریزی (بزرگ و پررنگ) ───
        amount_label = ctk.CTkLabel(
            content_frame,
            text=f"{float(pool):,.2f} دلار",
            font=lale_zar,
            text_color=("#50CA2A", "#53FC18"),
        )
        amount_label.pack(pady=10)

        # 📅 تاریخ و ساعت
        now = datetime.now()
        date_str = now.strftime("%Y/%m/%d")
        time_str = now.strftime("%H:%M:%S")

        date_label = ctk.CTkLabel(
            content_frame, text=date_str, font=vazir, text_color=("#222222", "#888888")
        )
        date_label.pack()

        time_label = ctk.CTkLabel(
            content_frame, text=time_str, font=vazir, text_color=("#222222", "#888888")
        )
        time_label.pack()

        # ─── خط جداکننده دوم ───
        separator2 = ctk.CTkFrame(
            content_frame, height=1, fg_color=("#777777", "#333333")
        )
        separator2.pack(fill="x", pady=20)

        # 📋 جدول اطلاعات تراکنش
        info_box = ctk.CTkFrame(
            content_frame, fg_color=("#D6DADD", "#1A1A1A"), corner_radius=10
        )
        info_box.pack(fill="x", pady=10)

        # لیست (کلید، مقدار) برای هر ردیف
        transactions = [
            ("نوع تراکنش", "واریز به کیف پول"),
            ("گیرنده", "کیف پول شما"),
            ("شماره پیگیری", tracking),
            ("وضعیت", "موفق"),
        ]

        # ─── ساخت ردیف‌ها به صورت حلقه ───
        for key, value in transactions:
            row_frame = ctk.CTkFrame(info_box, fg_color="transparent")
            row_frame.pack(fill="x", padx=15, pady=8)

            # کلید سمت راست (خاکستری)
            key_label = ctk.CTkLabel(
                row_frame, text=key, font=vazir2, text_color=("#222222", "#888888")
            )
            key_label.pack(side="right")

            # مقدار سمت چپ (اگه «وضعیت» بود سبز، بقیه سفید/مشکی)
            value_color = (
                ("#50CA2A", "#53FC18") if key == "وضعیت" else ("#000000", "#FFFFFF")
            )
            value_label = ctk.CTkLabel(
                row_frame, text=value, font=vazir3, text_color=value_color
            )
            value_label.pack(side="left")

            # ─── خط جداکننده بین ردیف‌ها (به جز ردیف آخر) ───
            if key != "وضعیت":
                line = ctk.CTkFrame(info_box, height=1, fg_color=("#D6DADD", "#2A2A2A"))
                line.pack(fill="x", padx=10)

        # 📞 شماره پشتیبانی (پایین صفحه)
        support_text = ctk.CTkLabel(
            content_frame,
            text="پشتیبانی: 09123456789",
            font=vazir4,
            text_color="#555555",
        )
        support_text.pack(pady=10)


# ═══════════════════════════════════════════════════════════
# 💸 صفحه برداشت وجه (ورودی مبلغ + دکمه‌های میانبر + دکمه برداشت)
# ═══════════════════════════════════════════════════════════
    def show_withdraw_page(self):
        """
        صفحه‌ی برداشت: کاربر مبلغ دلاری رو وارد می‌کنه (یا از دکمه‌های میانبر انتخاب می‌کنه)
        و با دکمه «برداشت» از موجودیش کم می‌شه
        """

        # پاک کردن صفحه قبلی
        self.clear_window()

        # ─── فونت‌ها ───
        vazir = ("Vazirmatn", 15)
        btn_font = ("Lalezar", 12, "bold")
        titel_font = ("Lalezar", 20, "bold")
        btn = ("Lalezar", 20)

        # 🗂 ساختار فریم‌ها
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=0,
            width=400,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=10,
            border_color=("#E2E6EA", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=0, pady=15, fill="y")

        # 🔝 هدر: دکمه بازگشت + عنوان «برداشت وجه»
        self.top_frame = ctk.CTkFrame(
            master=self.frame1, fg_color=("#E2E6EA", "#181818"), corner_radius=10
        )
        self.top_frame.pack(pady=10, fill="x", side="top")

        # ─── دکمه بازگشت (به صفحه اصلی) ───
        self.button_Sign_out = ctk.CTkButton(
            master=self.top_frame,
            text="← بازگشت",
            font=btn_font,
            width=80,
            height=35,
            border_width=1,
            border_color=("#777777", "#333333"),
            text_color="#FFFFFF",
            hover_color="#444444",
            fg_color=("#777777", "#333333"),
            corner_radius=10,
            command=self.show_main_page,
        )
        self.button_Sign_out.pack(side="left", padx=10)

        # افکت هاور (کلیک و ورود ماوس → سبز، خروج → سفید)
        self.button_Sign_out.bind(
            "<Button-1>",
            lambda e: self.button_Sign_out.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.button_Sign_out.bind(
            "<Button-1>",
            lambda e: self.button_Sign_out.configure(
                border_color=("#50CA2A", "#53FC18")
            ),
        )
        self.button_Sign_out.bind(
            "<Enter>",
            lambda e: self.button_Sign_out.configure(
                border_color=("#50CA2A", "#53FC18")
            ),
        )
        self.button_Sign_out.bind(
            "<Leave>",
            lambda e: self.button_Sign_out.configure(
                border_color=("#777777", "#333333")
            ),
        )
        self.button_Sign_out.bind(
            "<Enter>",
            lambda e: self.button_Sign_out.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.button_Sign_out.bind(
            "<Leave>", lambda e: self.button_Sign_out.configure(text_color="#FFFFFF")
        )

        # ─── عنوان صفحه ───
        self.withdraw_label = ctk.CTkLabel(
            master=self.top_frame,
            text="برداشت وجه",
            font=titel_font,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.withdraw_label.pack(pady=(5, 10), side="right", padx=10)

        # 💵 بخش ورودی مبلغ + دکمه‌های میانبر
        self.many_frame = ctk.CTkFrame(
            master=self.frame1,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=15,
            height=90,
        )
        self.many_frame.pack(pady=(20, 30), padx=10, fill="x")

        # ─── ورودی مبلغ ───
        self.withdraw_entry = ctk.CTkEntry(
            master=self.many_frame,
            font=vazir,
            text_color=("#000000", "#ffffff"),
            width=320,
            height=40,
            fg_color=("#FAFAFA", "#222222"),
            placeholder_text="مبلغ به دلار:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            border_color="#2E7D32",
        )
        self.withdraw_entry.pack(padx=(20), fill="x")
        # هر بار کلید رها شد → اعتبارسنجی فوری
        self.withdraw_entry.bind("<KeyRelease>", self.tayid_withdraw)

        # ─── فریم دکمه‌های میانبر ───
        self.quick_amount1_frame = ctk.CTkFrame(self.many_frame, fg_color="transparent")
        self.quick_amount1_frame.pack(fill="x", padx=20, pady=5)

        # ─── ۴ دکمه میانبر ($50, $100, $200, $500) ───
        # ⚠️ نکته: set_amount1 پایین‌تر (بعد از این حلقه) تعریف شده
        #    این کار می‌کنه چون lambda فقط موقع «کلیک» اجرا می‌شه،
        #    نه موقع تعریف. اون موقع set_amount1 قبلاً تعریف شده.
        quick_values = [50, 100, 200, 500]
        for val in quick_values:
            btn = ctk.CTkButton(
                self.quick_amount1_frame,
                text=f"${val}",
                width=60,
                height=30,
                fg_color=("#D1D1D6", "#2C2C2E"),
                text_color=("#000000", "#FFFFFF"),
                hover_color=("#C7C7CC", "#3A3A3C"),
                corner_radius=5,
                command=lambda v=val: set_amount1(v), # ← set_amount1 رو اینجا صدا می‌زنیم
            )
            btn.pack(side="left", padx=3, expand=True)

        # ─── لیبل خطای مبلغ ───
        self.withdraw_error = ctk.CTkLabel(
            self.many_frame,
            fg_color=("#E2E6EA", "#181818"),
            text="",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
        )
        self.withdraw_error.pack(anchor="center", pady=(0))

        # 🔘 بخش دکمه «برداشت»
        self.butten_frame = ctk.CTkFrame(
            master=self.frame1,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=15,
            height=90,
        )
        self.butten_frame.pack(pady=10, padx=30, fill="x")

        self.button_withdraw = ctk.CTkButton(
            master=self.butten_frame,
            font=("Lalezar", 20),
            text_color="#000000",
            height=50,
            width=280,
            text="برداشت",
            border_width=2,
            border_color="#000000",
            corner_radius=10,
            fg_color=("#50CA2A", "#53FC18"),
            hover_color="#3CC412",
            command=self.click_withdraw,
        )
        self.button_withdraw.pack(pady=(5, 30), fill="x")

        # ─── تابع کمکی: مقدار رو تو ورودی بذار ───
        # (بهتره این تابع رو قبل از حلقه تعریف کنی - ولی کار می‌کنه)
        def set_amount1(value):
            self.withdraw_entry.delete(0, "end")
            self.withdraw_entry.insert(0, str(value))

# ═══════════════════════════════════════════════════════════
# 💵 اعتبارسنجی مبلغ برداشت (فرمت + موجودی کافی + محدوده مجاز)
# ═══════════════════════════════════════════════════════════
    def tayid_withdraw(self, event=None):
        """
        بررسی می‌کنه مبلغ برداشت معتبر باشه:
        ✅ خالی نباشه
        ✅ فرمت درست باشه (فقط عدد، با/بدون اعشار)
        ✅ موجودی کافی باشه
        ✅ بیشتر از صفر باشه
        ✅ حداقل ۵۰ و حداکثر ۵۰,۰۰۰,۰۰۰ دلار باشه
        """

        pool = self.withdraw_entry.get()

        # --- قانون ۱: خالی نباشه ---
        if not pool:
            self.withdraw_error.configure(text="مبلغ واریز نمی تواند خالی باشد")
            self.withdraw_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۲: فرمت درست (فقط عدد، با/بدون اعشار) ---
        elif not match(r"^\d+(?:\.\d+)?$", pool):
            self.withdraw_error.configure(text="فرمت نامعتبراست")
            self.withdraw_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        
        # --- از اینجا: فرمت درسته، حالا محتوا رو چک کن ---
        else:

            # موجودی فعلی کاربر
            current = get_balance(self.current_user_id)

            # --- قانون ۳: موجودی کافی باشه ---
            if current < float(pool):
                self.withdraw_error.configure(text="موجودی کافی نیست")
                self.withdraw_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- قانون ۴: بیشتر از صفر ---
            elif float(pool) <= 0:
                self.withdraw_error.configure(text="مبلغ واریز باید بیشتر از صفر باشد")
                self.withdraw_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- قانون ۵: حداقل ۵۰ دلار ---
            elif float(pool) < 50:
                self.withdraw_error.configure(text="حداقل مبلغ واریز ۵۰ دلار است")
                self.withdraw_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

             # --- قانون ۶: حداکثر ۵۰ میلیون دلار ---
            elif float(pool) > 50000000:
                self.withdraw_error.configure(
                    text="حداکثر مبلغ واریز ۵۰,۰۰۰,۰۰۰ دلار است"
                )
                self.withdraw_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- معتبر ✅ ---
            else:
                self.withdraw_error.configure(text="")
                self.withdraw_entry.configure(border_color=("#3CC412", "#53FC18"))
                return True

# ═══════════════════════════════════════════════════════════
# 💸 انجام عملیات برداشت (تأیید + کاهش موجودی + ثبت تراکنش)
# ═══════════════════════════════════════════════════════════
    def click_withdraw(self):
        """
        وقتی کاربر دکمه «برداشت» رو می‌زنه:
        ۱. اعتبارسنجی مبلغ + موجودی
        ۲. گرفتن تأیید از کاربر
        ۳. کاهش موجودی در دیتابیس
        ۴. ثبت تراکنش با کد پیگیری یکتا
        ۵. نمایش رسید برداشت
        """

        vazir = ("Vazirmatn", 15)
        try:

            # ✅ مرحله ۱: اعتبارسنجی
            if not self.tayid_withdraw():
                return

            amount = float(self.withdraw_entry.get())
            current = get_balance(self.current_user_id)

            # ❓ مرحله ۲: تأیید کاربر
            confirm_msg = CTkMessagebox(
                title="تأیید برداشت",
                message=f"آیا از برداشت {amount:,.2f} دلار مطمئن هستید؟",
                icon="question",
                option_1="بله",
                option_2="خیر",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color="#50CA2A",
                button_hover_color=("#36B010", "#3CC412"),
                button_text_color=("#FFFFFF", "#000000"),
                cancel_button_color="#444444",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color="#53FC18",
                font=vazir,
            )

            if confirm_msg.get() == "بله":
                # 💾 مرحله ۳: انجام برداشت
                
                # موجودی جدید = موجودی فعلی - مبلغ
                new_balance = current - amount
                update_balance(self.current_user_id, new_balance)

                # ساخت کد پیگیری یکتا
                tracking = secrets.token_hex(16)

                # ثبت تراکنش در تاریخچه (نوع: withdraw)
                add_transaction(self.current_user_id, "withdraw", amount, "", tracking)

                # آپدیت متغیر داخلی
                self.pool = new_balance

                # نمایش رسید
                self.show_withdraw_ResidVariz(amount, tracking)
            else:

                # ─── کاربر لغو کرد ───
                self.withdraw_error.configure(
                    text="عملیات لغو شد", text_color=("#6B7280", "#9CA3AF")
                )
                self.withdraw_entry.configure(border_color="#2E7D32")

        # ═══════════════════════════════════════════════════════
        # ⚠️ خطای غیرمنتظره
        # ═══════════════════════════════════════════════════════
        except Exception as e:
            self.error(f"خطا در عملیات برداشت: {str(e)}")
            CTkMessagebox(
                title="خطای سیستمی",
                message="مشکلی در سیستم پیش آمده. لطفاً بعداً تلاش کنید.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )
            return

# ═══════════════════════════════════════════════════════════
# 🧾 نمایش رسید برداشت موفق
# ═══════════════════════════════════════════════════════════
    def show_withdraw_ResidVariz(self, pool, tracking):
        """
        رسید برداشت موفق رو نشون می‌ده:
        ✓ آیکون سبز + مبلغ + تاریخ + اطلاعات تراکنش + پشتیبانی
        """

        # پاک کردن همه ویجت‌های صفحه
        for widget in self.root.winfo_children():
            widget.destroy()

        # ─── فونت‌ها ───
        lale = ("Lalezar", 26, "bold")
        lale_zar = ("Lalezar", 28, "bold")
        vazir = ("Vazirmatn", 14)
        vazir2 = ("Vazirmatn", 13)
        vazir3 = ("Vazirmatn", 13, "bold")
        vazir4 = ("Vazirmatn", 11)

        # ─── فریم اصلی ───
        receipt_frame = ctk.CTkFrame(
            self.root, fg_color=("#F5F7FA", "#0A0A0A"), corner_radius=0
        )
        receipt_frame.pack(fill="y", expand=True)

        # ─── دکمه بستن ✕ ───
        close_btn = ctk.CTkButton(
            receipt_frame,
            text="✕",
            font=("Arial", 20, "bold"),
            width=40,
            height=40,
            fg_color="transparent",
            text_color=("#000000", "#FFFFFF"),
            hover=True,
            corner_radius=20,
            command=self.show_withdraw_page,
        )
        close_btn.place(x=350, y=20)
        close_btn.bind("<Enter>", lambda e: close_btn.configure(text_color="#555555"))
        close_btn.bind(
            "<Leave>", lambda e: close_btn.configure(text_color=("#000000", "#FFFFFF"))
        )

        # ─── محتوا ───
        content_frame = ctk.CTkFrame(receipt_frame, fg_color="transparent")
        content_frame.pack(expand=True, padx=30, pady=50)

        # آیکون ✓
        success_icon = ctk.CTkLabel(
            content_frame,
            text="✓",
            font=("Arial", 79, "bold"),
            text_color=("#50CA2A", "#53FC18"),
            width=350,
        )
        success_icon.pack(pady=(0, 10))

        # عنوان «برداشت موفق»
        success_title = ctk.CTkLabel(
            content_frame,
            text="برداشت موفق",
            font=lale,
            text_color=("#50CA2A", "#53FC18"),
        )
        success_title.pack(pady=5)

        # خط جداکننده
        separator = ctk.CTkFrame(content_frame, height=1, fg_color="#333333")
        separator.pack(fill="x", pady=20)

        # مبلغ
        amount_label = ctk.CTkLabel(
            content_frame,
            text=f"{float(pool):,.2f} دلار",
            font=lale_zar,
            text_color=("#50CA2A", "#53FC18"),
        )
        amount_label.pack(pady=10)

        # تاریخ و ساعت
        now = datetime.now()
        date_str = now.strftime("%Y/%m/%d")
        time_str = now.strftime("%H:%M:%S")

        date_label = ctk.CTkLabel(
            content_frame, text=date_str, font=vazir, text_color=("#222222", "#888888")
        )
        date_label.pack()
        time_label = ctk.CTkLabel(
            content_frame, text=time_str, font=vazir, text_color=("#222222", "#888888")
        )
        time_label.pack()

        # خط جداکننده دوم
        separator2 = ctk.CTkFrame(
            content_frame, height=1, fg_color=("#777777", "#333333")
        )
        separator2.pack(fill="x", pady=20)

        # ─── جدول اطلاعات تراکنش ───
        info_box = ctk.CTkFrame(
            content_frame, fg_color=("#D6DADD", "#1A1A1A"), corner_radius=10
        )
        info_box.pack(fill="x", pady=10)

        transactions = [
            ("نوع تراکنش", "برداشت از کیف پول"),
            ("گیرنده", "حساب شما"),
            ("شماره پیگیری", tracking),
            ("وضعیت", "موفق"),
        ]

        for key, value in transactions:
            row_frame = ctk.CTkFrame(info_box, fg_color="transparent")
            row_frame.pack(fill="x", padx=15, pady=8)

            # کلید سمت راست
            key_label = ctk.CTkLabel(
                row_frame, text=key, font=vazir2, text_color=("#222222", "#888888")
            )
            key_label.pack(side="right")

            # مقدار سمت چپ («وضعیت» سبز، بقیه عادی)
            value_color = (
                ("#50CA2A", "#53FC18") if key == "وضعیت" else ("#000000", "#FFFFFF")
            )
            value_label = ctk.CTkLabel(
                row_frame, text=value, font=vazir3, text_color=value_color
            )
            value_label.pack(side="left")

            # خط جداکننده (به جز ردیف آخر)
            if key != "وضعیت":
                line = ctk.CTkFrame(info_box, height=1, fg_color=("#D6DADD", "#2A2A2A"))
                line.pack(fill="x", padx=10)

        # ─── پشتیبانی ───
        support_text = ctk.CTkLabel(
            content_frame,
            text="پشتیبانی: 09123456789",
            font=vazir4,
            text_color="#555555",
        )
        support_text.pack(pady=10)

# ═══════════════════════════════════════════════════════════
# 🔄 صفحه انتقال وجه (کارت به کارت) - ورودی شبا + مبلغ
# ═══════════════════════════════════════════════════════════
    def show_transfer_page(self):
        """
        صفحه‌ی انتقال وجه به شباى کاربر دیگه:
        - نمایش موجودی فعلی
        - ورودی شماره شبای گیرنده + منوی انتخاب کشور
        - ورودی مبلغ + دکمه‌های میانبر
        - دکمه تأیید انتقال
        """

        self.clear_window()

        # ─── فونت‌ها ───
        btn_font = ("Lalezar", 12, "bold")
        vazir = ("Vazirmatn", 15)
        Yek = ("Yekan Bakh", 18, "bold")
        lale_font = ("Lalezar", 20, "bold")
        lal_font = ("Lalezar", 15, "normal")
        gh = ("Lalezar", 16, "bold")
        btn = ("Lalezar", 12, "bold")

        # ─── فریم اصلی ───
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=10,
            width=400,
            border_width=0,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=10,
            border_color=("#D6DADD", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=0, pady=15, fill="y")

        # 🔝 هدر: دکمه بازگشت + عنوان
        self.top_frame = ctk.CTkFrame(self.frame1, fg_color="transparent")
        self.top_frame.pack(fill="x", pady=10, padx=15)

        # ─── دکمه بازگشت (به صفحه اصلی) ───
        self.back_btn = ctk.CTkButton(
            self.top_frame,
            text="← بازگشت",
            font=btn_font,
            width=80,
            height=35,
            border_width=1,
            border_color=("#777777", "#333333"),
            fg_color=("#777777", "#333333"),
            corner_radius=10,
            hover_color="#2E7D32",
            command=self.show_main_page,
        )

        # ⚠️ ۶ بار bind تکراری (مثل بقیه صفحه‌ها)
        self.back_btn.bind(
            "<Button-1>",
            lambda e: self.back_btn.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Button-1>",
            lambda e: self.back_btn.configure(border_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Enter>",
            lambda e: self.back_btn.configure(border_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Leave>",
            lambda e: self.back_btn.configure(border_color=("#777777", "#333333")),
        )
        self.back_btn.bind(
            "<Enter>",
            lambda e: self.back_btn.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Leave>", lambda e: self.back_btn.configure(text_color="#FFFFFF")
        )
        self.back_btn.pack(side="left")
        # __ عنوان __
        self.titel_label = ctk.CTkLabel(
            self.top_frame,
            text="انتقال وجه",
            font=lale_font,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.titel_label.pack(pady=(5, 10), side="right", padx=10)

        self.pool = get_balance(self.current_user_id)

        # 💰 نمایش موجودی کیف پول
        self.balance_frame = ctk.CTkFrame(
            self.frame1, fg_color=("#DEE2E6", "#1A1A1A"), corner_radius=10
        )
        self.balance_frame.pack(pady=20, padx=15, fill="x")
        self.frame_mony = ctk.CTkLabel(
            self.balance_frame,
            text="💳 موجودی کیف پول",
            font=vazir,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.frame_mony.pack(pady=(10, 0))
        self.label_many = ctk.CTkLabel(
            self.balance_frame,
            text=f"${self.pool:,.2f}",
            font=gh,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.label_many.pack(pady=(0, 10))

        # 👤 ورودی شماره شبای گیرنده + منوی کشور
        self.label_girande = ctk.CTkLabel(
            self.frame1,
            text=" :گیرنده👤",
            font=lal_font,
            text_color=("#000000", "#FFFFFF"),
        )
        self.label_girande.pack(anchor="center", padx=15, pady=(0))

        self.frame_entry = ctk.CTkFrame(
            self.frame1, fg_color=("#D6DADD", "#181818"), corner_radius=10
        )
        self.frame_entry.pack(pady=0, padx=5)

        # ورودی شبا (سمت راست فریم)
        self.shaba_entry = ctk.CTkEntry(
            self.frame_entry,
            placeholder_text="شماره شبا گیرنده",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            border_color=("#2E7D32", "#2E7D32"),
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            font=vazir,
            width=280,
            height=40,
            corner_radius=10,
        )

        # ─── لیبل خطا ───
        self.shaba_error = ctk.CTkLabel(
            self.frame1,
            text=" ",
            font=vazir,
            text_color=("#FF1744", "#FF1744"),
            fg_color=("#D6DADD", "#181818"),
            width=15,
            padx=70,
            justify="right",
        )
        self.shaba_error.pack(pady=2, anchor="center", padx=10)
        self.shaba_entry.pack(pady=(0), padx=(0, 5), side="right")
        self.shaba_entry.bind("<KeyRelease>", self.tayid_transfer_iban)

        # ─── منوی انتخاب کشور (برای پر کردن سریع شبا) ───
        self.countries_list = [
            "IR",
            "US",
            "GB",
            "DE",
            "FR",
            "CA",
            "AU",
            "AE",
            "SA",
            "TR",
            "IQ",
            "AF",
            "PK",
            "IN",
            "CN",
            "JP",
            "KR",
            "RU",
            "BR",
            "ZA",
            "EG",
            "IL",
            "CH",
            "SE",
            "NO",
            "DK",
            "NL",
            "BE",
            "AT",
            "ES",
            "IT",
            "GR",
            "NZ",
            "MY",
            "SG",
            "ID",
            "TH",
            "VN",
            "PH",
            "PL",
            "CZ",
        ]

        self.country_menu = ctk.CTkComboBox(
            master=self.frame_entry,
            values=self.countries_list,
            width=70,
            height=40,
            corner_radius=10,
            border_color=("#50CA2A", "#53FC18"),
            button_color=("#50CA2A", "#53FC18"),
            button_hover_color=("#36B010", "#3ECF0E"),
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            dropdown_font=("Arial", 12),
            command=self.insert_hrof, # ← وقتی کشور انتخاب شد، تو شبا بذار
        )
        self.country_menu.set(self.countries_list[0]) # پیش‌فرض: IR
        self.country_menu.pack(pady=(0), padx=(0, 5), side="left")

        # 💵 ورودی مبلغ + دکمه‌های میانبر
        self.label_mablagh = ctk.CTkLabel(
            self.frame1,
            text=" :مبلغ💰",
            font=lal_font,
            corner_radius=10,
            text_color=("#000000", "#FFFFFF"),
        )
        self.label_mablagh.pack(anchor="center", padx=15, pady=(15, 5))
        self.mony_entry = ctk.CTkEntry(
            self.frame1,
            placeholder_text=" مبلغ به دلار:",
            placeholder_text_color=("#1B5E20", "#5A7A5A"),
            border_color=("#2E7D32", "#2E7D32"),
            font=vazir,
            fg_color=("#FAFAFA", "#222222"),
            text_color=("#000000", "#FFFFFF"),
            height=40,
            corner_radius=8,
        )
        self.mony_entry.pack(fill="x", padx=15)
        self.mony_entry.bind("<KeyRelease>", self.tayid_monay)
        self.quick_amount_frame = ctk.CTkFrame(self.frame1, fg_color="transparent")
        self.quick_amount_frame.pack(fill="x", padx=20, pady=5)

        # ⚠️ set_amount پایین‌تر تعریف شده ولی چون lambda موقع کلیک اجرا می‌شه، کار می‌کنه
        quick_values = [50, 100, 200, 500]
        for val in quick_values:
            btn = ctk.CTkButton(
                self.quick_amount_frame,
                text=f"${val}",
                width=60,
                height=30,
                fg_color=("#D1D1D6", "#2C2C2E"),
                text_color=("#000000", "#FFFFFF"),
                hover_color=("#C7C7CC", "#3A3A3C"),
                corner_radius=5,
                command=lambda v=val: set_amount(v),
            )
            btn.pack(side="left", padx=3, expand=True)

        self.mony_error_label = ctk.CTkLabel(
            self.frame1,
            text="  ",
            font=("Vazirmatn", 15),
            text_color=("#FF1744", "#FF1744"),
            fg_color=("#D6DADD", "#181818"),
            width=15,
            padx=70,
            justify="left",
        )
        self.mony_error_label.pack(pady=2, anchor="center", padx=10)

        # 🔘 دکمه تأیید انتقال
        self.confirm_btn = ctk.CTkButton(
            self.frame1,
            text="🔄 تایید انتقال",
            fg_color=("#50CA2A", "#53FC18"),
            hover_color=("#36B010", "#7BFF42"),
            font=("Lalezar", 20),
            border_width=2,
            border_color="#000000",
            text_color="#000000",
            height=50,
            corner_radius=10,
            command=self.click_transfer,
        )
        self.confirm_btn.pack(pady=30, padx=15, fill="x")

        self.transfer_message = ctk.CTkLabel(self.frame1, text="", font=("Arial", 12))
        self.transfer_message.pack(pady=5)

        # ─── تابع کمکی: مقدار رو تو ورودی مبلغ بذار ───
        def set_amount(value):
            self.mony_entry.delete(0, "end")
            self.mony_entry.insert(0, str(value))

# ═══════════════════════════════════════════════════════════
# 🔤 پر کردن خودکار شبا با کد کشور انتخاب‌شده
# ═══════════════════════════════════════════════════════════
    def insert_hrof(self, choice):
        """وقتی کاربر از منوی کشور انتخاب می‌کنه، کد رو تو ورودی شبا می‌ذاره"""
        self.shaba_entry.delete(0, "end")
        self.shaba_entry.insert(0, choice)

# ═══════════════════════════════════════════════════════════
# 💵 اعتبارسنجی مبلغ انتقال (فرمت + موجودی + محدوده)
# ═══════════════════════════════════════════════════════════
    def tayid_monay(self, event=None):
        """
        مثل tayid_withdraw ولی برای صفحه انتقال:
        ✅ خالی نباشه
        ✅ فرمت عددی درست
        ✅ موجودی کافی
        ✅ ۵۰ ≤ مبلغ ≤ ۵۰,۰۰۰,۰۰۰
        """

        mony = self.mony_entry.get()

        # --- قانون ۱: خالی نباشه ---
        if not mony:
            self.mony_error_label.configure(text="مبلغ واریز نمی تواند خالی باشد")
            self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        
        # --- قانون ۲: فرمت درست (فقط عدد، با/بدون اعشار) ---
        elif not match(r"^\d+(?:\.\d+)?$", mony):
            self.mony_error_label.configure(text="فرمت نامعتبراست")
            self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- از اینجا: فرمت درسته، حالا محتوا رو چک کن ---
        else:

            # موجودی فعلی کاربر
            current = get_balance(self.current_user_id)

            # --- قانون ۳: موجودی کافی باشه ---
            if current < float(mony):
                self.mony_error_label.configure(text="موجودی کافی نیست")
                self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- قانون ۴: بیشتر از صفر ---
            elif float(mony) <= 0:
                self.mony_error_label.configure(
                    text="مبلغ واریز باید بیشتر از صفر باشد"
                )
                self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- قانون ۵: حداقل ۵۰ دلار ---
            elif float(mony) < 50:
                self.mony_error_label.configure(text="حداقل مبلغ واریز ۵۰ دلار است")
                self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- قانون ۶: حداکثر ۵۰ میلیون دلار ---
            elif float(mony) > 50000000:
                self.mony_error_label.configure(
                    text="حداکثر مبلغ واریز ۵۰,۰۰۰,۰۰۰ دلار است"
                )
                self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

            # --- معتبر ✅ ---
            else:
                self.mony_error_label.configure(text="")
                self.mony_entry.configure(border_color=("#3CC412", "#53FC18"))
                return True

# ═══════════════════════════════════════════════════════════
# 🏦 اعتبارسنجی شبای گیرنده (فرمت + خودت نباشه)
# ═══════════════════════════════════════════════════════════
    def tayid_transfer_iban(self, event=None):
        """
        بررسی شبای گیرنده:
        ✅ کاربر خودش شبا ثبت کرده باشه (وگرنه نمی‌تونه انتقال بده)
        ✅ خالی نباشه
        ✅ ≤ ۳۴ کاراکتر
        ✅ فقط حروف و اعداد
        ✅ شبای خودش نباشه (انتقال به خود ممنوع)
        ✅ با الگوی کشور بخونه
        """

        shaba = self.shaba_entry.get().replace(" ", "").upper()
        # 📥  خواندن اطلاعات کارت از دیتابیس
        wallet_info = get_wallet_info(self.current_user_id) or {}
        my_iban = wallet_info.get("iban")

        # --- کاربر باید شباى خودش رو ثبت کرده باشه ---
        if not my_iban:
            self.shaba_error.configure(text="لطفاً ابتدا شماره شبا خود را ثبت کنید")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- قانون ۱: خالی نباشه ---
        elif not shaba:
            self.shaba_error.configure(text="شماره شبا نمی تواند خالی باشد")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- طول ≤ ۳۴ ---
        elif len(shaba) > 34:
            self.shaba_error.configure(text="لطفاً شبا را حداکثر ۳۴ رقم وارد کنید")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- فقط حروف و اعداد ---
        elif " " in shaba or search(r"[-!@#$%^&*()+,_.?\":{}|<>]", shaba):
            self.shaba_error.configure(text="شماره شبا علائم نامعتبر دارد")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False

        # --- شبای خودش نباشه (انتقال به خود) ---
        elif my_iban and shaba == my_iban:
            self.shaba_error.configure(text="انتقال به خود")
            self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
            return False
        else:
            # ─── چک با الگوی کشور (مثل tayid_shaba) ───
            country_code = shaba[:2]

            shaba_patterns = {
            # دیکشنری الگوها: کلید = کد کشور، مقدار = Regex مربوطه
                "IR": r"^IR[0-9]{2}[0-9]{22}$",
                "US": r"^US[0-9]{2}[0-9]{10}$",
                "GB": r"^GB[0-9]{2}[A-Z]{4}[0-9]{14}$",
                "DE": r"^DE[0-9]{2}[0-9]{18}$",
                "FR": r"^FR[0-9]{2}[0-9]{10}[A-Z0-9]{11}$",
                "CA": r"^CA[0-9]{2}[0-9]{16}$",
                "AU": r"^AU[0-9]{2}[0-9]{14}$",
                "AE": r"^AE[0-9]{2}[0-9]{19}$",
                "SA": r"^SA[0-9]{2}[0-9]{22}$",
                "TR": r"^TR[0-9]{2}[0-9]{24}$",
                "IQ": r"^IQ[0-9]{2}[A-Z]{4}[0-9]{15}$",
                "AF": r"^AF[0-9]{2}[0-9]{16}$",
                "PK": r"^PK[0-9]{2}[A-Z]{4}[0-9]{16}$",
                "IN": r"^IN[0-9]{2}[0-9]{18}$",
                "CN": r"^CN[0-9]{2}[0-9]{20}$",
                "JP": r"^JP[0-9]{2}[0-9]{18}$",
                "KR": r"^KR[0-9]{2}[0-9]{20}$",
                "RU": r"^RU[0-9]{2}[0-9]{31}$",
                "BR": r"^BR[0-9]{2}[0-9]{23}[A-Z][0-9]{6}$",
                "ZA": r"^ZA[0-9]{2}[0-9]{22}$",
                "EG": r"^EG[0-9]{2}[0-9]{25}$",
                "IL": r"^IL[0-9]{2}[0-9]{19}$",
                "CH": r"^CH[0-9]{2}[0-9]{16}$",
                "SE": r"^SE[0-9]{2}[0-9]{22}$",
                "NO": r"^NO[0-9]{2}[0-9]{13}$",
                "DK": r"^DK[0-9]{2}[0-9]{16}$",
                "NL": r"^NL[0-9]{2}[A-Z]{4}[0-9]{10}$",
                "BE": r"^BE[0-9]{2}[0-9]{14}$",
                "AT": r"^AT[0-9]{2}[0-9]{18}$",
                "ES": r"^ES[0-9]{2}[0-9]{22}$",
                "IT": r"^IT[0-9]{2}[A-Z][0-9]{10}[A-Z0-9]{12}$",
                "GR": r"^GR[0-9]{2}[0-9]{25}$",
                "NZ": r"^NZ[0-9]{2}[0-9]{20}$",
                "MY": r"^MY[0-9]{2}[0-9]{18}$",
                "SG": r"^SG[0-9]{2}[0-9]{17}$",
                "ID": r"^ID[0-9]{2}[0-9]{18}$",
                "TH": r"^TH[0-9]{2}[0-9]{21}$",
                "VN": r"^VN[0-9]{2}[0-9]{18}$",
                "PH": r"^PH[0-9]{2}[0-9]{20}$",
                "PL": r"^PL[0-9]{2}[0-9]{24}$",
                "CZ": r"^CZ[0-9]{2}[0-9]{20}$",
            }

            # ─── اگه کد کشور تو لیست بود، با الگوی خودش چک کن ───
            if country_code in shaba_patterns:

                # ─── فرمت اشتباه برای این کشور ───
                if not fullmatch(shaba_patterns[country_code], shaba):
                    self.shaba_error.configure(text="شماره شبا معتبر نیست")
                    self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
                    return False

                # ─── معتبر ✅ ───
                else:
                    self.shaba_error.configure(text=" ")
                    self.shaba_entry.configure(border_color=("#3CC412", "#53FC18"))
                    return True

            # ─── کد کشور تو لیست نیست (مثل XX, ZZ و...) ───
            else:
                self.shaba_error.configure(text="شماره شبا معتبر نیست")
                self.shaba_entry.configure(border_color=("#FF1744", "#FF1744"))
                return False

# ═══════════════════════════════════════════════════════════
# 🔄 انجام انتقال وجه (چک گیرنده + تأیید + کاهش موجودی + ثبت)
# ═══════════════════════════════════════════════════════════
    def click_transfer(self):
        """
        وقتی کاربر دکمه «تأیید انتقال» رو می‌زنه:
        ۱. اعتبارسنجی مبلغ + شبا
        ۲. چک می‌کنه شبای گیرنده تو سیستم ثبت شده باشه
        ۳. تأیید نهایی از کاربر
        ۴. transfer_funds (کم کردن از فرستنده + اضافه به گیرنده + ثبت)
        ۵. نمایش رسید
        """
        
        vazir = ("Vazirmatn", 15)

        # try/except: اگه دیتابیس خطا داد یا هر مشکل غیرمنتظره‌ای پیش اومد،
        # برنامه نترکه و فقط پیام «خطای سیستمی» نشون بده
        try:

            # ✅ مرحله ۱: اعتبارسنجی مبلغ و شبا
            # هر دو تابع True/False برمی‌گردونن و پیام خطاشون
            mony_ok = self.tayid_monay()
            iban_ok = self.tayid_transfer_iban()

            # اگه یکی از این دو نامعتبر بود → ادامه نده
            if not (mony_ok and iban_ok):
                return

            # گرفتن مقدار مبلغ (تبدیل به عدد اعشاری)
            amount = float(self.mony_entry.get())

            # گرفتن شبای گیرنده + حذف فاصله‌ها + بزرگ کردن حروف
            receiver_iban = self.shaba_entry.get().replace(" ", "").upper()

            # 🚫 مرحله ۲: چک می‌کنه گیرنده تو سیستم ثبت‌نام کرده باشه
            # is_iban_registered از Wallet_data میاد
            # True یعنی این شبا تو دیتابیس وجود داره (کاربری داره)
            if not is_iban_registered(receiver_iban):
                CTkMessagebox(
                    title="خطا",
                    message="شماره شبا گیرنده در سیستم ثبت نشده است.\nابتدا گیرنده باید شماره شبا خود را در مدیریت حساب ثبت کند.",
                    icon="cancel",
                    option_1="باشه",
                    fg_color=("#D6DADD", "#181818"),
                    bg_color=("#E2E6EA", "#0A0A0A"),
                    button_color=("#D32F2F", "#D32F2F"),
                    button_hover_color="#B71C1C",
                    corner_radius=15,
                    width=400,
                    height=220,
                    text_color=("#000000", "#FFFFFF"),
                    title_color=("#3CC412", "#53FC18"),
                    font=vazir,
                )
                return

            # ❓ مرحله ۳: تأیید نهایی از کاربر
            confirm_msg = CTkMessagebox(
                title="تأیید انتقال وجه",
                message=f"آیا از انتقال {amount:,.2f} دلار به شبا {receiver_iban} مطمئن هستید؟",
                icon="question",
                option_1="بله",
                option_2="خیر",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color="#50CA2A",
                button_hover_color=("#36B010", "#3CC412"),
                button_text_color=("#FFFFFF", "#000000"),
                cancel_button_color="#444444",  # دکمه خیر خاکستری
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color="#53FC18",
                font=vazir,
            )

            # ✅ کاربر «بله» زد → انجام انتقال
            if confirm_msg.get() == "بله":

                # transfer_funds از Wallet_data: یه تراکنش کامل انجام می‌ده
                # (کم کردن از فرستنده + اضافه به گیرنده + ثبت در تاریخچه)
                # خروجی ۴تایی: موفق؟ / پیام / موجودی جدید / کد پیگیری
                success, msg, new_balance, tracking = transfer_funds(
                    self.current_user_id, receiver_iban, amount, self.current_username
                )

                if success:
                    # ─── موفق ✅ ───
                    self.pool = new_balance

                    # آپدیت موجودی نمایش‌داده‌شده تو صفحه
                    self.label_many.configure(text=f"${self.pool:,.2f}")

                    # نمایش رسید انتقال
                    self.show_transfer_ResidVariz(receiver_iban, amount, tracking)
                else:

                    # ─── ناموفق (مثلاً موجودی کافی نبود) ───
                    self.mony_error_label.configure(
                        text="عملیات ناموفق بود. لطفاً دوباره تلاش کنید.",
                        text_color=("#FF1744", "#FF1744"),
                    )
                    self.mony_entry.configure(border_color=("#FF1744", "#FF1744"))
            else:

                # 🚫 کاربر «خیر» زد → لغو
                self.mony_error_label.configure(
                    text="عملیات لغو شد", text_color=("#6B7280", "#9CA3AF")
                )

                # برگردوندن رنگ حاشیه‌ها به حالت عادی
                self.mony_entry.configure(border_color="#2E7D32")
                self.shaba_entry.configure(border_color="#2E7D32")

        # ⚠️ خطای غیرمنتظره (مثلاً قطع اتصال دیتابیس)
        except Exception as e:
            print(str(e))

            # ثبت خطا در فایل error.txt
            self.error(f" خطا در عملیات کارت به کارت: {str(e)}")

            # پیام مهربون به کاربر (جزئیات فنی رو نشون نده)
            CTkMessagebox(
                title="خطای سیستمی",
                message="مشکلی در سیستم پیش آمده. لطفاً بعداً تلاش کنید.",
                icon="cancel",
                option_1="باشه",
                fg_color=("#D6DADD", "#181818"),
                bg_color=("#E2E6EA", "#0A0A0A"),
                button_color=("#F44336", "#D32F2F"),
                button_hover_color="#B71C1C",
                corner_radius=15,
                width=380,
                height=200,
                text_color=("#000000", "#FFFFFF"),
                title_color=("#3CC412", "#53FC18"),
                font=vazir,
            )
            return

# ═══════════════════════════════════════════════════════════
# 🧾 رسید انتقال موفق (شامل شبای گیرنده + مبلغ + کد پیگیری)
# ═══════════════════════════════════════════════════════════
    def show_transfer_ResidVariz(self, shaba, pool, tracking):
        """
        رسید انتقال موفق رو نشون می‌ده:
        ✓ آیکون سبز بزرگ
        ✓ مبلغ انتقالی
        ✓ شبای گیرنده
        ✓ تاریخ و ساعت
        ✓ اطلاعات تراکنش (نوع، مبلغ، کد پیگیری، وضعیت)
        ✓ شماره پشتیبانی

        ⚠️ ترتیب پارامترها: (shaba, pool, tracking)
        (با بقیه رسیدها فرق داره — اونجا (pool, tracking) بود)
        """

        # ─── پاک کردن همه ویجت‌های صفحه ───
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # ─── فونت‌ها ───
        lale = ("Lalezar", 26, "bold")
        lale_zar = ("Lalezar", 28, "bold")
        vazir = ("Vazirmatn", 14)
        vazir2 = ("Vazirmatn", 13)
        vazir3 = ("Vazirmatn", 13, "bold")
        vazir4 = ("Vazirmatn", 11)

        # ─── فریم اصلی رسید ───
        receipt_frame = ctk.CTkFrame(
            self.root, fg_color=("#F5F7FA", "#0A0A0A"), corner_radius=0
        )
        receipt_frame.pack(fill="y", expand=True)

        # ─── دکمه بستن ✕ (بالا گوشه) ───
        close_btn = ctk.CTkButton(
            receipt_frame,
            text="✕",
            font=("Arial", 20, "bold"),
            width=40,
            height=40,
            fg_color="transparent",
            text_color=("#000000", "#FFFFFF"),
            hover=True,
            corner_radius=20,
            command=self.show_transfer_page,# برگشت به صفحه انتقال
        )
        close_btn.place(x=350, y=20)

        # افکت هاور: موقع رفتن ماوس، رنگ ✕ خاکستری روشن شه
        close_btn.bind("<Enter>", lambda e: close_btn.configure(text_color="#555555"))
        close_btn.bind(
            "<Leave>", lambda e: close_btn.configure(text_color=("#000000", "#FFFFFF"))
        )

        # ─── فریم محتوا (وسط صفحه) ───
        content_frame = ctk.CTkFrame(receipt_frame, fg_color="transparent")
        content_frame.pack(expand=True, padx=30, pady=50)

        # ─── آیکون ✓ بزرگ سبز ───
        success_icon = ctk.CTkLabel(
            content_frame,
            text="✓",
            font=("Arial", 79, "bold"),
            text_color=("#50CA2A", "#53FC18"),
            width=350,
        )
        success_icon.pack(pady=(0, 10))

        # ─── عنوان «انتقال وجه موفق» ───
        success_title = ctk.CTkLabel(
            content_frame,
            text="انتقال وجه موفق",
            font=lale,
            text_color=("#50CA2A", "#53FC18"),
        )
        success_title.pack(pady=5)

        # ─── خط جداکننده ───
        separator = ctk.CTkFrame(
            content_frame, height=1, fg_color=("#777777", "#333333")
        )
        separator.pack(fill="x", pady=20)

        # ─── مبلغ انتقالی (بزرگ و پررنگ) ───
        amount_label = ctk.CTkLabel(
            content_frame,
            text=f"{float(pool):,.2f} دلار",
            font=lale_zar,
            text_color=("#50CA2A", "#53FC18"),
        )
        amount_label.pack(pady=10)

        # ─── شبای گیرنده ───
        shaba_label = ctk.CTkLabel(
            content_frame,
            text=f"گیرنده: {shaba}",
            font=vazir,
            text_color=("#2E7D32", "#A5D6A7"),
        )
        shaba_label.pack(pady=5)

        # ─── تاریخ و ساعت (لحظه‌ی الان) ───
        now = datetime.now()
        date_str = now.strftime("%Y/%m/%d")
        time_str = now.strftime("%H:%M:%S")

        date_label = ctk.CTkLabel(
            content_frame, text=date_str, font=vazir, text_color=("#222222", "#888888")
        )
        date_label.pack()
        time_label = ctk.CTkLabel(
            content_frame, text=time_str, font=vazir, text_color=("#222222", "#888888")
        )
        time_label.pack()

        # ─── خط جداکننده دوم ───
        separator2 = ctk.CTkFrame(
            content_frame, height=1, fg_color=("#777777", "#333333")
        )
        separator2.pack(fill="x", pady=20)

        # ─── جدول اطلاعات تراکنش ───
        info_box = ctk.CTkFrame(
            content_frame, fg_color=("#D6DADD", "#1A1A1A"), corner_radius=10
        )
        info_box.pack(fill="x", pady=8)

        # لیست (کلید، مقدار) برای هر ردیف
        transactions = [
            ("نوع تراکنش", "انتقال وجه"),
            ("مبلغ", f"{int(float(pool)):,} دلار"),
            ("شماره پیگیری", tracking),
            ("وضعیت", "موفق"),
        ]

        # ─── ساخت ردیف‌ها به صورت حلقه ───
        for key, value in transactions:
            row_frame = ctk.CTkFrame(info_box, fg_color="transparent")
            row_frame.pack(fill="x", padx=15, pady=5)

            # کلید سمت راست (خاکستری)
            key_label = ctk.CTkLabel(
                row_frame, text=key, font=vazir2, text_color=("#222222", "#888888")
            )
            key_label.pack(side="right")

            # مقدار سمت چپ
            # اگه «وضعیت» بود سبز، بقیه سفید/مشکی
            value_color = (
                ("#50CA2A", "#53FC18") if key == "وضعیت" else ("#000000", "#FFFFFF")
            )
            if key == "موجودی جدید":
                value_color = ("#50CA2A", "#53FC18")
            value_label = ctk.CTkLabel(
                row_frame, text=value, font=vazir3, text_color=value_color
            )
            value_label.pack(side="left")

            # ─── خط جداکننده بین ردیف‌ها (به جز ردیف آخر) ───
            if key != "وضعیت":
                line = ctk.CTkFrame(info_box, height=1, fg_color=("#D6DADD", "#2A2A2A"))
                line.pack(fill="x", padx=10)

        # ─── شماره پشتیبانی (پایین صفحه) ───
        support_text = ctk.CTkLabel(
            content_frame,
            text="پشتیبانی: 09123456789",
            font=vazir4,
            text_color="#555555",
        )
        support_text.pack(pady=10)

# ═══════════════════════════════════════════════════════════
# 📜 صفحه تاریخچه تراکنش‌ها (لیست کامل واریز/برداشت/انتقال/دریافت)
# ═══════════════════════════════════════════════════════════
    def show_history_page(self):
        """
        تاریخچه‌ی کامل تراکنش‌های کاربر رو نشون می‌ده:
        💰 واریز (سبز، علامت +)
        💸 برداشت (قرمز، علامت -)
        🔄 انتقال (قرمز، علامت -)
        📥 دریافت (سبز، علامت +)

        اگه هیچ تراکنشی نباشه، پیام «هیچ تراکنشی یافت نشد» نشون داده می‌شه.
        """

        # ─── پاک کردن صفحه قبلی ───
        self.clear_window()

        # ─── فونت‌ها ───
        btn_font = ("Lalezar", 12, "bold")
        titel_font = ("Lalezar", 20, "bold")
        vazir1 = ("Vazirmatn", 14)
        vazir2 = ("Vazirmatn", 9)
        vazir3 = ("Vazirmatn", 10)
        lale = ("Lalezar", 12)
        lale_zar = ("Lalezar", 14, "bold")

        # 🗂 ساختار فریم‌ها
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=0,
            width=400,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#E2E6EA", "#181818"),
            corner_radius=10,
            border_color=("#E2E6EA", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=0, pady=15, fill="y")

        # 🔝 هدر: دکمه بازگشت + عنوان
        self.top_frame = ctk.CTkFrame(
            master=self.frame1, fg_color=("#E2E6EA", "#181818"), corner_radius=10
        )
        self.top_frame.pack(pady=10, fill="x", side="top")

        # ─── دکمه بازگشت به صفحه اصلی ───
        self.button_bazgash = ctk.CTkButton(
            master=self.top_frame,
            text="← بازگشت",
            font=btn_font,
            width=80,
            height=35,
            border_width=1,
            border_color=("#777777", "#333333"),
            text_color="#FFFFFF",
            hover_color="#444444",
            fg_color=("#777777", "#333333"),
            corner_radius=10,
            command=self.show_main_page,
        )
        self.button_bazgash.pack(side="left", padx=10)

        # افکت هاور: کلیک و ورود ماوس → سبز، خروج → سفید
        self.button_bazgash.bind(
            "<Button-1>",
            lambda e: self.button_bazgash.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.button_bazgash.bind(
            "<Button-1>",
            lambda e: self.button_bazgash.configure(
                border_color=("#50CA2A", "#53FC18")
            ),
        )
        self.button_bazgash.bind(
            "<Enter>",
            lambda e: self.button_bazgash.configure(
                border_color=("#50CA2A", "#53FC18")
            ),
        )
        self.button_bazgash.bind(
            "<Leave>",
            lambda e: self.button_bazgash.configure(
                border_color=("#777777", "#333333")
            ),
        )
        self.button_bazgash.bind(
            "<Enter>",
            lambda e: self.button_bazgash.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.button_bazgash.bind(
            "<Leave>", lambda e: self.button_bazgash.configure(text_color="#FFFFFF")
        )

        # ─── عنوان «تاریخچه تراکنش ها» ───
        self.history_label = ctk.CTkLabel(
            master=self.top_frame,
            text="تاریخچه تراکنش ها ",
            font=titel_font,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.history_label.pack(pady=(5, 10), side="right", padx=10)

        # 📥 گرفتن تراکنش‌ها از دیتابیس
        # ═══════════════════════════════════════════════════════
        # get_user_transactions برمی‌گردونه: لیست تاپل‌های
        # (typ, amt, dest, track, date)
        #   typ   = نوع تراکنش (deposit/withdraw/transfer/receive)
        #   amt   = مبلغ
        #   dest  = مقصد (برای انتقال، خالی برای بقیه)
        #   track = کد پیگیری
        #   date  = تاریخ
        rows = get_user_transactions(self.current_user_id)

        # ─── فریم قابل اسکرول برای لیست تراکنش‌ها ───
        self.history_frame = ctk.CTkScrollableFrame(
            self.frame1, fg_color=("#FAFAFA", "#222222"), width=350, height=400
        )
        self.history_frame.pack(fill="both", expand=True, pady=10, padx=10)

        # 📋 حالت ۱: هیچ تراکنشی نیست
        if not rows:
            ctk.CTkLabel(
                self.history_frame,
                text="هیچ تراکنشی یافت نشد",
                font=vazir1,
                text_color=("#222222", "#888888"),
            ).pack(pady=50)

        # 📋 حالت ۲: نمایش هر تراکنش
        else:

            # حلقه روی هر تراکنش
            for typ, amt, dest, track, date in rows:

                # ─── انتخاب آیکون بر اساس نوع تراکنش ───
                # deposit  → 💰 واریز
                # withdraw → 💸 برداشت
                # transfer → 🔄 انتقال
                # بقیه (receive) → 📥 دریافت
                icon = (
                    "💰"
                    if typ == "deposit"
                    else (
                        "💸"
                        if typ == "withdraw"
                        else "🔄" if typ == "transfer" else "📥"
                    )
                )

                # ─── رنگ بر اساس ورودی/خروجی ───
                # واریز و دریافت → سبز (پول اومده)
                # برداشت و انتقال → قرمز (پول رفته)
                color = (
                    ("#50CA2A", "#53FC18")
                    if typ in ("deposit", "receive")
                    else "#FF1744"
                )

                # ─── - علامت + یا  ───
                sign = "+" if typ in ("deposit", "receive") else "-"
                self.frame = ctk.CTkFrame(
                    self.history_frame, fg_color=("#D6DADD", "#1A1A1A"), corner_radius=8
                )
                self.frame.pack(fill="x", pady=5, padx=5)

                # ─── کارت هر تراکنش ───
                self.frame_tyoe = ctk.CTkFrame(
                    self.frame, fg_color=("#D6DADD", "#1A1A1A"), corner_radius=8
                )
                self.frame_tyoe.pack(fill="x", pady=5, padx=5)

                # ─── ردیف بالای کارت: آیکون+نوع (چپ) و تاریخ (راست) ───
                self.label_type = ctk.CTkLabel(
                    self.frame_tyoe, text=f"{icon} {typ}", font=lale, text_color=color
                )
                self.label_type.pack(side="left", padx=10)
                self.tarikh = ctk.CTkLabel(
                    self.frame_tyoe, text=date, font=vazir2, text_color="#555555"
                )
                self.tarikh.pack(side="right", padx=10, pady=5)

                # ─── مبلغ با علامت و رنگ ───
                self.mablagh = ctk.CTkLabel(
                    self.frame,
                    text=f"{sign}${amt:,.2f}",
                    font=lale_zar,
                    text_color=color,
                )
                self.mablagh.pack(padx=10)

                # ─── مقصد (فقط برای انتقال — اگه dest خالی نباشه) ───
                if dest:
                    self.maghsad = ctk.CTkLabel(
                        self.frame, text=f"{dest}", font=vazir3, text_color="#777777"
                    )
                    self.maghsad.pack(padx=10)
                    
# ═══════════════════════════════════════════════════════════
# 📊 صفحه آمار (نمودار درآمد/هزینه + کارت‌های جمع‌بندی)
# ═══════════════════════════════════════════════════════════
    def show_amar_page(self):
        """
        صفحه آمار شامل:
        - نمودار میله‌ای درآمد و هزینه (۶ ماهه)
        - کارت درآمد کل (سبز، سمت چپ)
        - کارت هزینه کل (قرمز، سمت راست)
        - دکمه‌ی تغییر نیم‌سال (اول ↔ دوم)
        """
        # پاک کردن صفحه قبلی
        self.clear_window()

        # ─── فونت‌ها ───
        vazir = ("Vazirmatn", 12)              
        lale_font = ("Lalezar", 16, "bold")    
        titel_font = ("Lalezar", 20, "bold")
        label_font = ("Lalezar", 15)
        btn_font = ("Lalezar", 12, "bold")
        button_font = ("Lalezar", 12)

        # 🗂 ساختار فریم‌ها
        self.Frame = ctk.CTkFrame(
            master=self.root,
            fg_color=("#F5F7FA", "#0A0A0A"),
            corner_radius=0,
            width=400,
        )
        self.Frame.pack(pady=0, padx=0, fill="both", expand=True)

        self.frame1 = ctk.CTkFrame(
            master=self.Frame,
            fg_color=("#D6DADD", "#181818"),
            corner_radius=10,
            border_color=("#D6DADD", "#181818"),
            border_width=5,
        )
        self.frame1.pack(expand=True, padx=10, pady=10, fill="y")

        # 🔝 هدر: دکمه بازگشت + عنوان «آمار»
        self.top_frame = ctk.CTkFrame(self.frame1, fg_color="transparent")
        self.top_frame.pack(pady=10, fill="x", padx=10)

        # ─── دکمه بازگشت به صفحه اصلی ───
        self.back_btn = ctk.CTkButton(
            self.top_frame,
            text="← بازگشت",
            font=btn_font,
            width=80,
            height=35,
            border_width=1,
            border_color=("#777777", "#333333"),
            fg_color=("#777777", "#333333"),
            corner_radius=10,
            hover_color="#444444",
            command=self.show_main_page,
        )
        # افکت هاور: کلیک و ورود ماوس → سبز، خروج → سفید
        # ⚠️ این ۶ بار bind عملاً تکراریه
        self.back_btn.bind(
            "<Button-1>",
            lambda e: self.back_btn.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Button-1>",
            lambda e: self.back_btn.configure(border_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Enter>",
            lambda e: self.back_btn.configure(border_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Leave>",
            lambda e: self.back_btn.configure(border_color=("#777777", "#333333")),
        )
        self.back_btn.bind(
            "<Enter>",
            lambda e: self.back_btn.configure(text_color=("#50CA2A", "#53FC18")),
        )
        self.back_btn.bind(
            "<Leave>", lambda e: self.back_btn.configure(text_color="#FFFFFF")
        )
        self.back_btn.pack(side="left")

        # ─── عنوان «آمار» ───
        self.amar_label = ctk.CTkLabel(
            self.top_frame,
            text="آمار ",
            font=titel_font,
            text_color=("#50CA2A", "#53FC18"),
        )
        self.amar_label.pack(side="right", padx=10)

        # 🔄 دکمه تغییر نیم‌سال
        # کاربر با زدن این دکمه بین نیم‌سال اول و دوم جابه‌جا می‌شه
        self.toggle_btn = ctk.CTkButton(
            self.frame1,
            text="نیم سال دوم ▶",
            width=120,
            font=button_font,
            fg_color=("#50CA2A", "#53FC18"),
            hover_color=("#36B010", "#3CC412"),
            text_color=("#ffffff", "#000000"),
            command=self.toggle_stat_period,
        )
        self.toggle_btn.pack(pady=(0, 10))

        # 📈 فریم نمودار (جای خالی — بعداً update پر می‌کنه)
        self.chart_frame = ctk.CTkFrame(self.frame1, fg_color="transparent")
        self.chart_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # CTkLabel که عکس نمودار رو نمایش می‌ده
        self.chart_label = ctk.CTkLabel(self.chart_frame, text="")
        self.chart_label.pack(fill="both", expand=True)

        # 💳 دو کارت جمع‌بندی (درآمد / هزینه)
        self.cards_frame = ctk.CTkFrame(self.frame1, fg_color="transparent")
        self.cards_frame.pack(fill="x", padx=10, pady=(10, 20))

        # ─── کارت درآمد (سبز، سمت چپ) ───
        self.income_card = ctk.CTkFrame(
            self.cards_frame,
            fg_color=("#50CA2A", "#53FC18"),
            height=100,
            corner_radius=15,
        )
        self.income_card.pack(side="left", fill="x", expand=True, padx=(0, 5))

        ctk.CTkLabel(
            self.income_card,
            text="💰 درآمد کل",
            font=label_font,
            text_color=("#ffffff", "#000000"),
        ).pack(pady=(10, 0))

        # مقدار درآمد (بعداً با update_statistics_chart پر می‌شه)
        self.income_total_label = ctk.CTkLabel(
            self.income_card,
            text="$0",
            font=("Lalezar", 18, "bold"),
            text_color=("#ffffff", "#000000"),
        )
        self.income_total_label.pack(pady=5)

        # ─── کارت هزینه (قرمز، سمت راست) ───
        self.expense_card = ctk.CTkFrame(
            self.cards_frame,
            fg_color=("#FF1744", "#FF1744"),
            height=100,
            corner_radius=15,
        )
        self.expense_card.pack(side="right", fill="x", expand=True, padx=(5, 0))

        ctk.CTkLabel(
            self.expense_card,
            text="💸 هزینه کل",
            font=label_font,
            text_color=("#ffffff", "#000000"),
        ).pack(pady=(10, 0))

        # مقدار هزینه (بعداً با update_statistics_chart پر می‌شه)
        self.expense_total_label = ctk.CTkLabel(
            self.expense_card,
            text="$0",
            font=("Lalezar", 18, "bold"),
            text_color=("#ffffff", "#000000"),
        )
        self.expense_total_label.pack(pady=5)

        # 🎬 شروع: سال جاری + نیم‌سال اول + رسم نمودار
        self.current_year = datetime.now().year
        self.current_period = "first_6"
        self.update_statistics_chart()

# ═══════════════════════════════════════════════════════════
# 📊 رسم نمودار درآمد و هزینه با matplotlib
# ═══════════════════════════════════════════════════════════
    def update_statistics_chart(self):
        """
        نمودار میله‌ای درآمد و هزینه رو رسم می‌کنه:
          ۱. گرفتن داده از دیتابیس (get_monthly_stats)
          ۲. آپدیت کارت‌های جمع‌بندی (درآمد کل / هزینه کل)
          ۳. ساخت نمودار با matplotlib
          ۴. تبدیل نمودار به عکس و نمایش تو CTkLabel
        """
        # 1. دریافت داده‌های واقعی از دیتابیس
        # get_monthly_stats سه لیست برمی‌گردونه: ماه‌ها، درآمدها، هزینه‌ها
        months, incomes, expenses = get_monthly_stats(
            self.current_user_id, self.current_year, self.current_period
        )

        # 2. به‌روزرسانی کارت‌های پایین
        # sum() = جمع همه اعداد لیست
        total_income = sum(incomes)
        total_expense = sum(expenses)
        self.income_total_label.configure(text=f"${total_income:,.2f}")
        self.expense_total_label.configure(text=f"${total_expense:,.2f}")

        # 3. رسم نمودار
        # تنظیم رنگ‌ها بر اساس تم فعلی (روشن/تیره)
        theme = ctk.get_appearance_mode()
        label_color = "white" if theme == "Dark" else "black"
        bg_color = "#D6DADD" if theme == "Light" else "#181818"

        fig, ax = plt.subplots(figsize=(5, 3), dpi=90)
        fig.patch.set_facecolor(bg_color)
        ax.set_facecolor(bg_color)

        # x = موقعیت افقی هر گروه میله (۰، ۱، ۲، ...)
        x = np.arange(len(months))
        # width = عرض هر میله
        width = 0.35

        # انتخاب رنگ بر اساس تم
        is_dark = ctk.get_appearance_mode() == "Dark"
        if is_dark:
            income_color = "#53FC18"
            expense_color = "#FF1744"
        else:
            income_color = "#50CA2A"
            expense_color = "#FF1744"

        ax.bar(x - width / 2, incomes, width, label="Income", color=income_color)
        ax.bar(
            x + width / 2, expenses, width, label="Expense", color=expense_color
        )  # میله ها

        # تنظیم برچسب‌های محور افقی (اسم ماه‌ها)
        ax.set_xticks(x)
        ax.set_xticklabels(months, fontsize=10, color=label_color)  # ماه

        # بلندترین مقدار (برای تعیین محدوده محور Y)
        max_val = max(max(incomes), max(expenses)) if incomes and expenses else 0

        # اگر داده‌ای وجود ندارد (max_val == 0)، محدوده پیش‌فرض 0 تا 1000 را اعمال کن
        if max_val == 0:
            ax.set_ylim(0, 1000)
        else:
            ax.set_ylim(0, max_val * 1.2)

        # حذف کادرهای اضافه (بالا، راست، چپ)
        # فقط خط پایین می‌مونه
        ax.tick_params(colors=label_color, axis="y")
        ax.grid(axis="y", linestyle="--", alpha=0.3, color="gray")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_color(label_color)

        ax.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.15),# موقعیت زیر نمودار
            ncol=2,
            frameon=False,
            fontsize=9,
            labelcolor=label_color,
        )

        # 4. تبدیل به تصویر
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight")
        buf.seek(0)
        pil_img = Image.open(buf)  # تبدیل به عکس با Pillow

        # تبدیل به CTkImage برای نمایش تو CTkLabel
        img_size = (350, 200)
        ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=img_size)
        self.chart_label.configure(image=ctk_img)
        # آزادسازی حافظه — بدون این، بعد از چند بار رسم، حافظه پر می‌شه
        plt.close(fig)
    # ═══════════════════════════════════════════════════════════
    # 🔄 تغییر بین نیم‌سال اول و دوم
    # ═══════════════════════════════════════════════════════════
    def toggle_stat_period(self):
        """
        نیم‌سال رو عوض می‌کنه (اول ↔ دوم) و نمودار رو دوباره رسم می‌کنه:
        - current_period = "first_6"  → نیم‌سال اول (۶ ماه اول)
        - current_period = "second_6" → نیم‌سال دوم (۶ ماه دوم)
        """

        if self.current_period == "first_6":
            # نیم‌سال اول بود → برو دوم
            self.current_period = "second_6"
            self.toggle_btn.configure(text="◀  نیم سال اول")
        else:
            # نیم‌سال دوم بود → برگرد اول
            self.current_period = "first_6"
            self.toggle_btn.configure(text="نیم سال دوم ▶")

        # دوباره نمودار رو رسم کن
        self.update_statistics_chart()


# ═══════════════════════════════════════════════════════════
# 🚀 نقطه شروع برنامه (اجرا فقط اگه این فایل مستقیم اجرا بشه)
# ═══════════════════════════════════════════════════════════
if __name__ == "__main__":
    """
    اگه این فایل رو مستقیم اجرا کنی (python ZomorrodCard.py):
      ۱. یه پنجره‌ی CTk می‌سازه
      ۲. یه نمونه از کلاس Wallet می‌سازه (برنامه شروع می‌شه)
      ۳. برنامه رو تا وقتی پنجره بسته نشده زنده نگه می‌داره

    چرا این شرط؟
    چون اگه این فایل از یه فایل دیگه import بشه،
    app.mainloop() اجرا نمی‌شه (وگرنه برنامه‌ها به هم می‌ریزن).
    """
    app = ctk.CTk()
    page1 = Wallet(root=app)
    app.mainloop()


# IR120130000000123456789001
# IR001234567890123456789011
# DE89370400440532013000
# FR0012345678901234567890A
# CA001234567890123433
# AU0012345678901298
# AE001234567890123456768
# SA001234567890123456789089
# TR00123456789012345678901209
# IQ00ABCD123456789012345
# AF001234567890123412
# PK00ABCD1234567890123456
# IN00123456789012345678
# EG001234567890123456789012345
# IT00A1234567890A12345678901
# IL001234567890123456789
