#!/bin/sh
# ------------------------------------------------------------------
#  SCP8 - Strategy Pattern P.O.C.
#  Compiles all sources into ./out and runs the demo.
#  Requires a JDK (Java 8 or newer) on the PATH.
# ------------------------------------------------------------------
set -e
if ! command -v javac >/dev/null 2>&1; then
    echo "[ERROR] javac not found. Please install a JDK and add it to PATH."
    exit 1
fi
mkdir -p out
javac -encoding UTF-8 -d out src/poc/strategy/*.java
echo
java -cp out poc.strategy.StrategyPocApp
