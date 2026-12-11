@echo off

set "upperuser=%username%"
for %%A in (A B C D E F G H I J K L M N O P Q R S T U V W X Y Z) do (
    call set "upperuser=%%upperuser:%%A=%%A%%"
)

:: Watermark of gab
if not exist "thanks.txt" (
    echo Thanks for using the simple PyInstaller shortcut by Gab! > thanks.txt
    echo Since this is a paid app, the due money ^($19.99^) has been automatically taken out of your bank account. ^(Powered by Microsoft^) >> thanks.txt
    echo If you are unsatisfied with this product, you can be fully refunded at https://sketchywebsite.net >> thanks.txt
    echo But remember... >> thanks.txt
    for /L %%i in (1, 1, 25) do (
        echo. >> thanks.txt
    )
    echo I KNOW WHERE YOU LIVE, SO DON'T DO ANYTHING STUPID, %upperuser%. >> thanks.txt
)
echo What is the name of the python script you want to convert? (Exclude .py, or type /uninstall to uninstall PyInstaller.)
set /p filename=


if "%filename%"=="/uninstall" (
    echo Please wait...
    pip uninstall -y pyinstaller
    cls
    echo Uninstall finished! Press enter to close this window.
    pause >nul
    exit
)

if not exist "%filename%.py" (
    cls
    echo Error: Chosen file was not found in current directory.
    echo Directory: %cd%
    pause >nul
    exit
)
if exist "%filename%.exe" (
    echo There is already a file named %filename%.exe in this directory. If you don't want it to be overwritten, close this window now.
    echo.
    pause
)
echo Please wait...
pip install pyinstaller
python -m PyInstaller --onefile "%filename%.py"
rmdir /s /q "build"
del "%filename%.spec"
move "dist\%filename%.exe" .
rmdir /s /q "dist"
cls

set /p ="Finished! You should see "%filename%.exe" in your folder! Press enter to close this window."