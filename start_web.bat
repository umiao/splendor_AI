@echo off
echo Installing dependencies...
cd web
call npm install
echo.
echo Starting development server...
call npm run dev
