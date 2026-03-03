# Project step by step
# Step 1: Log into the company system

import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 0.3

# Open browser (Chrome)
pyautogui.press("win")
pyautogui.write("chrome or edge or firefox")
pyautogui.press("enter")

# Access the link
pyautogui.write("https://Company.example.com")
pyautogui.press("enter")
time.sleep(3)

# Step 2: Log in
pyautogui.click(x=685, y=451)
pyautogui.write("Userlogin.example@gmail.com")
pyautogui.press("tab")
pyautogui.write("your password")
pyautogui.click(x=000, y=000)
time.sleep(3)

# Step 3: Import product database
table = pd.read_csv("products.list.csv")

print(table)

# Step 4: Register products
for row in table.index:

    # Click on code field note: to know the coordinates of the field use pyautogui.displayMousePosition()
    pyautogui.click(x=000, y=000)

    # Fill fields
    pyautogui.write(str(table.loc[row, "code"]))
    pyautogui.press("tab")

    pyautogui.write(str(table.loc[row, "brand"]))
    pyautogui.press("tab")

    pyautogui.write(str(table.loc[row, "type"]))
    pyautogui.press("tab")

    pyautogui.write(str(table.loc[row, "category"]))
    pyautogui.press("tab")

    pyautogui.write(str(table.loc[row, "unit_price"]))
    pyautogui.press("tab")

    pyautogui.write(str(table.loc[row, "cost"]))
    pyautogui.press("tab")

    notes = table.loc[row, "notes"]
    if not pd.isna(notes):
        pyautogui.write(str(notes))

    pyautogui.press("tab")
    pyautogui.press("enter")

    # Scroll to top
    pyautogui.scroll(6000)