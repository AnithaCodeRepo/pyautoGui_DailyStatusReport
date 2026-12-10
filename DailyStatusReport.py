import pyautogui
import pyperclip
import time
import os
import re
import subprocess
from datetime import datetime

# ==========================================
# STEP 1: CONFIGURATION
# ==========================================

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1

weather_url = "https://weather.com/in/karnataka/city/bengaluru/tenday"

# Today's date and time
now = datetime.now()

date_time = now.strftime("%Y-%m-%d %H:%M:%S")
today = now.strftime("%Y-%m-%d")

# ==========================================
# STEP 2: PROJECT DIRECTORY
# ==========================================

# Use the directory where this Python script is located
project_dir = os.path.dirname(os.path.abspath(__file__))

# Create output folder inside project directory
output_dir = os.path.join(
    project_dir, "Daily_Status_Report"
)

os.makedirs(output_dir, exist_ok=True)

# Output file paths
excel_file = os.path.join(
    output_dir,
    f"daily_report_{today}.xlsx"
)

screenshot_file = os.path.join(
    output_dir,
    f"daily_report_screenshot_{today}.png"
)

raw_file = os.path.join(
    output_dir,
    "weather_page_text.txt"
)

# ==========================================
# STEP 3: OPEN GOOGLE CHROME
# ==========================================

print("Step1: Open chrome browser")
time.sleep(2)

pyautogui.hotkey('win','r')
time.sleep(1)
pyautogui.write('chrome')
time.sleep(1)
pyautogui.press('enter')
time.sleep(3)

print("Step2: Goto weather website")
#pyautogui.hotkey('command','t',interval=0.1)
#time.sleep(1)
pyautogui.write(weather_url,interval=0.15)
time.sleep(1)
pyautogui.press('enter')
print("Google Chrome opened successfully.")

time.sleep(20)

# ==========================================
# STEP 4: COPY WEATHER INFORMATION
# ==========================================

pyautogui.hotkey("ctrl", "a")
time.sleep(1)
pyautogui.hotkey("ctrl", "c")

time.sleep(3)

page_text = pyperclip.paste()

# Save raw copied webpage text
with open(raw_file, "w", encoding="utf-8") as f:
    f.write(page_text)

print("Weather webpage content copied.")

# ==========================================
# STEP 5: EXTRACT TEMPERATURE
# ==========================================

temperature_matches = re.findall(
    r"\b\d{1,2}\s*°\s*[CF]?\b",
    page_text
)

if temperature_matches:
    temperature = temperature_matches[0]

    weather_info = (
        "Bengaluru Weather Temperature: "
        + temperature
    )
else:
    weather_info = (
        "Temperature not detected - "
        "manual verification required"
    )

print("Fetched information:", weather_info)

# ==========================================
# STEP 6: OPERATIONAL COMMENT
# ==========================================

if temperature_matches:
    comment = "Weather information captured successfully."
else:
    comment = "Manual weather verification required."

# ==========================================
# STEP 7: OPEN MICROSOFT EXCEL
# ==========================================

pyautogui.hotkey("win", "r")
time.sleep(2)

pyautogui.write("excel", interval=0.1)
pyautogui.press("enter")

time.sleep(12)

# Create new workbook
pyautogui.press("enter")
time.sleep(20)

# ==========================================
# STEP 8: ENTER REPORT DATA
# ==========================================

report_data = (
    "Date & Time\tFetched Information\tOperational Comment\n"
    f"{date_time}\t{weather_info}\t{comment}"
)

pyperclip.copy(report_data)

pyautogui.hotkey("ctrl", "home")
pyautogui.hotkey("ctrl", "v")

time.sleep(3)

# Auto-fit columns
pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("alt", "h")
pyautogui.press("o")
pyautogui.press("i")

time.sleep(2)

# ==========================================
# STEP 9: SAVE EXCEL FILE
# ==========================================

pyautogui.hotkey("ctrl", "s")
time.sleep(3)

# Enter output file path
pyperclip.copy(excel_file)

pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("ctrl", "v")

pyautogui.press("enter")

time.sleep(5)

# Handle possible confirmation
pyautogui.press("enter")

time.sleep(2)

print("Excel report saved successfully.")


# ==========================================
# STEP 10: TAKE SCREENSHOT
# ==========================================

screenshot = pyautogui.screenshot()

screenshot.save(screenshot_file)

print("Screenshot saved successfully.")

# ==========================================
# STEP 11: COMPLETION
# ==========================================

print("\n====================================")
print("DAILY STATUS REPORT COMPLETED")
print("====================================")

print("Date & Time:", date_time)
print("Weather:", weather_info)
print("Comment:", comment)

print("\nProject Directory:", project_dir)
print("Output Directory:", output_dir)

print("\nExcel File:", excel_file)
print("Screenshot:", screenshot_file)
print("Raw Data:", raw_file)
