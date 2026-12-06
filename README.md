# generate-Files

[![CI](https://github.com/Ru-Rus/generate-Files/actions/workflows/ci.yml/badge.svg)](https://github.com/Ru-Rus/generate-Files/actions/workflows/ci.yml)
[![Python 3](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies: None](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-10B981?style=flat-square)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=flat-square)](./LICENSE)

A lightweight, zero-dependency collection of **Python 3** scripts for generating synthetic daily batch CSV files (**CDMS**, **PAL2**, **PEPP**, and **PPAY**) encoded in **UTF-16BE** for ETL, QA, and data-pipeline testing.

---

## Available Generators

| Folder | Script | Data Domain | Default Output File | Expected Target Name | Encoding |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`CDMS_Daily`](./CDMS_Daily) | `CDMS_Daily.py` | Customer demographic & KYC records | `CDMS_Daily_RAW_MMDDYY.csv` | `CDMS_RAW_MMDDYY` | UTF-16BE |
| [`PAL2_Daily`](./PAL2_Daily) | `PAL2_Daily.py` | Pawning & loan transaction records | `PAL2_Daily.csv` | `PAL2_MMDDYY.csv` | UTF-16BE |
| [`PEPP_Trans_daily`](./PEPP_Trans_daily) | `PEPP_Trans.py` | Domestic remittance transaction records | `PEPP_TRANX_MMDDYY.csv` | `PEPP_TRANX_MMDDYY.csv` | UTF-16BE |
| [`PPAY_Customer_Daily`](./PPAY_Customer_Daily) | `PPAY_Customer_Daily.py` | Customer master & loyalty card records | `PPAY_Customer_Daily.csv` | `PPAY_MMDDYY` | UTF-16BE |

---

## Requirements

- **Python 3.8+** (uses only the Python standard library: `csv`, `random`, `uuid`, `string`, `datetime` — no `pip install` needed).

---

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Ru-Rus/generate-Files.git
cd generate-Files
```

Run any generator from its folder and enter the desired row count when prompted:

### 1. CDMS Daily Customer Records
```bash
cd CDMS_Daily
python3 CDMS_Daily.py
# Enter number of rows to generate: 1000
# -> Generates: CDMS_Daily_RAW_MMDDYY.csv
```

### 2. PAL2 Daily Pawning Transactions
```bash
cd PAL2_Daily
python3 PAL2_Daily.py
# Enter number of rows: 1000
# -> Generates: PAL2_Daily.csv
```

### 3. PEPP Daily Remittance Transactions
```bash
cd PEPP_Trans_daily
python3 PEPP_Trans.py
# Enter number of rows to generate: 1000
# -> Generates: PEPP_TRANX_MMDDYY.csv
```

### 4. PPAY Daily Customer Records
```bash
cd PPAY_Customer_Daily
python3 PPAY_Customer_Daily.py
# Enter number of rows: 1000
# -> Generates: PPAY_Customer_Daily.csv
```

> [!TIP]
> All generated CSV files are **UTF-16BE** encoded to match downstream ETL / enterprise ingestion specs. After generation, replace `MMDDYY` with the target batch date if required by your pipeline.

---

## Repository Structure

```text
generate-Files/
├── CDMS_Daily/
│   ├── CDMS_Daily.py
│   └── ReadMe.md
├── PAL2_Daily/
│   ├── PAL2_Daily.py
│   └── readme.md
├── PEPP_Trans_daily/
│   ├── PEPP_Trans.py
│   └── readme.md
├── PPAY_Customer_Daily/
│   ├── PPAY_Customer_Daily.py
│   └── Readme.md
├── LICENSE
└── README.md
```

---

## License

Licensed under the [MIT License](./LICENSE).
