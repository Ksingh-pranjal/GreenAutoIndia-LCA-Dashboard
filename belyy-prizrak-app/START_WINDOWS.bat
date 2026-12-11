@echo off
set ROOT=%~dp0

echo ============================================
echo  BELYY PRIZRAK - LOCAL PRESENTATION MVP
echo ============================================

if not exist "%ROOT%backend\.venv" (
  echo Creating Python virtual environment...
  py -m venv "%ROOT%backend\.venv"
)

if not exist "%ROOT%frontend\node_modules" (
  echo Installing frontend packages. This may take a few minutes...
  pushd "%ROOT%frontend"
  call npm install
  popd
)

start "Belyy Prizrak API" /D "%ROOT%backend" cmd /k "call .venv\Scripts\activate && pip install -r requirements.txt && uvicorn main:app --reload --port 8000"
start "Belyy Prizrak Web App" /D "%ROOT%frontend" cmd /k "npm run dev"

echo.
echo API: http://localhost:8000/api/health
echo Website: http://localhost:5173
echo Wait for both terminal windows to finish starting, then open the website.
pause
