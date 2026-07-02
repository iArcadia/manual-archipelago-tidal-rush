@echo off
setlocal

set "SCRIPT_DIR=%~dp0"

:: Folder name to archive
set "DIR=tidal_rush"

:: Full path to the folder (located next to this script)
set "SOURCE=%SCRIPT_DIR%%DIR%"

if not exist "%SOURCE%" (
    echo Folder not found: %SOURCE%
    pause
    exit /b 1
)

:: Output one directory above the script
set "PARENT=%SCRIPT_DIR%..\" 

set "ZIP=%PARENT%%DIR%.zip"
set "OUTPUT=%PARENT%%DIR%.apworld"

echo.
echo Creating ZIP: %ZIP%

if exist "%ZIP%" del /f /q "%ZIP%"
if exist "%OUTPUT%" del /f /q "%OUTPUT%"

powershell -NoProfile -Command ^
"Compress-Archive -Path '%SOURCE%' -DestinationPath '%ZIP%' -Force"

if errorlevel 1 (
    echo Compression failed.
    pause
    exit /b 1
)

rename "%ZIP%" "%DIR%.apworld"

echo Done.
echo Output: %OUTPUT%
pause
endlocal