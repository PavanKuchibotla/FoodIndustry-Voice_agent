# Smart Food Inventory Management System

A modern, production-ready full-stack web application for restaurants and food warehouses to manage ingredient inventory efficiently using both manual input and voice-based updates.

## 🌟 Features

### Core Features
- **Authentication System**
  - User registration and login
  - JWT token-based security
  - Protected routes

- **Inventory Management**
  - Add, edit, delete food items
  - Multiple categories (Vegetables, Dairy, Meat, Spices, Beverages)
  - Quantity and unit tracking
  - Expiry date tracking
  - Minimum stock alerts
  - Inventory status (low stock, expired items)

- **Voice Commands Integration**
  - Web Speech API for voice input
  - NLP-based command parsing
  - Examples:
    - "Add 5 kg onions"
    - "Reduce 2 liters milk"
    - "Show low stock items"
    - "Check stock of tomatoes"
  - Floating voice button with pulse animation
  - Full command logging

- **Analytics Dashboard**
  - Total inventory items count
  - Category breakdown with pie charts
  - Low stock alerts
  - Expired items tracking
  - Recent activity logs
  - Total inventory value calculation

- **Advanced UI/UX**
  - Modern glassmorphism design
  - Smooth animations with Framer Motion
  - Responsive dashboard layout
  - Dark sidebar navigation
  - Toast notifications
  - Loading states

## 🛠️ Tech Stack

### Frontend
- **React.js** with Vite (fast build tool)
- **Tailwind CSS** (advanced styling with custom components)
- **React Router** (navigation)
- **Axios** (HTTP client)
- **Framer Motion** (animations)
- **Chart.js** (data visualization)
- **Web Speech API** (voice input)

### Backend
- **Python FastAPI** (high-performance REST API)
- **SQLAlchemy** (ORM)
- **SQLite** (development database)
- **JWT** (authentication)
- **Pydantic** (data validation)

### DevOps
- **Docker & Docker Compose** (containerization)
- **Environment configuration** (.env files)

## 📁 Project Structure

```
smart-food-inventory/
├── backend/
│   ├── app/
│   │   ├── core/
│   │   │   ├── config.py          # Configuration settings
│   │   │   ├── database.py        # Database setup
│   │   │   ├── security.py        # JWT & password utilities
│   │   │   └── __init__.py
│   │   ├── models/
│   │   │   ├── models.py          # SQLAlchemy models (User, FoodItem, InventoryLog)
│   │   │   └── __init__.py
│   │   ├── schemas/
│   │   │   ├── schemas.py         # Pydantic schemas
│   │   │   └── __init__.py
│   │   ├── routes/
│   │   │   ├── auth.py            # Authentication endpoints
│   │   │   ├── inventory.py       # Inventory management endpoints
│   │   │   ├── analytics.py       # Analytics endpoints
│   │   │   ├── voice.py           # Voice command endpoints
│   │   │   └── __init__.py
│   │   ├── services/
│   │   │   ├── user_service.py    # User business logic
│   │   │   ├── food_item_service.py
│   │   │   ├── voice_command_service.py
│   │   │   └── __init__.py
│   │   ├── main.py                # FastAPI app entry point
│   │   └── __init__.py
│   ├── requirements.txt           # Python dependencies
│   ├── .env                       # Environment variables
│   ├── Dockerfile                 # Backend Docker image
│   └── .dockerignore
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx         # Top navigation bar
│   │   │   ├── Sidebar.jsx        # Left sidebar menu
│   │   │   ├── StatCard.jsx       # Dashboard stat cards
│   │   │   ├── Button.jsx         # Reusable button component
│   │   │   ├── VoiceButton.jsx    # Floating voice button
│   │   │   ├── Toast.jsx          # Notification alerts
│   │   │   ├── InventoryTable.jsx # Data table
│   │   │   ├── Modal.jsx          # Modal dialog
│   │   │   └── index.js           # Component exports
│   │   ├── pages/
│   │   │   ├── LoginPage.jsx      # Login page
│   │   │   ├── Dashboard.jsx      # Main dashboard
│   │   │   ├── InventoryPage.jsx  # Inventory management
│   │   │   ├── LowStockPage.jsx   # Low stock alerts
│   │   │   ├── ExpiredPage.jsx    # Expired items
│   │   │   └── index.js           # Page exports
│   │   ├── layouts/
│   │   │   └── MainLayout.jsx     # Main app layout
│   │   ├── services/
│   │   │   ├── api.js             # API client with all endpoints
│   │   │   └── __init__.py
│   │   ├── hooks/
│   │   │   └── useAuth.js         # Custom hooks (auth, inventory, voice)
│   │   ├── styles/
│   │   │   └── index.css          # Tailwind & global styles
│   │   ├── utils/
│   │   ├── App.jsx                # Root React component
│   │   └── main.jsx               # React entry point
│   ├── public/
│   ├── package.json                # NPM dependencies
│   ├── vite.config.js             # Vite configuration
│   ├── tailwind.config.js         # Tailwind CSS config
│   ├── postcss.config.js          # PostCSS config
│   ├── index.html                 # HTML entry point
│   ├── Dockerfile                 # Frontend Docker image
│   └── .dockerignore
├── docker-compose.yml             # Docker compose orchestration
├── .gitignore
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+ & npm
- Docker & Docker Compose (optional)
- Git

### Option 1: Local Development Setup

#### 1. Clone the Repository
```bash
cd smart-food-inventory
```

#### 2. Setup Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (already provided)
# Verify .env file exists with necessary settings

# Run migrations and start server
cd ..
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at: `http://localhost:8000`
- API Documentation: `http://localhost:8000/api/docs`
- ReDoc: `http://localhost:8000/api/redoc`

