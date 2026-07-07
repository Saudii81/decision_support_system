# Decision Support System for Manufacturing Firms

A comprehensive web-based Decision Support System (DSS) for manufacturing firms to manage production, inventory, analytics, and reporting.

## Features

- **Dashboard**: Executive KPI dashboard with real-time charts and metrics
- **Production Management**: Track planned vs actual production with efficiency calculations
- **Inventory Management**: Monitor stock levels, reorder alerts, and category analysis
- **Analytics Engine**: Pandas-powered analytics for production efficiency, cost analysis, trends
- **Reports**: Export reports in PDF, Excel, CSV formats
- **Role-Based Access**: Admin, Manager, and Staff roles with granular permissions
- **Notifications**: Intelligent alerts for low stock and production issues
- **Audit Logs**: Comprehensive activity tracking
- **REST API**: Full API access with filtering, pagination, and search
- **Responsive UI**: Modern SaaS-style dashboard built with Bootstrap 5

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.13+, Django 5+, DRF |
| Database | MySQL |
| Frontend | HTML5, CSS3, Bootstrap 5, Chart.js |
| Analytics | Pandas, NumPy |
| Auth | Django Auth + RBAC |
| Deployment | Docker, Docker Compose, Nginx, Gunicorn |
| Testing | Pytest, Django Test Framework |

## Quick Start

### 1. Clone & Setup

```bash
git clone <repo-url>
cd decision_support_system
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
cp .env.example .env
# Edit .env with your database credentials
```

### 3. Database Setup

```bash
# Create MySQL database
mysql -u root -p -e "CREATE DATABASE dss_manufacturing CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Run migrations
python manage.py migrate

# Seed sample data
python manage.py seed_data
```

### 4. Run Development Server

```bash
python manage.py runserver
```

### 5. Login Credentials (after seeding)

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@dss.com | Admin@123 |
| Manager | manager1@dss.com | Manager@123 |
| Staff | staff1@dss.com | Staff@123 |

## Docker Deployment

```bash
docker-compose up -d --build
```

Access the application at `http://localhost`.

### Docker Steps:

1. Build and start containers:
```bash
docker-compose up -d --build
```

2. Run migrations:
```bash
docker-compose exec web python manage.py migrate
```

3. Seed data:
```bash
docker-compose exec web python manage.py seed_data
```

4. Create superuser:
```bash
docker-compose exec web python manage.py createsuperuser
```

## Project Structure

```
decision_support_system/
├── config/                 # Django project settings
├── apps/                  # Django applications
│   ├── accounts/          # Authentication & user management
│   ├── departments/       # Department management
│   ├── production/        # Production records
│   ├── inventory/         # Inventory management
│   ├── analytics/         # Analytics engine (Pandas)
│   ├── reports/           # Report generation (PDF/Excel/CSV)
│   ├── dashboard/         # Executive dashboard
│   ├── notifications/     # Alert system
│   └── auditlogs/         # Audit trail
├── templates/             # Django templates
├── static/                # Static assets (CSS, JS)
├── media/                 # User uploads
├── fixtures/              # Seed data
├── nginx/                 # Nginx configuration
├── Dockerfile             # Docker image
├── docker-compose.yml     # Docker services
└── requirements.txt       # Python dependencies
```

## API Documentation

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/login/` | User login |
| POST | `/api/auth/logout/` | User logout |
| GET | `/api/auth/me/` | Current user info |
| POST | `/api/auth/change-password/` | Change password |

### Resources

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/api/users/` | List/Create users |
| GET/PUT/DELETE | `/api/users/{id}/` | Retrieve/Update/Delete user |
| GET/POST | `/api/departments/` | List/Create departments |
| GET/PUT/DELETE | `/api/departments/{id}/` | Department CRUD |
| GET/POST | `/api/production/` | List/Create production records |
| GET/PUT/DELETE | `/api/production/{id}/` | Production record CRUD |
| GET/POST | `/api/inventory/` | List/Create inventory records |
| GET/PUT/DELETE | `/api/inventory/{id}/` | Inventory record CRUD |
| GET | `/api/analytics/?type=kpi` | Analytics data |

### Query Parameters

All list endpoints support:
- `?page=1` - Pagination
- `?search=keyword` - Search
- `?ordering=field` - Sort (prefix with `-` for descending)
- `?field=value` - Filter by field

## Analytics Features

- **Production Efficiency**: (actual_quantity / planned_quantity) * 100
- **Inventory Health**: Healthy, Low Stock, Critical classification
- **Cost Analysis**: Monthly trends, department comparison, per-unit costs
- **Production Trends**: Daily, weekly, monthly aggregation
- **KPI Dashboard**: 10+ key performance indicators

## Charts (Chart.js)

1. Line Chart - Monthly Production Trend
2. Bar Chart - Department Performance
3. Pie Chart - Inventory Categories
4. Doughnut Chart - Stock Status Distribution
5. Area Chart - Production Cost Trend

## Testing

```bash
# Run all tests
pytest

# With coverage
pytest --cov=apps --cov-report=html

# Run specific app tests
pytest apps/accounts/tests.py
```

## License

MIT License
