@echo off
echo ========================================
echo Educational Learning System Setup
echo ========================================
echo.

echo [1/4] Setting up backend...
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt

if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit backend\.env and add your API keys!
    echo - OPENAI_API_KEY
    echo - ANTHROPIC_API_KEY
    echo.
)

cd ..

echo.
echo [2/4] Backend setup complete!
echo.

echo [3/4] Setting up frontend...
cd frontend
call npm install

echo.
echo [4/4] Frontend setup complete!
echo.

cd ..

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit backend\.env and add your API keys
echo 2. Start backend: cd backend ^&^& venv\Scripts\activate ^&^& python main.py
echo 3. Start frontend: cd frontend ^&^& npm run dev
echo 4. Open http://localhost:5173 in your browser
echo.
echo For s2.dev integration, see S2_DEV_INTEGRATION.md
echo.
pause
