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

[امکانات](#-امکانات) · [نصب](#-نصب-و-راه-اندازی) · [استفاده](#-نحوه-استفاده) · [ساختار](#-ساختار-پروژه) · [مشارکت](#-مشارکت)

</div>

---

<!-- ═══════════════════════════════════════════════════════════ -->
<!--                       ABOUT                                -->
<!-- ═══════════════════════════════════════════════════════════ -->

## 🌟 درباره پروژه

**ZomorrodCard** یک اپلیکیشن دسکتاپ برای مدیریت کیف پول دیجیتال است که با تمرکز بر **امنیت**، **تجربه کاربری** و **ظاهر مدرن** طراحی شده. این پروژه با استفاده از `Python` و `CustomTkinter` ساخته شده و اطلاعات را به‌صورت محلی در دیتابیس `SQLite` ذخیره می‌کند — بدون نیاز به سرور یا اتصال اینترنت.

> 💡 **فلسفه پروژه:** یک نمونهٔ کامل و قابل یادگیری از طراحی رابط کاربری مدرن، اعتبارسنجی داده، و مدیریت دیتابیس برای توسعه‌دهندگان فارسی‌زبان.

---

<!-- ═══════════════════════════════════════════════════════════ -->
<!--                     FEATURES                               -->
<!-- ═══════════════════════════════════════════════════════════ -->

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

<!-- ═══════════════════════════════════════════════════════════ -->
<!--                     SCREENSHOTS                            -->
<!-- ═══════════════════════════════════════════════════════════ -->

## 📸 نگاهی به برنامه

<div align="center">

| صفحه ورود | صفحه اصلی | صفحه مدیریت |
|:---:|:---:|:---:|
| ![Login](./screenshots/login.png) | ![Main](./screenshots/main.png) | ![Manage](./screenshots/manage.png) |

> 🖼 **توجه:** برای اضافه کردن اسکرین‌شات، پوشهٔ `screenshots/` را بسازید و تصاویر را با همین نام‌ها قرار دهید.

</div>

---

<!-- ═══════════════════════════════════════════════════════════ -->
<!--                    TECH STACK                              -->
<!-- ═══════════════════════════════════════════════════════════ -->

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

<!-- ═══════════════════════════════════════════════════════════ -->
<!--                    INSTALLATION                            -->
<!-- ═══════════════════════════════════════════════════════════ -->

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
git clone https://github.com/\
pourya-shahrabady/\
ZomorrodCard.git
