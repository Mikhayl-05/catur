@echo off
title Tictactoe-v2
color 0b

echo [1/2] Menjalankan Server Backend (Python Flask)...
:: Menjalankan app.py di jendela baru agar log tetap terlihat
start "AI Brain Server" cmd /c "python app.py"

echo [2/2] Menunggu server siap...
:: Memberi jeda 3 detik agar Flask benar-benar running sebelum browser dibuka
timeout /t 3 /nobreak > nul

echo Membuka Game di Browser...
:: Membuka file utama kamu
start "" "Tictactoe-v2.html"

echo.
echo Sistem Berjalan! Jangan tutup jendela "AI Brain Server" agar data tersimpan.
pause