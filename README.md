# 🏷️ EzBidz - Online Auction Platform

A feature-rich online auction platform built with Django. List products, place real-time bids, and track auctions seamlessly!

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-success?style=for-the-badge)

---

## 📖 Table of Contents
- [About](#about)
- [Features](#features)
- [Installation](#installation)
- [How It Works](#how-it-works)
- [User Roles](#user-roles)
- [Technologies Used](#technologies-used)
- [Database Schema](#database-schema)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)

---

## 🎯 About

**EzBidz** is a modern Consumer-to-Consumer (C2C) online auction platform that eliminates the barriers of traditional offline auctions. Buyers and sellers can interact from anywhere, with real-time bidding, secure payments, and full transparency — no physical location required.

> *"Your Next Great Find Is One Bid Away!"*

Developed as a Main Project at Nirmala College Muvattupuzha**.

---

## ✨ Features

### 🛒 **Core Functionality**
- **Real-Time Bidding** — Live countdown timer with instant bid updates
- **Auction Management** — Create, schedule, and track auctions with start time and reserve price
- **Bid History & Transparency** — Full bid history visible to all participants
- **Wishlist** — Save auctions to revisit later
- **Email Notifications** — Alerts for outbids, auction start, and results

### 🔐 **Security & Authentication**
- **Role-Based Access Control** — Separate portals for Admin, Seller, and Bidder
- **Client-Side & Server-Side Validation** — Prevents invalid submissions and unauthorized actions
- **Secure Payment Integration** — Card payments via Visa, PayPal, and Mastercard
- **Proof Upload** — Identity verification for sellers and bidders

### 🎨 **UI/UX**
- **Responsive Design** — Mobile-friendly interface built with Bootstrap
- **Modern Dark-Themed Pages** — Clean, professional look
- **User Dashboards** — Personalized views for each role
- **Product Photo Uploads** — Visual listings for every auction item

### 🛠️ **Admin Controls**
- **Products Approval** — Accept or reject seller-listed products before auction
- **User Management** — View and delete sellers and bidders
- **Category & Subcategory Management** — Organize listings
- **Complaint Handling** — Review and reply to user complaints
- **Auction Overview** — Monitor all active, upcoming, and sold auctions

---

## 💻 Installation

### Prerequisites
- Python 3.12 or higher
- pip

### Check if Python is Installed
```bash
python --version
pip --version
```

### Steps to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/ezbidz.git
   cd ezbidz
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open in browser**
   ```
   http://127.0.0.1:8000
   ```

---

## 🔄 How It Works

### Auction Flow

1. **Seller lists a product**
   - Uploads photo, description, starting bid, date & time

2. **Admin approves the listing**
   - Product goes live after verification

3. **Bidders place bids**
   - Live countdown timer shown on each auction
   - Bid history updated in real-time

4. **Auction closes**
   - Highest bidder wins
   - Winner notified and redirected to payment

5. **Payment & completion**
   - Secure card payment processed
   - Seller notified of successful sale

### Controls
- **Click a listing** — View auction details and bid history
- **Place Bid** — Enter an amount and submit
- **Wishlist ❤️** — Save an auction for later
- **Easy / Medium / Hard** — *(Not applicable — difficulty is set by auction duration and competition)*

---

## 👥 User Roles

| Role | Capabilities |
|---|---|
| 🔴 **Admin** | Approve products, manage users, handle complaints, oversee all auctions |
| 🟠 **Seller** | Register, list products, create auctions, view reports and winner history |
| 🟢 **Bidder** | Browse auctions, place bids, manage wishlist, make payments, raise complaints |

---

## 🛠️ Technologies Used

- **Python 3.12** — Backend language
- **Django** — Web framework
- **SQLite** — Database
- **HTML5 / CSS3** — Frontend structure and styling
- **Bootstrap** — Responsive UI components
- **JavaScript** — Client-side interactivity and AJAX bidding
- **Visual Studio Code** — Development IDE

### Key Concepts
- Object-Oriented Programming
- MVC Architecture (Django MTV)
- Role-Based Access Control
- Real-Time AJAX Updates
- File Uploads & Media Handling
- Form Validation (Client + Server Side)

---

## 🗄️ Database Schema

| Table | Description |
|---|---|
| `tbl_admin` | Admin credentials |
| `tbl_seller` | Seller profiles and authentication |
| `tbl_bidder` | Bidder profiles and authentication |
| `tbl_product` | Products listed for auction |
| `tbl_category` | Product categories |
| `tbl_subcategory` | Product subcategories |
| `tbl_auctionhead` | Auction listings (start time, amount, status) |
| `tbl_auctionbody` | Individual bids per auction |
| `tbl_timmer` | Countdown timer per auction |
| `tbl_wishlist` | Bidder saved auctions |
| `tbl_complaint` | User complaints and admin replies |

---

## 📁 Project Structure

```
ezbidz/
├── Admin/
│   ├── models.py          # Admin models
│   ├── views.py           # Admin views
│   └── urls.py            # Admin routes
├── Seller/
│   ├── models.py          # Seller models
│   ├── views.py           # Seller views
│   └── urls.py            # Seller routes
├── Bidder/
│   ├── models.py          # Bidder models
│   ├── views.py           # Bidder views
│   └── urls.py            # Bidder routes
├── Guest/
│   └── models.py          # Guest/public models
├── templates/
│   ├── Admin/             # Admin HTML templates
│   ├── Seller/            # Seller HTML templates
│   └── Bidder/            # Bidder HTML templates
├── static/
│   ├── css/               # Stylesheets
│   ├── js/                # Scripts
│   └── images/            # Static images
├── Assets/
│   └── product/photo/     # Uploaded product photos
├── MainProject/
│   ├── settings.py        # Django settings
│   ├── urls.py            # Root URL config
│   └── wsgi.py            # WSGI entry point
├── manage.py
├── requirements.txt
└── README.md
```

---

## 📸 Screenshots

| Screen | Description |
|---|---|
| **Login** | Member login with email and password |
| **Seller Registration** | Sign-up form with photo and ID proof upload |
| **Bidder Registration** | Sign-up form for buyers |
| **Admin Dashboard** | Overview count of sellers, bidders, and products |
| **Products Approval** | Admin accepts or rejects pending listings |
| **Sellers / Bidders List** | Card-style user management view |
| **Add Product** | Seller product listing form with category selection |
| **Add to Auction** | Set starting bid, date, and time for an auction |
| **Place Bid** | Live bidding page with countdown timer |
| **Auction Information** | Product details + full bid history |
| **Payment** | Card payment screen after winning an auction |
| **Auction List** | Admin view of all auctions with status (Sold Out / Upcoming) |

---

## 🚀 Future Enhancements

- [ ] AI-powered bid recommendations based on user behaviour
- [ ] Blockchain integration for tamper-proof transaction records
- [ ] Android and iOS mobile applications with push notifications
- [ ] AI-driven chatbot for customer support
- [ ] Multi-currency and multilingual support
- [ ] Augmented Reality (AR) item previews before bidding
- [ ] Statistics dashboard for sellers

---

## 👨‍💻 Author

**Jyothish P S**
- GitHub: [@jyothishps](https://github.com/jyothishps)
- Email: psjyothish07@gmail.com

---

## ⭐ Show Your Support

Give a ⭐ if you like this project!

---

**Made with ❤️ and Django**

**Happy Bidding! 🏷️**