#### 3. Setup Frontend

```bash
# In new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at: `http://localhost:5173`

#### 4. First Login

**Default Test Credentials:**
- Username: `admin`
- Password: `admin123`

If database doesn't have users:
1. Register a new account at the registration page
2. Login with those credentials

### Option 2: Docker Compose Setup

```bash
# From project root directory
docker-compose up -d

# Wait for containers to start (30-40 seconds)
# Backend: http://localhost:8000
# Frontend: http://localhost:5173
# API Docs: http://localhost:8000/api/docs
```

**Stop containers:**
```bash
docker-compose down
```

**View logs:**
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
```

## 📡 API Endpoints

### Authentication
```
POST /api/v1/auth/register          # Register new user
POST /api/v1/auth/login             # Login user
GET  /api/v1/auth/me                # Get current user
```

### Inventory Management
```
GET    /api/v1/inventory            # Get all items
POST   /api/v1/inventory            # Create new item
GET    /api/v1/inventory/{id}       # Get item by ID
PUT    /api/v1/inventory/{id}       # Update item
DELETE /api/v1/inventory/{id}       # Delete item
GET    /api/v1/inventory/low-stock  # Get low stock items
GET    /api/v1/inventory/expired    # Get expired items
GET    /api/v1/inventory/category/{cat}  # Get items by category
POST   /api/v1/inventory/{id}/adjust-quantity  # Adjust quantity
```

### Analytics
```
GET /api/v1/analytics/stats         # Get inventory statistics
GET /api/v1/analytics/category-stats  # Get category breakdown
GET /api/v1/analytics/dashboard     # Get complete dashboard data
GET /api/v1/analytics/logs          # Get activity logs
```

### Voice Commands
```
POST /api/v1/voice/command          # Process voice command
GET  /api/v1/voice/test             # Test voice parsing
```

## 🎤 Voice Commands Examples

The application supports natural language voice commands:

**Adding Items:**
- "Add 5 kg onions"
- "Put 10 liters milk"
- "Increase 2 pieces chicken"

**Reducing Items:**
- "Reduce 2 liters milk"
- "Take 5 kg rice"
- "Consume 1 kg salt"

**Checking Stock:**
- "Check stock of onions"
- "How much milk is left"
- "What is the stock of tomatoes"

**Viewing Alerts:**
- "Show low stock items"
- "Show expired items"
- "List inventory"

## 🎨 Advanced Tailwind CSS Features Used

- **Glassmorphism**: Transparent cards with backdrop blur
- **Gradients**: Custom orange-to-secondary gradients
- **Custom Colors**: Extended color palette (primary, secondary, danger)
- **Animations**: Keyframe animations (pulse, slide-in, fade-in)
- **Responsive Grid**: Grid layouts that adapt to screen size
- **Shadows**: Layered shadows for depth
- **Transitions**: Smooth transitions on all interactive elements

## 🔐 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: bcrypt for password security
- **CORS Configuration**: Restricted to trusted origins
- **Protected Routes**: All protected routes require authentication
- **Environment Variables**: Sensitive configuration in .env files
- **Database Encryption**: Ready for production upgrades

## 📊 Database Schema

### Users Table
```sql
- id (Primary Key)
- username (Unique)
- email (Unique)
- hashed_password
- full_name
- is_active
- created_at
- updated_at
```

### Food Items Table
```sql
- id (Primary Key)
- user_id (Foreign Key to Users)
- name
- category
- quantity
- unit
- min_stock
- price
- location
- expiry_date
- description
- is_active
- created_at
- updated_at
```

### Inventory Logs Table
```sql
- id (Primary Key)
- user_id (Foreign Key)
- food_item_id (Foreign Key)
- action (add, update, delete, voice_command)
- quantity_before
- quantity_after
- quantity_change
- voice_command (stores raw voice text)
- notes
- timestamp
```

## 🔧 Configuration

### Backend Environment Variables (.env)
```env
DATABASE_URL=sqlite:///./inventory.db
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
API_V1_STR=/api/v1
PROJECT_NAME=Smart Food Inventory Management
VERSION=1.0.0
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
```

### Frontend Environment Variables
```bash
VITE_API_URL=http://localhost:8000/api/v1
```

## 📈 Performance Optimizations

- **Vite**: Lightning-fast development and build
- **React Lazy Loading**: Code splitting for routes
- **Database Indexes**: Indexed queries for fast lookups
- **API Caching**: Efficient API response handling
- **Image Optimization**: Lazy loading of images
- **CSS Minification**: Production-ready CSS

## 🚀 Production Deployment

### Preparing for Production

1. **Backend**
   - Change SECRET_KEY in .env
   - Use PostgreSQL instead of SQLite
   - Enable HTTPS
   - Setup environment-specific configs
   - Configure proper logging
   - Setup database backups

2. **Frontend**
   - Build for production: `npm run build`
   - Deploy dist/ folder to CDN or static hosting
   - Configure API URL for production
   - Enable compression and caching

3. **Docker**
   - Use multi-stage builds to reduce image size
   - Push to Docker Registry
   - Use environment-specific compose files

### Deployment Options
- **Vercel**: For frontend (React)
- **Heroku**: For backend (FastAPI)
- **AWS/Azure/GCP**: Full stack deployment
- **DigitalOcean**: VPS with Docker
- **Railway/Render**: Easy deployment platforms

## 🐛 Troubleshooting

### Backend Issues
```bash
# Port 8000 already in use
lsof -i :8000
kill -9 <PID>

# Database locked
rm backend/inventory.db

# Dependency issues
pip install --upgrade -r requirements.txt
```

### Frontend Issues
```bash
# Port 5173 already in use
npm run dev -- --port 5174

# Module not found
rm -rf node_modules package-lock.json
npm install

# CORS errors
Check CORS_ORIGINS in backend .env
```

### Voice Recognition Issues
- Chrome/Edge: Fully supported
- Firefox: Enabled by default
- Safari: Supported (iOS 14.5+)
- Ensure HTTPS in production for Web Speech API

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Framer Motion](https://www.framer.com/motion/)
- [Chart.js](https://www.chartjs.org/)
- [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)

## 📝 License

This project is open source and available under the MIT License.

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 🎉 Project Summary

This production-ready system provides:
- ✅ Complete authentication system
- ✅ Full inventory management
- ✅ Voice command integration
- ✅ Real-time analytics dashboard
- ✅ Beautiful, responsive UI
- ✅ Docker containerization
- ✅ Comprehensive error handling
- ✅ Secure API design
- ✅ Well-documented code
- ✅ Ready for deployment

**Happy Inventory Management! 🚀**
