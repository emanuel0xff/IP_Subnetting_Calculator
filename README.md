# IP Subnetting Calculator

![Python](https://img.shields.io/badge/Language-Python-blue) ![Project](https://img.shields.io/badge/Type-Networking%20Utility-orange)

## Overview
This project is a **Python-based IP Subnetting Calculator** that allows users to generate subnet details from a given network and export the results into an Excel file.  

It was designed to practice **Python programming, networking concepts, and file I/O,** and overall allow me to do my homework more effciently since I already felt confident on being able to calculate by hand.

## Motivation
* Trying to get my CSC200 done more efficiently
* Practice file I/O in python with excel intergration

## Key Takeaways
* Improved knowledge of subnetting and IP calculations
* Gained experience with error handling in Python
* Learned how to integrate pandas + openpyxl for Excel exports

## Features
- Accepts **base network in CIDR format** (e.g., `192.168.10.0/24`)
- Accepts **new subnet prefix** (e.g., `/27`)
- Generates:
  - Subnet network addresses
  - Subnet masks
  - Broadcast addresses
  - First & last usable hosts
  - Host ranges
  - Usable host counts
- **Exports results to Excel** (`subnets.xlsx`)
- Built-in **error checking**:
  - Detects invalid IPs and prefixes
  - Validates that new prefix is larger than base prefix
  - Handles invalid user input (non-integers, malformed CIDR)
  - Gracefully handles Excel file save errors (e.g., if file is locked)

## Project Structure

--------------------------------------------------------------------------------------------------------
| File / Folder                                 | Description                                          |
|-----------------------------------------------|------------------------------------------------------|
| `IP_Address_Calculator_With_Excel_Storage.py` | Main script with subnetting logic and error handling |
| `requirements.txt`                            | Python dependencies (`pandas`, `openpyxl`)           |
| `venv/`                                       | Local virtual environment (ignored in Git)           |
--------------------------------------------------------------------------------------------------------

## How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/<username>/IP-Subnet-Calculator.git
   cd IP-Subnet-Calculator
2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/active # on linux
   # OR
   venv\Source\activate # on windows
3. **Installing dependencies**
   ```bash
   python3 -m pip install -r requirements.txt
4. Run the script
   ```bash
   python IP_Address_Calculator_With_Excel_Storage.py
