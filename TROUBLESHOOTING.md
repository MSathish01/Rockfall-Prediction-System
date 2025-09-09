# Troubleshooting FAQ - Rockfall MVP

## Common Issues and Solutions

### 1. Python Environment Issues

**Problem**: `ModuleNotFoundError` when running scripts
**Solution**:
```bash
# Ensure virtual environment is activated
cd rockfall-mvp
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# or
venv\Scripts\activate.bat    # Windows CMD
# or  
source venv/bin/activate     # Linux/Mac

# Install dependencies
pip install fastapi uvicorn pandas numpy scikit-learn requests joblib python-dotenv
```

### 2. API Server Won't Start

**Problem**: `ModuleNotFoundError: No module named 'app'`
**Solution**:
```bash
# Make sure you're in the backend directory
cd rockfall-mvp/backend

# Start server from backend directory
python -m uvicorn app.main:app --reload --port 8000

# Alternative: Use Python path
PYTHONPATH=. python -m uvicorn app.main:app --reload --port 8000
```

**Problem**: Port 8000 already in use
**Solution**:
```bash
# Use different port
python -m uvicorn app.main:app --reload --port 8001

# Or kill existing process
netstat -ano | findstr :8000
taskkill /PID <process_id> /F
```

### 3. Model Training Issues

**Problem**: `FileNotFoundError: data/synthetic_rockfall_data.csv not found`
**Solution**:
```bash
# Run data generation first
cd backend
python simulate_dataset.py
python train_model.py
```

**Problem**: `sklearn` import errors
**Solution**:
```bash
pip install scikit-learn==1.3.2
# If issues persist, try:
pip uninstall scikit-learn
pip install scikit-learn
```

### 4. Frontend Issues

**Problem**: `npm: command not found`
**Solution**:
```bash
# Install Node.js from https://nodejs.org
# Verify installation
node --version
npm --version
```

**Problem**: Frontend build fails
**Solution**:
```bash
cd frontend
rm -rf node_modules package-lock.json  # Clean install
npm install
npm run dev
```

**Problem**: API connection errors in frontend
**Solution**:
```javascript
// Check API URL in Dashboard.jsx
const API_BASE_URL = 'http://localhost:8000'

// Verify CORS is enabled in backend
// Check app/main.py has:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 5. Data Simulator Issues

**Problem**: Simulator can't connect to API
**Solution**:
```bash
# Check API is running first
curl http://localhost:8000/health
# or visit http://localhost:8000/docs

# Run simulator
cd backend
python stream_simulator.py
```

**Problem**: Permission denied on Windows
**Solution**:
```bash
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 6. Database Connection Issues

**Problem**: MongoDB connection fails
**Solution**:
```bash
# Check environment variables
echo $MONGODB_URI

# Test connection
python -c "import pymongo; client = pymongo.MongoClient('your_uri'); print('Connected!')"

# For development, you can skip MongoDB:
# Just don't set MONGODB_URI - system will use in-memory storage
```

### 7. Deployment Issues

**Problem**: Heroku build fails
**Solution**:
```bash
# Check Python version in runtime.txt
echo "python-3.11.6" > runtime.txt

# Verify Procfile
echo "web: uvicorn backend.app.main:app --host=0.0.0.0 --port=\${PORT:-8000}" > Procfile

# Check requirements.txt has all dependencies
pip freeze > requirements.txt
```

**Problem**: Vercel deployment fails
**Solution**:
```bash
# Check build settings in vercel.json or dashboard:
# Framework: Vite
# Root Directory: frontend  
# Build Command: npm run build
# Output Directory: dist
```

### 8. Development Workflow Issues

**Problem**: Changes not reflected
**Solution**:
```bash
# Backend: Ensure --reload flag is used
python -m uvicorn app.main:app --reload

# Frontend: Check dev server is running
npm run dev

# Clear browser cache: Ctrl+Shift+R (hard refresh)
```

**Problem**: CORS errors in browser
**Solution**:
```python
# In backend/app/main.py, add:
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 9. Performance Issues

**Problem**: API responses are slow
**Solution**:
```python
# Optimize model loading (load once on startup, not per request)
# Add caching for recent predictions
# Use async operations where possible
```

**Problem**: Frontend is slow
**Solution**:
```javascript
// Reduce refresh interval
const REFRESH_INTERVAL = 5000  // 5 seconds instead of 2

// Limit data points in charts
const sortedData = filteredData.slice(-30)  // Last 30 points only
```

### 10. Quick Verification Commands

**Check if everything is working:**
```bash
# 1. Test model
cd backend
python quick_test.py

# 2. Test API (in another terminal)
python -m uvicorn app.main:app --reload

# 3. Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/latest

# 4. Test prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"site_id":"S1","slope_angle_deg":36.2,"rainfall_mm_last24h":42.0,"vibration_g_rms":0.08,"soil_moisture_pct":31.5,"rock_temp_c":28.4,"prev_minor_slips_count":2}'

# 5. Test frontend (in another terminal)
cd frontend
npm run dev
```

### 11. Emergency Reset

**If everything breaks, start fresh:**
```bash
# 1. Delete and recreate virtual environment
rm -rf venv
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\Activate.ps1

# 2. Reinstall packages
pip install fastapi uvicorn pandas numpy scikit-learn requests joblib python-dotenv

# 3. Regenerate data and model
cd backend
python simulate_dataset.py
python train_model.py

# 4. Test model
python quick_test.py

# 5. Start API
python -m uvicorn app.main:app --reload

# 6. Reinstall frontend (in new terminal)
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### 12. Getting Help

**Resources:**
- FastAPI Documentation: https://fastapi.tiangolo.com/
- React Documentation: https://react.dev/
- Scikit-learn Documentation: https://scikit-learn.org/
- Deployment guides in `deployment/` folder

**Common Error Messages:**
- `ModuleNotFoundError`: Check virtual environment and package installation
- `EADDRINUSE`: Port already in use, try different port
- `CORS error`: Check CORS middleware configuration
- `404 Not Found`: Check API endpoint URLs and routing

**Debug Mode:**
```bash
# Enable debug logging
export DEBUG=True
python -m uvicorn app.main:app --reload --log-level debug

# Check logs
tail -f uvicorn.log
```

**For production deployment:**
- Use environment variables for sensitive data
- Enable HTTPS
- Set up proper error monitoring
- Configure database backups
- Set up CI/CD pipeline
