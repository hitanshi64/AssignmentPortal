# AssignmentPortal (Week 1 Foundation)

A modular Django web application for managing academic and technical assignment services, customer accounts, assignment orders, payments, contact enquiries, and a custom web admin dashboard.

## Features Planned

- **Public Website (`content`)**: Responsive homepage, services overview, About Us, and navigation.
- **Customer Accounts (`customer`)**: Secure registration, login, logout, and profile management using Django authentication and PBKDF2 password hashing.
- **Assignment Orders (`orders`)**: Independent order submission, file uploads, and status tracking.
- **Web Admin Dashboard (`dashboard`)**: Custom administrative interface (separate from Django Admin) to manage Customers, Assignment Orders, Payments, Contact Enquiries, Services, and Pricing.
- **Payments (`payments`)**: Dedicated module for future payment gateway integration and invoicing.
- **Contact Enquiries (`contact`)**: Customer enquiry submission and support management.

## Technology Stack

- **Backend**: Python 3.13, Django 6.1
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite (local development)
- **Configuration**: `python-dotenv` (`.env` / `.env.example`)
- **Version Control**: Git & GitHub

## Installation & Local Setup

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd AssignmentPortal
```

### 2. Create & Activate Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and set your local values:
```bash
cp .env.example .env
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the Development Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

## Project Structure

```text
AssignmentPortal/
├── config/                 # Django project settings, root URLs, ASGI/WSGI
├── content/                # Public website app
├── customer/               # Customer accounts & authentication app
├── orders/                 # Assignment orders app
├── dashboard/              # Custom Web Admin Dashboard app
├── payments/               # Payment management app
├── contact/                # Contact enquiries app
├── templates/              # Project-level HTML templates (base.html & app folders)
├── static/                 # Static CSS, JavaScript, and images
├── media/                  # User-uploaded media files (gitignored)
├── .env.example            # Sample environment configuration
├── .gitignore              # Git exclusion rules
├── manage.py               # Django management script
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies
```
