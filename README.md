# CafeLink.AI - Smart Café Management System

A comprehensive full-stack web-based Café Management System with AI-powered features built with Flask, MySQL, and modern JavaScript.

## Features

### Core Modules
- **User Management** - Role-based access (Customer, Staff, Admin)
- **Menu System** - Dynamic menu with categories, items, and customization options
- **Order Management** - Real-time order placement and tracking
- **Inventory Management** - Stock tracking with low-stock alerts
- **Payment System** - Multiple payment methods with receipt generation
- **AI Recommendations** - Smart menu suggestions based on order history and popularity
- **AI Chat Assistant** - Rule-based chatbot for customer support
- **Reporting & Analytics** - Sales reports, dashboard metrics, and charts
- **Real-time Notifications** - WebSocket-based order updates
- **Staff Communication** - Internal messaging system

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: MySQL
- **Real-time**: Flask-SocketIO
- **Charts**: Chart.js
- **Icons**: Font Awesome

## Installation

### Prerequisites
- Python 3.8+
- MySQL Server
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
```bash
cd cafelink-ai
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup MySQL Database**
```bash
mysql -u root -p
```

```sql
CREATE DATABASE cafelink;
USE cafelink;
SOURCE database/schema.sql;
SOURCE database/seed_data.sql;
```

5. **Configure environment variables** (optional)
```bash
export DB_HOST=localhost
export DB_USER=root
export DB_PASSWORD=your_password
export DB_NAME=cafelink
```

6. **Run the application**
```bash
cd backend
python cafelink_app.py
```

7. **Access the application**
Open your browser and go to `http://localhost:5000`

## Demo Accounts

| Role   | Username    | Password    |
|--------|-------------|-------------|
| Admin  | admin       | password123 |
| Staff  | staff1      | password123 |
| Staff  | staff2      | password123 |
| Customer| customer1  | password123 |
| Customer| customer2  | password123 |

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/me` - Get current user

### Menu
- `GET /api/menu` - Get full menu
- `GET /api/menu/items/<id>` - Get menu item details

### Orders
- `GET /api/orders` - Get orders
- `POST /api/orders` - Create new order
- `PUT /api/orders/<id>/status` - Update order status

### Inventory
- `GET /api/inventory` - Get inventory items
- `POST /api/inventory` - Add inventory item (Admin)
- `PUT /api/inventory/<id>` - Update inventory item

### AI Features
- `GET /api/ai/recommendations` - Get AI menu recommendations
- `POST /api/ai/chat` - AI chat assistant

### Reports
- `GET /api/reports/dashboard` - Dashboard statistics

### Notifications
- `GET /api/notifications` - Get notifications
- `PUT /api/notifications/<id>/read` - Mark notification as read

## Project Structure

```
cafelink-ai/
├── backend/
│   └── cafelink_app.py      # Flask application
├── frontend/
│   └── index.html           # Main HTML template
├── static/
│   ├── css/
│   │   └── styles.css       # Main stylesheet
│   └── js/
│       └── app.js           # Frontend application
├── database/
│   ├── schema.sql           # Database schema
│   └── seed_data.sql        # Sample data
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Key Features Explained

### AI Recommendations
The system provides personalized menu recommendations based on:
- User's order history
- Popular items across all customers
- Trending items (last 7 days)
- User preferences

### Real-time Updates
WebSocket connections provide:
- Live order status updates
- New order notifications for staff
- Staff-to-staff messaging

### Order Tracking
Customers can track their orders through statuses:
- Pending → Confirmed → Preparing → Ready → Served

### Inventory Management
Automatic inventory deductions when orders are placed, with low-stock alerts.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT License

## Support

For support, email support@cafelink.ai or open an issue on GitHub.

---

Built with ☕ by CafeLink.AI Team
