@echo off
setlocal enabledelayedexpansion

:: Папки
set rootDir=%~dp0
set buildDir=%rootDir%build
set distDir=%rootDir%dist
set tempDir=%rootDir%temp

:: Очистка и создание папок
if exist "%buildDir%" rd /s /q "%buildDir%"
if exist "%distDir%" rd /s /q "%distDir%"
if exist "%tempDir%" rd /s /q "%tempDir%"
mkdir "%buildDir%"
mkdir "%distDir%"
mkdir "%tempDir%"

:: Чтение версии
set /p version=<version.txt

:: Метка времени
for /f "tokens=1-4 delims=. " %%a in ("%date%") do (
    set day=%%a
    set month=%%b
    set year=%%c
)
for /f "tokens=1-2 delims=: " %%a in ("%time%") do (
    set hour=%%a
    set minute=%%b
)
set timestamp=%year%%month%%day%_%hour%%minute%

:: Имя архива
set archiveName=Workout_v%version%_%timestamp%.zip

:: Копирование файлов
xcopy workout.py "%buildDir%" /Y >nul
xcopy README.md "%buildDir%" /Y >nul
xcopy CHANGELOG.md "%buildDir%" /Y >nul
xcopy version.txt "%buildDir%" /Y >nul
xcopy config.json "%buildDir%" /Y >nul

:: Копирование папок
xcopy interface "%buildDir%\interface" /E /I /Y >nul
xcopy input "%buildDir%\input" /E /I /Y >nul
xcopy output "%buildDir%\output" /E /I /Y >nul
xcopy logs "%buildDir%\logs" /E /I /Y >nul

:: Сборка interface.exe
echo 🔧 Сборка interface.exe...
pyinstaller --onefile interface\interface.py --distpath "%distDir%" --workpath "%tempDir%" --specpath "%tempDir%"

:: Проверка сборки
if exist "%distDir%\interface.exe" (
    echo ✅ interface.exe создан
) else (
    echo ❌ Ошибка: interface.exe не создан
    pause
    exit /b
)

:: Упаковка архива
powershell -Command "Compress-Archive -Path '%buildDir%\*' -DestinationPath '%distDir%\%archiveName%'"

:: Проверка архива
if exist "%distDir%\%archiveName%" (
    echo ✅ Архив создан: %archiveName%
) else (
    echo ❌ Архив не создан
    pause
    exit /b
)

:: Открытие папки dist
start "" "%distDir%"
echo 🟢 Готово!
pause
