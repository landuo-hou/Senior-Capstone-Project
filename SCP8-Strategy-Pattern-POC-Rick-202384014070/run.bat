@echo off
setlocal
rem ------------------------------------------------------------------
rem  SCP8 - Strategy Pattern P.O.C.
rem  Compiles all sources into .\out and runs the demo.
rem  Requires a JDK (Java 8 or newer) on the PATH.
rem ------------------------------------------------------------------
where javac >nul 2>nul
if errorlevel 1 (
    echo [ERROR] javac not found. Please install a JDK and add it to PATH.
    exit /b 1
)
if not exist out mkdir out
javac -encoding UTF-8 -d out src\poc\strategy\*.java
if errorlevel 1 (
    echo [ERROR] Compilation failed.
    exit /b 1
)
echo.
java -cp out poc.strategy.StrategyPocApp
endlocal
