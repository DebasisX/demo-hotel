# Quick Start Guide

## Quick Setup (5 minutes)

### Step 1: Install MongoDB
- **Option A (Local)**: Download and install from [mongodb.com](https://www.mongodb.com/try/download/community)
- **Option B (Cloud)**: Use [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) (free tier available)

### Step 2: Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from .env.example)
# Windows:
copy .env.example .env
# macOS/Linux:
cp .env.example .env

# Edit .env and add your MongoDB URI
# For local: mongodb://localhost:27017/
# For Atlas: mongodb+srv://user:pass@cluster.mongodb.net/
```

### Step 3: Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
`npm install`
```

### Step 4: Run the Application

**Terminal 1 - Start MongoDB (if using local):**
```bash
# Windows (as Administrator)
net start MongoDB

# macOS
brew services start mongodb-community

# Linux
sudo systemctl start mongod
```

**Terminal 2 - Start Backend:**
```bash
cd backend
# Make sure venv is activated
python app.py
```
Backend runs on: http://localhost:5000

**Terminal 3 - Start Frontend:**
```bash
cd frontend
npm start
```
Frontend runs on: http://localhost:3000

## That's it! 🎉

Open your browser to http://localhost:3000 and start exploring!

## Common Issues

**MongoDB not running:**
- Check if MongoDB service is running
- Verify connection string in `.env`

**Port 5000 already in use:**
- Change port in `backend/app.py`: `app.run(debug=True, port=5001)`

**Port 3000 already in use:**
- React will automatically use the next available port

**Module not found errors:**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again
- For frontend: run `npm install` again

