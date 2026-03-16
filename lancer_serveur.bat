@echo off
REM Se place dans le dossier du projet
cd /d "%~dp0"

REM Lance le serveur Django
python manage.py runserver

REM Garde la fenêtre ouverte après l'arrêt
pause