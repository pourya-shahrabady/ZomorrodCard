<!-- ═══════════════════════════════════════════════════════════ -->
<!--                        HEADER                              -->
<!-- ═══════════════════════════════════════════════════════════ -->

<div align="center">

<img src="./bank-card-security.png" alt="ZomorrodCard Logo" width="120" height="120"/>

# 💳 ZomorrodCard

### زمردکارت — کیف پول دیجیتال با رابط گرافیکی مدرن

**A modern desktop digital wallet built with Python & CustomTkinter**

[![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-6.0+-1f6feb?style=for-the-badge&logo=python&logoColor=white)](https://github.com/TomSchimansky/CustomTkinter)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](./LICENSE)

[![Status](https://img.shields.io/badge/Status-Active-22c55e?style=flat-square)]()
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-6b7280?style=flat-square)]()
[![Language](https://img.shields.io/badge/Language-Persian%20%7C%20English-6b7280?style=flat-square)]()

<br/>

[امکانات](#-امکانات) · [نصب](#-نصب-و-راه-اندازی) · [استفاده](#-نحوه-استفاده) · [ساختار](#-ساختار-پروژه)

</div>

---

## 🌟 درباره پروژه

**ZomorrodCard** یک اپلیکیشن دسکتاپ برای مدیریت کیف پول دیجیتال است که با تمرکز بر **امنیت**، **تجربه کاربری** و **ظاهر مدرن** طراحی شده. این پروژه با استفاده از `Python` و `CustomTkinter` ساخته شده و اطلاعات را به‌صورت محلی در دیتابیس `SQLite` ذخیره می‌کند — بدون نیاز به سرور یا اتصال اینترنت.

> 💡 **فلسفه پروژه:** یک نمونهٔ کامل و قابل یادگیری از طراحی رابط کاربری مدرن، اعتبارسنجی داده، و مدیریت دیتابیس برای توسعه‌دهندگان فارسی‌زبان.

---

## ✨ امکانات

<table>
<tr>
<td width="50%" valign="top">

### 🔐 امنیت و احراز هویت
- ثبت‌نام و ورود با اعتبارسنجی کامل
- هش رمز عبور با `SHA-256`
- اعتبارسنجی نام کاربری (طول، الگو، تکراری نبودن)
- قوانین رمز عبور قوی (حداقل ۸ کاراکتر، حروف بزرگ/کوچک، عدد، کاراکتر خاص)
- جلوگیری از پیام‌های افشاگر اطلاعات

</td>
<td width="50%" valign="top">

### 💰 مدیریت کیف پول
- نمایش موجودی به‌صورت لحظه‌ای
- واریز و برداشت وجه
- انتقال بین کاربران با کد پیگیری یکتا
- تاریخچه کامل تراکنش‌ها
- پشتیبانی از ارقام اعشاری با قالب‌بندی `$1,234.56`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 💳 کارت بانکی گرافیکی
- کارت طراحی‌شده با آیکون و برندینگ
- قابلیت مخفی/نمایش شبا، CVV، تاریخ انقضا
- اعتبارسنجی شبا برای **۴۲ کشور**
- ثبت یک‌باره شبا با تأیید نهایی

</td>
<td width="50%" valign="top">

### 🎨 رابط کاربری
- تم روشن و تیره، قابل تغییر
- پشتیبانی از فونت‌های فارسی (وزیرمتن، لاله‌زار)
- طراحی واکنش‌گرا و منسجم
- پیام‌های کاربرپسند با `CTkMessagebox`

</td>
</tr>
</table>

---

## 📸 نگاهی به برنامه

<div align="center">

### 🔐 صفحهٔ ورود و ثبت‌نام

<img src="./screenshots/login.png" alt="صفحه ورود" width="400"/>

<br/><br/>

### 🏠 صفحهٔ اصلی — تم تیره

<img src="./screenshots/main-dark.png" alt="صفحه اصلی تم تیره" width="400"/>

<br/><br/>

### ☀️ صفحهٔ اصلی — تم روشن

<img src="./screenshots/main-light.png" alt="صفحه اصلی تم روشن" width="400"/>

<br/><br/>

### 👁 نمایش اطلاعات کارت

<img src="./screenshots/card-visible.png" alt="نمایش اطلاعات کارت" width="400"/>

<br/><br/>

### ⚙️ مدیریت حساب

<img src="./screenshots/manage.png" alt="مدیریت حساب" width="400"/>

<br/><br/>

### 📊 آمار و نمودار

<img src="./screenshots/amar.png" alt="صفحه آمار" width="400"/>

</div>

---

## 🛠 پشتهٔ فناوری

<div align="center">

| لایه | فناوری | نسخه |
|:---:|:---|:---:|
| **زبان** | Python | `3.14+` |
| **رابط کاربری** | CustomTkinter | `6.0+` |
| **پیام‌باکس** | CTkMessagebox | `2.7+` |
| **دیتابیس** | SQLite | `3.x` |
| **نمودارها** | Matplotlib | `3.11+` |
| **پردازش تصویر** | Pillow (PIL) | `12.3+` |
| **محاسبات عددی** | NumPy | `2.5+` |

</div>

---

## 🚀 نصب و راه‌اندازی

### پیش‌نیازها

- [Python 3.14](https://www.python.org/downloads/) یا بالاتر
- [Git](https://git-scm.com/downloads) (اختیاری، برای کلون)

### مراحل نصب

<table>
<tr>
<td width="33%" valign="top">

**۱. دریافت پروژه**

```bash
git clone https://github.com/pourya-shahrabady/ZomorrodCard.git


```bash
cd ZomorrodCard
```

</td>
<td width="33%" valign="top">

**۲. نصب وابستگی‌ها**

```bash
pip install -r requirements.txt
```

یا محیط مجازی:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

</td>
<td width="33%" valign="top">

**۳. اجرا**

```bash
python ZomorrodCard.py
```

✅ برنامه باز می‌شود!

</td>
</tr>
</table>

### نصب سریع یک‌خطی

```bash
git clone https://github.com/pourya-shahrabady/ZomorrodCard.git && cd ZomorrodCard && pip install -r requirements.txt && python ZomorrodCard.py
```

---

## 🎯 نحوه استفاده

### شروع کار

1. **ثبت‌نام کنید** — نام کاربری (۳ تا ۲۰ کاراکتر، با حرف انگلیسی شروع شود) و رمز عبور قوی وارد کنید
2. **قوانین را بپذیرید** — برای فعال شدن دکمهٔ ثبت‌نام، ابتدا با کلیک روی 📃 قوانین را مطالعه و تأیید کنید
3. **وارد شوید** — با همان نام کاربری و رمز عبور
4. **کارت خود را تنظیم کنید** — از دکمهٔ **مدیریت**، نام دارنده، تاریخ انقضا، CVV و شبا را وارد کنید
5. **تراکنش انجام دهید** — از دکمه‌های واریز/برداشت/انتقال استفاده کنید

### نکات مهم

> ⚠️ **شماره شبا فقط یک بار** قابل ثبت است. بعد از ثبت، قفل می‌شود.
>
> 🔒 **رمز عبور قابل بازیابی نیست** — به دلیل هش بودن، در صورت فراموشی باید حساب جدید بسازید.
>
> 💾 دیتابیس در همان پوشهٔ برنامه (`wallet.db`) ذخیره می‌شود.

---

## 📁 ساختار پروژه

```bash
ZomorrodCard/
│
├── 📄 ZomorrodCard.py        # فایل اصلی — کلاس Wallet و رابط گرافیکی
├── 📄 Wallet_data.py          # لایه دیتابیس — توابع SQLite
├── 📄 requirements.txt        # وابستگی‌های پروژه
├── 📄 README.md               # این فایل
├── 📄 LICENSE                 # مجوز MIT
├── 📄 .gitignore              # فایل‌های نادیده‌گرفته‌شده
│
├── 🖼 bank-card-security.png  # آیکون برنامه
├── 🖼 eye-1.png               # آیکون چشم باز (تم تیره)
├── 🖼 eye-1 b.png             # آیکون چشم باز (تم روشن)
├── 🖼 eye-2.png               # آیکون چشم بسته (تم تیره)
├── 🖼 eye-2 b.png             # آیکون چشم بسته (تم روشن)
├── 🖼 sun.png                 # آیکون خورشید (تم تیره)
├── 🖼 moon.png                # آیکون ماه (تم روشن)
│
└── 📁 screenshots/            # تصاویر برای README
```

### معماری کلان

```mermaid
graph LR
    A[کاربر] --> B[ZomorrodCard.py<br/>رابط گرافیکی]
    B --> C[Wallet_data.py<br/>لایه دیتابیس]
    C --> D[(SQLite<br/>wallet.db)]
    B --> E[CTkMessagebox<br/>پیام‌ها]
    B --> F[Matplotlib<br/>نمودارها]
```

---

## 🔒 امنیت و حریم خصوصی

| ویژگی | وضعیت |
|:---|:---:|
| هش رمز عبور با SHA-256 | ✅ |
| اعتبارسنجی همهٔ ورودی‌ها با Regex | ✅ |
| جلوگیری از SQL Injection | ✅ |
| عدم افشای اطلاعات در پیام‌های خطا | ✅ |
| تأیید دو مرحله‌ای برای عملیات حساس | ✅ |
| ذخیرهٔ محلی (بدون ارسال به سرور) | ✅ |

> ⚠️ **هشدار مهم:** این پروژه برای **اهداف آموزشی** طراحی شده است. برای استفاده در محیط واقعی، حتماً از `bcrypt` یا `argon2` برای هش رمز عبور، و از رمزنگاری داده‌های حساس استفاده کنید.

---

## 🗺 نقشه راه

- [x] نسخهٔ ۱.۰ — کیف پول پایه با رابط گرافیکی
- [ ] نسخهٔ ۱.۱ — مهاجرت به `bcrypt` برای هش رمز
- [ ] نسخهٔ ۱.۲ — رمزنگاری شبا و CVV با `Fernet`
- [ ] نسخهٔ ۱.۳ — پشتیبانی از چند ارز (USD، EUR، IRR)
- [ ] نسخهٔ ۲.۰ — همگام‌سازی ابری (اختیاری)
- [ ] نسخهٔ ۲.۱ — اپلیکیشن موبایل با Kivy

---

## 📬 ارتباط

<div align="center">

**پوریا شهرآبادی**

[![GitHub](https://img.shields.io/badge/GitHub-pourya--shahrabady-181717?style=for-the-badge&logo=github)](https://github.com/pourya-shahrabady)

</div>

---

<div align="center">

**⭐ اگر این پروژه برایت مفید بود، یک ستاره بده! ⭐**

ساخته شده با ❤️ توسط [پوریا شهرآبادی](https://github.com/pourya-shahrabady)

</div>

