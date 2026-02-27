# Quick Start Guide

## 🚀 5-Minute Quick Start (Local Development)

### Prerequisites Check
- Python 3.11+: `python --version`
- Node.js 18+: `node --version`
- npm: `npm --version`

### Step 1: Backend Setup (Terminal 1)
```bash
cd backend
python -m venv venv

# Activate (Windows):
venv\Scripts\activate
# Or (Mac/Linux):
source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
✅ Backend running at: http://localhost:8000

### Step 2: Frontend Setup (Terminal 2)
```bash
cd frontend
npm install
npm run dev
```
✅ Frontend running at: http://localhost:5173

### Step 3: Test the Application
1. Open: http://localhost:5173
2. You should see the login page
3. Register a new account or use test credentials
4. Explore the dashboard!

---

## 🐳 Docker Quick Start (Recommended)

```bash
# Make sure Docker and Docker Compose are installed
docker --version
docker-compose --version

# Start all services
docker-compose up -d

# Wait 30-40 seconds, then visit:
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
# API Docs: http://localhost:8000/api/docs

# View logs
docker-compose logs -f

# Stop everything
docker-compose down
```

---

## 📋 Default Test Account

After first time setup:
- **Username**: admin
- **Password**: admin123

Or register a new account on the registration page.

---

## 🎤 Try Voice Commands

Once logged in:
1. Click the 🎤 orange button (bottom right)
2. Speak a command:
   - "Add 5 kg onions"
   - "Show low stock items"
   - "Check stock of milk"
3. See the inventory update in real-time!

---

## 📊 Explore Features

### Dashboard
- View inventory statistics
- See items by category
- Check low stock alerts
- Monitor expired items

### Inventory Page
- Add new food items
- Edit quantities and details
- Delete items
- Track expiry dates

### Low Stock Alerts
- See items below threshold
- Quick restock functionality
- Visual indicators

### Expired Items
- View expired items
- Remove them from inventory
- Track disposal

---

## 🔧 Common Commands

### Backend Commands
```bash
# Run server with reload
python -m uvicorn app.main:app --reload

# Access API documentation
http://localhost:8000/api/docs

# Run tests (if added)
pytest

# Format code
black app/
```

### Frontend Commands
```bash
# Development server
npm run dev

# Build production
npm run build

# Preview build
npm run preview

# Lint code
npm run lint
```

### Docker Commands
```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down

# Clean up
docker-compose down -v
```

---

## 🆘 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000

# Kill process and try again
# Update CORS_ORIGINS in .env if needed
```

### Frontend won't connect to backend
```bash
# Check backend is running
curl http://localhost:8000/health

# Check frontend .env for correct API URL
# Check browser console for errors
```

### Voice commands not working
- Use Chrome, Edge, or Safari
- Check browser permissions (microphone)
- Speak clearly and in English
- Backend must be running

---

## 📚 Next Steps

1. **Customize**: Edit colors, branding, features
2. **Database**: Switch to PostgreSQL for production
3. **Deploy**: Use Docker + cloud platform
4. **Scale**: Add caching, optimize queries
5. **Monitor**: Setup logging and monitoring

---

## 🎉 You're All Set!

Start building amazing inventory management features! 🚀

For detailed documentation, see: README.md
