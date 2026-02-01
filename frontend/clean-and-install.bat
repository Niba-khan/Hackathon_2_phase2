@echo off
echo Cleaning and rebuilding the frontend project...

cd /d "C:\Users\HT\Desktop\Hackathons\ph2\frontend"

echo Stopping any running processes...
taskkill /f /im node.exe >nul 2>&1

echo Removing .next directory...
rmdir /s /q .next >nul 2>&1

echo Removing node_modules...
rmdir /s /q node_modules >nul 2>&1

echo Removing package-lock.json...
del /f package-lock.json >nul 2>&1

echo Installing all dependencies...
npm install

if %errorlevel% equ 0 (
    echo Project cleaned and dependencies installed successfully!
    echo You can now run 'npm run dev' to start the development server.
) else (
    echo Error installing dependencies
)

pause