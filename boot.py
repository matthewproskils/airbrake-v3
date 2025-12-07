# boot.py
# Minimal initialization, runs before main.py

from machine import Pin

# Optional: onboard LED for status
led = Pin(25, Pin.OUT)
led.off()

# Optional: disable REPL on USB if you want to free up UART (not needed usually)
# import sys
# sys.stdout = None
# sys.stdin = None
