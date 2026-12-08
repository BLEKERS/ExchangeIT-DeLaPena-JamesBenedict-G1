# ExchangeIt: A Web-Based Currency Converter — Software Design Document (SDD)

> **Project:** ExchangeIt (Web-Based Currency Converter)
> **Author:** De La Peña, James Benedict G.
> **Course:** CSIT327 — Information Management 2
> **Document Type:** Software Design Document (SDD)
> **Version:** 1.0 (Final)
> **GitHub:** https://github.com/BLEKERS/ExchangeIT-DeLaPena-JamesBenedict-G1
> **Live Deployment:** https://exchangeit-delapena-jamesbenedict-g1.onrender.com/

---

## Document Version History

| Version | Date | Author | Changes Made | Status |
|---------|------|--------|--------------|--------|
| 0.1 | 10/7/2026 | De La Peña, James Benedict G. | Initial draft | Draft |
| 0.2 | 10/15/2026 | De La Peña, James Benedict G. | Added feature list | Review |
| 0.3 | 10/22/2026 | De La Peña, James Benedict G. | Added business rules | Review |
| 0.4 | 10/29/2026 | De La Peña, James Benedict G. | Added data model | Review |
| 0.5 | 11/10/2026 | De La Peña, James Benedict G. | Incorporated feedback | Revised |
| 0.6 | 11/25/2026 | De La Peña, James Benedict G. | Final review and corrections | Final |
| 1.0 | 12/08/2026 | De La Peña, James Benedict G. | Approved baseline, updated to match deployed system | Approved |

---

## Table of Contents

