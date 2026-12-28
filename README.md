# AssignmentPortal

A modular Django web application for academic and technical assignment services, with a public website, customer accounts and a staff-only admin dashboard.

## Progress

### Week 1: Project Setup
- Django project with six apps: content, customer, orders, dashboard, payments and contact
- Template, static and media configuration
- Customer registration, login, logout and profile

### Week 2: Layout and Home Page
- Shared header, navigation and footer using template includes
- Redesigned home page and new pricing page
- Redesigned customer and dashboard screens
- Admin dashboard restricted to staff users
- Fixed unsafe redirect after login

### Planned
- Assignment order submission, file uploads and status tracking
- Payment handling and invoicing
- Contact enquiry submission and storage
- Live data and management tools in the admin dashboard

## Technology Stack

- **Backend:** Python 3.13, Django 6.1
- **Frontend:** HTML5, CSS3, JavaScript
- **Database:** SQLite (local development)
- **Configuration:** python-dotenv

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/hitanshi64/AssignmentPortal.git
cd AssignmentPortal
```

### 2. Create and activate a virtual environment
Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy the sample file, then set your own values in `.env`:
```bash
cp .env.example .env
```

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DEBUG` | `True` for local development |
| `ALLOWED_HOSTS` | Comma-separated list of host names |

### 5. Apply migrations
```bash
python manage.py migrate
```

### 6. Create an admin user
```bash
python manage.py createsuperuser
```

### 7. Start the development server
```bash
python manage.py runserver
```
Open `http://127.0.0.1:8000/` in your browser.

## Pages

| URL | Page |
|---|---|
| `/` | Home |
| `/services/` | Services |
| `/pricing/` | Pricing |
| `/about/` | About Us |
| `/contact/` | Contact |
| `/orders/` | Assignment orders (placeholder) |
| `/payments/` | Payments (placeholder) |
| `/customer/register/` | Customer registration |
| `/customer/login/` | Customer login |
| `/customer/profile/` | Customer profile (login required) |
| `/dashboard/` | Admin dashboard (staff only) |
| `/admin/` | Django admin |

## Project Structure

```text
AssignmentPortal/
├── config/            # Settings, root URLs, ASGI/WSGI
├── content/           # Public website
├── customer/          # Customer accounts and authentication
├── orders/            # Assignment orders
├── dashboard/         # Custom admin dashboard
├── payments/          # Payments
├── contact/           # Contact enquiries
├── templates/         # HTML templates
│   └── includes/      # Header, navbar, footer and other shared parts
├── static/            # CSS, JavaScript and images
├── media/             # User uploads (not committed)
├── .env.example       # Sample environment configuration
├── manage.py
└── requirements.txt
```
