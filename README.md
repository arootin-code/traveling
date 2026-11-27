# Traveling - Tour Booking Platform

A Django travel/tour booking platform with 4 new features built on top of a basic travel website.

## Original Features (before my changes)

- Static pages: Home, About, Contact, Elements
- Blog app
- `Posts` and `Mails_contact` models in `website` app
- Basic DRF setup with `PostSerializer`

## Four New Features

### Feature 1 - Tour Booking with Capacity Management
- **Model:** `Tour` (title, city, category, season, price, capacity), `Booking` (user, tour, guests, status)
- **Endpoints:** `GET/POST /api/tours/`, `GET/POST /api/bookings/`, `POST /api/bookings/{id}/cancel/`
- **Logic:** `select_for_update` + `transaction.atomic` prevents race conditions; rejects booking if guests exceed remaining capacity.
- **Tests:** `BookingTests` (3 tests)

### Feature 2 - Reviews and Ratings
- **Model:** `Review` (user, tour, rating 1-5, comment) with `unique_together = (user, tour)`
- **Logic:** `Tour.average_rating` property uses `Avg` aggregate; duplicate reviews rejected.
- **Endpoints:** `GET/POST /api/reviews/`
- **Tests:** `ReviewTests` (3 tests)

### Feature 3 - Search, Filter, Pagination
- **Backend:** `django-filter` with `TourFilter` (city, category, season, min_price, max_price, min_rating), `SearchFilter`, `OrderingFilter`, `PageNumberPagination`
- **Endpoints:** `GET /api/tours/?city=...&min_price=...&search=...&ordering=...`
- **Tests:** `TourTests` (3 tests)

### Feature 4 - REST API with JWT Authentication
- **Auth:** `djangorestframework-simplejwt` (login/refresh)
- **Endpoints:** `POST /api/auth/login/`, `POST /api/auth/refresh/`, `POST /api/register/`
- **Permissions:** `IsAuthenticatedOrReadOnly`, per-user booking isolation via `get_queryset`
- **Tests:** `AuthTests` (3 tests)

## Architecture
Browser -> Django (Gunicorn) -> DRF -> PostgreSQL
|
+-> JWT (SimpleJWT)

text

Stack: Django 5.2, DRF 3.18, PostgreSQL 17, SimpleJWT, django-filter, Docker Compose.

## Project Structure
first/
├── core/ # settings, urls
├── website/ # original app (Posts, Mails_contact)
│ └── templates/
│ ├── base.html
│ ├── website/ # original pages
│ └── tours/ # NEW: tour_list, tour_detail, login, register, my_bookings
├── blog/ # original blog app
├── tours/ # NEW: Tour, Booking, Review
│ ├── models.py
│ ├── serializers.py
│ ├── views.py # API ViewSets + RegisterView
│ ├── views_web.py # HTML page views
│ ├── filters.py
│ ├── urls.py
│ ├── urls_web.py
│ ├── tests.py # 12 tests
│ └── admin.py
├── docker-compose.yml
├── Dockerfile
└── requirements.txt

text

## Setup

```bash
cp .env.example .env   # if exists
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
Open http://localhost:8000/

API Endpoints
Method	Path	Auth	Description
POST	/api/register/	No	Register user
POST	/api/auth/login/	No	Get JWT tokens
POST	/api/auth/refresh/	No	Refresh access token
GET/POST	/api/tours/	GET: No, POST: Yes	List/create tours
GET/PUT/PATCH/DELETE	/api/tours/{id}/	Same	Tour detail
GET/POST	/api/bookings/	Yes	List/create bookings
POST	/api/bookings/{id}/cancel/	Yes	Cancel booking
GET/POST	/api/reviews/	GET: No, POST: Yes	List/create reviews
Filters: ?city=, ?category=, ?season=, ?min_price=, ?max_price=, ?min_rating=, ?search=, ?ordering=, ?page=

Web UI
/tours/ - Tour list with filters

/tours/{id}/ - Tour detail with booking form + reviews

/my-bookings/ - User's bookings

/login/, /register/

Running Tests
bash
docker compose exec web python manage.py test tours -v 2
Expected: Ran 12 tests ... OK

AI Usage Disclosure
Parts of this project were developed with the assistance of an AI coding assistant (Claude). The AI was used for:

Drafting the Tour/Booking/Review models and DRF ViewSets

Suggesting test cases and mock strategy

Reviewing the JWT configuration and Bootstrap-based UI

All AI-generated code was read, understood, tested locally, and adapted to the project. The author is responsible for every line of code submitted.

text

---

## 🧪 قدم ۲: تست نهایی + Git

بعد از ذخیره‌ی README، این‌ها رو بزن:

```bash
cd ~/last_prj_2/first
git init
git add .
git commit -m "feat: add Tour Manager with 4 features (booking, reviews, search, JWT API)"