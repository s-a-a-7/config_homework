@echo off
if not exist output mkdir output

echo === Server ===
python main.py -i tests\valid\server.conf -o output\server.yaml
echo Result: output\server.yaml

echo === Game ===
python main.py -i tests\valid\game.conf -o output\game.yaml
echo Result: output\game.yaml

echo === App ===
python main.py -i tests\valid\app.conf -o output\app.yaml
echo Result: output\app.yaml

echo ------------------------------------------------------------
echo === Invalid syntax ===
python main.py -i tests\invalid\bad_syntax.conf -o output\bad_syntax.yaml
if %ERRORLEVEL% EQU 0 (
    echo Error: The converter did not detect a syntax error!
    exit /b 1
) else (
    echo As expected: a syntax error has been detected.
)

echo === Invalid var ===
python main.py -i tests\invalid\undefined_var.conf -o output\undefined_var.yaml
if %ERRORLEVEL% EQU 0 (
    echo Error: The converter did not detect a syntax error!
    exit /b 1
) else (
    echo As expected: a syntax error has been detected.
)

echo ------------------------------------------------------------
echo Done. Files in output\