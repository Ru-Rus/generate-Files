README

Overview
Script generates synthetic PAL2 pawning transaction records.
Output stored as CSV encoded in UTF-16BE.
Format matches provided PAL2 header structure.

Requirements
Python 3.x installed.

Setup

Save script as PAL2_Daily.py

Open terminal in same folder.

Run

Windows or Linux

# python PAL2_Daily.py

Program prompt appears

Enter number of rows:

Example

Enter number of rows: 1000

Output

PAL2_Daily.csv created in same folder.

Rename file using format:

PAL2_MMDDYY.csv

Example:

PAL2_051226.csv

File properties

• Encoding: UTF-16BE
• Format: CSV
• Header row included
• Random transaction references
• Random pawn item descriptions
• Random sender information
• Random loan amounts
• Random transaction dates
• Random maturity dates
• Random redemption dates
• Random branch codes

Sample Product Type

• Pawning

Sample PurposeOfTransaction

• BUDGET
• TUITION
• MEDICAL
• EMERGENCY
• BUSINESS