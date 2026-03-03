# 🚀 Product Registration Automation

A Python-based RPA (Robotic Process Automation) script that automates
product registration in a web-based company system using CSV data.

------------------------------------------------------------------------

## 📌 Overview

This project automates:

-   Opening Google Chrome
-   Logging into the company system
-   Reading product data from a CSV file
-   Filling out the registration form automatically
-   Submitting each product
-   Repeating the process until all records are completed

The purpose is to eliminate repetitive manual data entry tasks.

------------------------------------------------------------------------

## 🛠 Technologies Used

-   Python 3.x\
-   PyAutoGUI (UI automation)\
-   Pandas (CSV processing)

------------------------------------------------------------------------

## 📂 Project Structure

product-registration-automation/ │ ├── automation.py ├──
products.list.csv ├── requirements.txt └── README.md

------------------------------------------------------------------------

## 📊 CSV File Format

The file `products.list.csv` must contain the following columns:

  Column Name   Required   Description
  ------------- ---------- ------------------
  code          Yes        Product code
  brand         Yes        Brand name
  type          Yes        Product type
  category      Yes        Product category
  unit_price    Yes        Unit price
  cost          Yes        Product cost
  notes         No         Additional notes

### Example

code,brand,type,category,unit_price,cost,notes\
1234,Nike,Shoes,Sports,299.90,180.00,Limited edition\
5678,Apple,Smartphone,Electronics,4999.00,3500.00,

------------------------------------------------------------------------

## ⚙️ Installation

1.  Clone the repository:

git clone
https://github.com/your-username/product-registration-automation.git\
cd product-registration-automation

2.  Install dependencies:

pip install -r requirements.txt

Or manually:

pip install pyautogui pandas

------------------------------------------------------------------------

## ▶️ How to Run

python automation.py

Before running:

-   Ensure Google Chrome is installed
-   Ensure `products.list.csv` is in the same directory
-   Keep screen resolution consistent
-   Do not move the mouse during execution

------------------------------------------------------------------------

## ⚠️ Limitations

-   Uses fixed screen coordinates (resolution dependent)
-   No dynamic wait handling
-   No login validation
-   Sensitive to UI layout changes

------------------------------------------------------------------------

## 📈 Future Improvements

-   Migrate to Selenium for DOM-based automation
-   Add logging system
-   Add error handling
-   Add environment variable support
-   Add execution reports

------------------------------------------------------------------------

## 📜 License

MIT License
