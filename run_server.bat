@echo off
echo Starting Hacking Sim local server...
echo.
echo This will start a web server on port 8000.
echo Open your browser and go to: http://localhost:8000/Game.html
echo.
echo Press Ctrl+C to stop the server when you're done.
echo.
python -m http.server 8000
pause 