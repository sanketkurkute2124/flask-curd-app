# Flask CRUD API

A professional Flask API for managing items with CRUD operations and database integration.

## Project Structure

```
flask-curd-app/
├── app/                    # Main application package
│   ├── __init__.py        # Application factory
│   ├── models/            # Database models
│   │   ├── __init__.py
│   │   └── item.py        # Item model
│   ├── routes/            # API routes
│   │   ├── __init__.py
│   │   └── items.py       # Items endpoints
│   ├── templates/         # HTML templates (if needed)
│   └── static/            # Static files (CSS, JS)
│       ├── css/
│       └── js/
├── config/                # Configuration
│   ├── __init__.py
│   └── config.py          # Config classes
├── tests/                 # Unit tests
├── venv/                  # Virtual environment
├── run.py                 # Application entry point
├── requirements.txt       # Dependencies
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Application
```bash
python run.py
```

Server runs at: `http://localhost:5000`

## API Endpoints

### Create Item
```http
POST /api/items
Content-Type: application/json

{
  "name": "Product Name",
  "price": 99.99,
  "description": "Product description"
}
```

### Get All Items
```http
GET /api/items?page=1&per_page=10
```

### Get Single Item
```http
GET /api/items/1
```

### Update Item
```http
PUT /api/items/1
Content-Type: application/json

{
  "name": "Updated Name",
  "price": 129.99,
  "description": "Updated description"
}
```

### Delete Item
```http
DELETE /api/items/1
```

## Environment Variables

Create `.env` file:
```
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///items.db
```

## Testing with Thunder Client

1. Open Thunder Client in VS Code
2. Create requests for each endpoint
3. Save requests in a collection for reuse

## Production Deployment

Set environment variables:
```bash
export FLASK_ENV=production
export SECRET_KEY=your-production-secret
export DATABASE_URL=postgresql://user:pass@host/db
```

## Database Configuration

### SQLite (Development)
Default - no setup needed

### PostgreSQL (Production)
```bash
pip install psycopg2-binary
# Update DATABASE_URL in .env
```

### MySQL
```bash
pip install mysql-connector-python
# Update DATABASE_URL in .env
```