1. [Description of the Proposed System](#10-description-of-the-proposed-system)
2. [Feature List](#20-feature-list)
3. [Business Rules](#30-business-rules)
4. [Data Modelling](#40-data-modelling)

---

## 1.0 Description of the Proposed System

### 1.1 Project Overview
**ExchangeIt** is a website where users can convert money from one currency to another using **up-to-date exchange rates**. The system keeps its data in a hosted PostgreSQL database (Supabase): user accounts, currencies, saved favorite pairs, and conversion history. When a user enters an amount and picks two currencies, the system gets the latest rate from the **Frankfurter API**, shows the result, and saves the conversion to the user's history.

Users can save the currency pairs they use most so they can open them quickly. The administrator can manage user accounts, view system-wide usage statistics, and access the Django admin panel. Everything is in one website, so users no longer need to search online or switch between apps.

### 1.2 Project Information
- **Project Name:** ExchangeIt
- **Domain:** Finance / Currency Exchange
- **Primary Users:**
  1. **Regular Users:** People who travel, shop online, or work internationally. They can create an account, convert money, save favorite pairs, and view their conversion history.
  2. **Administrator:** Manages user accounts, views system-wide conversion stats, and accesses the Django admin backend for database management.

### 1.3 Problem Statement
Many people need to convert money, such as travelers, online shoppers, and people who work with clients from other countries. Right now, most of them calculate by hand or search for the rate online every time. Exchange rates change often, so an old rate gives a wrong result. Some people also use several websites or apps just to check a rate and compute the amount, which takes time and can cause mistakes. There is also no easy way to keep a record of past conversions.

### 1.4 Proposed Solution
ExchangeIt is a web-based system with a central database. It keeps user accounts, the list of currencies, favorite currency pairs, and conversion history in one place. Users can register, log in, and convert money using the latest rate from an online API. Every conversion is saved automatically. The administrator can manage users and view system-wide usage reports.

### 1.5 Objectives
1. To allow users to register, log in, and manage their own profile.
2. To allow users to convert an amount between two currencies using the latest exchange rate from an online API.
3. To store and manage the list of currencies in the database.
4. To allow users to save, view, edit, and delete their favorite currency pairs.
5. To save every conversion and show the user's conversion history.
6. To provide an administrator account that manages users and views system reports.
7. To deploy the system online with production-ready security settings (HTTPS, WhiteNoise, Gunicorn).

### 1.6 Scope

**Included Features (Implemented & Deployed):**
- Web system built with Python and Django, using a Supabase PostgreSQL database
- Two user roles: Regular User and Administrator
- User registration, login, logout, and profile management
- Currency converter with currency selection and a swap button
- Fetching live exchange rates from the Frankfurter API
- Favorite currency pairs (add, view, edit, delete)
- Conversion history (view and delete)
- Dynamic user dashboard with a 7-day SVG sparkline chart
- Administrator dashboard with system-wide stats (Total Users, Total Conversions, Active Currencies, Top Currency Pairs)
- Custom 404 and 500 error pages
- Deployment on Render with Gunicorn and WhiteNoise

**Excluded Features (Future Work):**
- Exchange Rate storage in the database (F-04). The system currently fetches live rates without saving them to the `converter_exchangerate` table.
- Search and filter conversion history by currency and date (F-07).
- Summary report for users with pie charts (F-08).
- Dedicated Admin UI for currency management (F-10). (Admins use the Django Admin panel instead.)
- Mobile app (Android or iOS).
- Online banking, money transfer, or actual buying/selling of currencies.
- Email or SMS notifications.

### 1.7 Limitations
- The system requires an internet connection to work (API and Database).
- The system depends on the Frankfurter API being available.
- The system does not support offline use of newly updated exchange rates.
- The system does not process real money transfers or payments.
- The system is only available in English.
- Uploaded profile photos are stored on Render's ephemeral disk and will be lost on redeploy. (Future work: implement S3/Supabase Storage).

---

## 2.0 Feature List

### 2.1 Feature List (MoSCoW)
**MUST HAVE**
1. User authentication (register, login, logout)
2. User profile management (view, edit)
3. Currency converter (select currencies, enter amount, swap button)
4. Conversion history (save every conversion, view history)

**SHOULD HAVE**
1. Favorite currency pairs (add, view, edit, delete)
2. Administrator system dashboard (system-wide stats)

**COULD HAVE (Future Work)**
1. Search and filter conversion history
2. Exchange rate storage in the database
3. User summary reports

**WON'T HAVE**
1. Mobile app
2. Online payments or money transfer

### 2.2 Feature Descriptions

| ID | Feature | Description | User | Tables Used | Status |
|----|---------|-------------|------|-------------|--------|
| F-01 | User Authentication | Users create an account with a unique email and log in. | User, Admin | `accounts_user` | Implemented |
| F-02 | Profile Management | Users view and update their own profile info. | User | `accounts_user` | Implemented |
| F-03 | Currency Converter | Users enter an amount, select currencies, and convert using live API rates. | User | `converter_currency`, `converter_conversionhistory` | Implemented |
| F-04 | Exchange Rate Management | Store API rates in the database. | Admin | `converter_exchangerate` | Future Work |
| F-05 | Conversion History | Users can view and delete their previous conversions. | User | `accounts_user`, `converter_conversionhistory` | Implemented |
| F-06 | Favorite Currency Pairs | Users can add, view, edit, and delete favorite pairs. | User | `converter_favoritepair` | Implemented |
| F-07 | Search and Filter History | Users can search/filter history by currency and date. | User | `converter_conversionhistory` | Future Work |
| F-08 | Summary Report | Users view a summary of their conversions. | User | `converter_conversionhistory` | Future Work |
| F-09 | Administrator Usage Report | Admins view system-wide usage stats. | Admin | `accounts_user`, `converter_conversionhistory` | Implemented |
| F-10 | Currency Management | Admins add/deactivate currencies via a custom UI. | Admin | `converter_currency` | Implemented (via Django Admin) |

---

## 3.0 Business Rules

### 3.1 Business Rules

| Rule ID | Business Rule | Related Entity | Enforcement | Status |
|---------|---------------|----------------|-------------|--------|
| BR-01 | Each user must register with a unique email address. | `users` | UNIQUE constraint on email | Implemented |
| BR-02 | A user's role must be either USER or ADMIN. | `users` | CHECK constraint | Implemented |
| BR-03 | A user's password cannot be empty. | `users` | NOT NULL constraint | Implemented |
| BR-04 | A currency must have a unique three-letter currency code. | `currencies` | UNIQUE constraint | Implemented |
| BR-05 | A currency must have a name and currency code. | `currencies` | NOT NULL constraint | Implemented |
| BR-06 | Only active currencies can be selected for conversion. | `currencies` | App logic (`forms.py` queryset filter) | Implemented |
| BR-07 | An exchange rate must belong to one source and one target currency. | `exchange_rates` | Foreign keys | Implemented |
| BR-08 | Source and target currencies for a rate cannot be the same. | `exchange_rates` | CHECK constraint | Implemented |
| BR-09 | An exchange rate must be greater than zero. | `exchange_rates` | CHECK constraint | Implemented |
| BR-10 | Each conversion must belong to one registered user. | `conversion_history` | Foreign key | Implemented |
| BR-11 | A conversion amount must be greater than zero. | `conversion_history` | CHECK constraint | Implemented |
| BR-12 | A converted amount cannot be negative. | `conversion_history` | CHECK constraint | Implemented |
| BR-13 | A favorite currency pair must belong to one user. | `favorite_pairs` | Foreign key | Implemented |
| BR-14 | A user cannot save the same currency pair more than once. | `favorite_pairs` | UNIQUE constraint | Implemented |
| BR-15 | A user cannot use the same currency for both source and target. | `conversion_history` | CHECK constraint & Form logic | Implemented |
| BR-16 | Users can only view, edit, or delete their own records. | `users`, `favorite_pairs`, `conversion_history` | App logic (`get_object_or_404` with `user=request.user`) | Implemented |
| BR-17 | Only an administrator can manage currencies and users. | `users`, `currencies` | App logic (`@admin_required` decorator) | Implemented |
| BR-18 | Every saved conversion must record the exchange rate used. | `conversion_history` | NOT NULL constraint | Implemented |
| BR-19 | Every saved conversion must record the date/time. | `conversion_history` | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Implemented |
| BR-20 | Exchange rates received from API must store retrieved date/time. | `exchange_rates` | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Implemented |

---

## 4.0 Data Modelling

### 4.1 Entity Relationship Diagram (ERD)
*(Refer to Figure 1 in the final PDF or the ERD image uploaded to the `docs/` folder. The schema exactly matches the tables described below).*

### 4.2 Entities

| Entity (Database Table) | Description |
|--------|-------------|
| `accounts_user` | Stores system accounts (Regular User or Admin). Uses email as the login identifier and includes profile information (full name, contact number, photo). |
| `converter_currency` | Stores the list of supported currencies that can be selected for conversions or favorites. |
| `converter_favoritepair` | Stores currency pairs saved by users for quick access. |
| `converter_conversionhistory` | Stores every completed currency conversion, including the amount, rate used, and result. |
| `converter_exchangerate` | *(Future Work)* Reserved to store historical exchange-rate records. The table exists but is not written to by the current application flow. |

### 4.3 Relationships

| Parent Table | Child Table | Relationship | FK Column | On Delete | Description |
|--------------|-------------|--------------|-----------|-----------|-------------|
| `accounts_user` | `converter_favoritepair` | 1 : M | `user_id` | CASCADE | One user can have many favorite pairs; deleting a user deletes their favorites. |
| `accounts_user` | `converter_conversionhistory` | 1 : M | `user_id` | CASCADE | One user can have many conversion records; deleting a user deletes their history. |
| `converter_currency` | `converter_favoritepair` | 1 : M | `from_currency_id` | PROTECT | A currency cannot be deleted while used as a source in a favorite pair. |
| `converter_currency` | `converter_favoritepair` | 1 : M | `to_currency_id` | PROTECT | A currency cannot be deleted while used as a target in a favorite pair. |
| `converter_currency` | `converter_conversionhistory` | 1 : M | `from_currency_id` | PROTECT | A currency cannot be deleted while used as a source in history. |
| `converter_currency` | `converter_conversionhistory` | 1 : M | `to_currency_id` | PROTECT | A currency cannot be deleted while used as a target in history. |
| `converter_currency` | `converter_exchangerate` | 1 : M | `from_currency_id` | PROTECT | A currency cannot be deleted while referenced as a rate source. |
| `converter_currency` | `converter_exchangerate` | 1 : M | `to_currency_id` | PROTECT | A currency cannot be deleted while referenced as a rate target. |

### 4.4 Data Dictionary

#### Table: `accounts_user`

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| `id` | BIGINT (SERIAL) | PK | Unique ID of the user |
| `password` | VARCHAR(128) | NOT NULL | User's encrypted password (Django auth) |
| `last_login` | TIMESTAMP | NULL | Date and time of the last login |
| `is_superuser` | BOOLEAN | NOT NULL | Designates that this user has all permissions |
| `email` | VARCHAR(254) | NOT NULL, UNIQUE | User's email address (used as login) |
| `full_name` | VARCHAR(150) | NOT NULL | User's full name |
| `role` | VARCHAR(10) | NOT NULL, DEFAULT 'USER' | User type: USER or ADMIN |
| `contact_number` | VARCHAR(30) | NULL | Optional phone number |
| `profile_photo` | VARCHAR(100) | NULL | Path to uploaded profile picture |
| `is_active` | BOOLEAN | NOT NULL, DEFAULT TRUE | Designates whether the user account is active |
| `is_staff` | BOOLEAN | NOT NULL, DEFAULT FALSE | Designates whether the user can access the Django admin |
| `created_at` | TIMESTAMP | NOT NULL | Date and time the account was created |

#### Table: `converter_currency`

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| `id` | BIGINT (SERIAL) | PK | Unique ID of the currency |
| `currency_code` | VARCHAR(3) | NOT NULL, UNIQUE | Three-letter currency code (e.g., USD, PHP) |
| `currency_name` | VARCHAR(100) | NOT NULL | Full name of the currency |
| `is_active` | BOOLEAN | NOT NULL, DEFAULT TRUE | Shows if the currency can be used in conversions |
| `created_at` | TIMESTAMP | NOT NULL | Date and time the currency was added |

#### Table: `converter_favoritepair`

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| `id` | BIGINT (SERIAL) | PK | Unique ID of the favorite pair |
| `user_id` | BIGINT | NOT NULL, FK → `accounts_user(id)` | User who saved the pair |
| `from_currency_id` | BIGINT | NOT NULL, FK → `converter_currency(id)` | Currency to convert from |
| `to_currency_id` | BIGINT | NOT NULL, FK → `converter_currency(id)` | Currency to convert to |
| `created_at` | TIMESTAMP | NOT NULL | Date and time the pair was saved |

**Table constraints:**
- `unique_user_favorite_pair` UNIQUE (`user_id`, `from_currency_id`, `to_currency_id`)
- `prevent_same_currency_favorite` CHECK (`from_currency_id <> to_currency_id`)

#### Table: `converter_conversionhistory`

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| `id` | BIGINT (SERIAL) | PK | Unique ID of the conversion |
| `user_id` | BIGINT | NOT NULL, FK → `accounts_user(id)` | User who made the conversion |
| `from_currency_id` | BIGINT | NOT NULL, FK → `converter_currency(id)` | Currency being converted from |
| `to_currency_id` | BIGINT | NOT NULL, FK → `converter_currency(id)` | Currency being converted to |
| `amount` | NUMERIC(18,2) | NOT NULL, CHECK (`amount > 0`) | Amount entered by the user |
| `exchange_rate` | NUMERIC(18,8) | NOT NULL, CHECK (`exchange_rate > 0`) | Live rate used for the conversion |
| `converted_amount` | NUMERIC(18,2) | NOT NULL, CHECK (`converted_amount > 0`) | Result of the conversion |
| `converted_at` | TIMESTAMP | NOT NULL | Date and time of the conversion |

**Table constraints:**
- `prevent_same_currency_conversion` CHECK (`from_currency_id <> to_currency_id`)
- `amount_must_be_positive` CHECK (`amount > 0`)
- `exchange_rate_must_be_positive` CHECK (`exchange_rate > 0`)
- `converted_amount_must_be_positive` CHECK (`converted_amount > 0`)

#### Table: `converter_exchangerate` *(Future Work)*

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| `id` | BIGINT (SERIAL) | PK | Unique ID of the exchange rate |
| `from_currency_id` | BIGINT | NOT NULL, FK → `converter_currency(id)` | Currency being converted from |
| `to_currency_id` | BIGINT | NOT NULL, FK → `converter_currency(id)` | Currency being converted to |
| `rate` | NUMERIC(18,8) | NOT NULL, CHECK (`rate > 0`) | Exchange rate between the two currencies |
| `retrieved_at` | TIMESTAMP | NOT NULL | Date and time the rate was received |
| `source` | VARCHAR(100) | NOT NULL | Name of the exchange rate API |

**Table constraints:**
- `prevent_same_currency_rate` CHECK (`from_currency_id <> to_currency_id`)
- `rate_must_be_positive` CHECK (`rate > 0`)