# Transaction CSV Generator

This Python script generates a CSV file containing simulated transaction data with customizable rows. It is designed to match a specific format for financial transaction records.

## Features

- Prompts for the number of rows to generate.
- Generates random data for:
  - Transaction Reference Number
  - Transaction Date
  - Transaction Amount, Principal, and Commission
  - Beneficiary and Sender details (First, Middle, Last Names, City, Phone)
- Includes all required headers.
- Saves the file in UTF-16BE encoding for compatibility.

## Requirements

- Python 3.x

## Installation

1. Clone or download this repository.
2. Ensure Python 3 is installed on your system.
3. Navigate to the project directory.

## Usage

1. Run the script:

```bash
python PEPP_Trans.py