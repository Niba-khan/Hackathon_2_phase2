@echo off
echo Installing dependencies for the frontend...
cd /d "C:\Users\HT\Desktop\Hackathons\ph2\frontend"

echo Removing .next cache directory...
rmdir /s /q .next >nul 2>&1

echo Installing all dependencies from package.json...
npm install

if %errorlevel% equ 0 (
    echo Dependencies installed successfully!
    echo You can now run 'npm run dev' to start the development server.
) else (
    echo Error installing dependencies
    pause
)