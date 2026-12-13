# Minimalist Floating System HUD

A lightweight, borderless, transparent system monitor overlay built with Python and PyQt5. It floats on top of all windows and displays real-time system metrics horizontally (**CPU**, **TEMP**, **RAM**, **NET**).

## Features
- **Borderless & Transparent:** Clean text with shadow for readability, no solid backgrounds or window frames.
- **Always on Top:** Stays above other active windows.
- **Draggable:** Click and drag anywhere on the HUD to reposition it on your screen.
- **Real-time Monitoring:** Smoothly tracks CPU usage, CPU temperature, RAM usage, and Network speed.

## Requirements
- Python 3.x
- `PyQt5`
- `psutil`

## Installation & Running
1. Install dependencies:
   ```bash
   pip install PyQt5 psutil
   ```
2. Run the HUD:
   ```bash
   python sys_hud.py
   ```

## How to Close / Exit HUD
Since this is a frameless overlay window without a close button, you can close it by:
1. **Via Command Prompt / Terminal:**
   Run the following command to terminate the Python process:
   ```bash
   taskkill /f /im python.exe
   ```
2. **Via Windows Task Manager:**
   - Press `Ctrl + Shift + Esc`.
   - Find **Python**, right-click it, and select **End Task**.
