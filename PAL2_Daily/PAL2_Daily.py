import csv
import random
import string
from datetime import datetime, timedelta

headers = [
    "Customer ID","Source System ID","Product Type",
    "TransactionReferenceNumber","TransactionDate","TransactionAmount",
    "Principal","Discount","PurposeOfTransaction","TransactionStatus",
    "CalcMode","SCRate","Commission","ToBranchCode","FromBranchCode",
    "LoanType","LoanProductType","LoanAmount","MaturityDate",
    "ActualClosedDate","Description","PawnItemDetails","Label","Value",
    "RedemptionDate","OldPNNumber","trxn_type","trxn_currency_code",
    "Response","custom_ref_no","BeneficiarySukiCard",
    "BeneficiaryLastName","BeneficiaryFirstName",
    "BeneficiaryMiddleName","BeneficiaryAddress1",
    "BeneficiaryTelephoneNumber","BenificiarySukipoints",
    "SenderSukiCard","SenderLastName","SenderFirstName",
    "SenderMiddleName","SenderAddress1","SenderBirthDate",
    "SenderTelephoneNumber","SenderSukipoints"
]

first_names = [
    "JUDY","MARIA","JOHN","CARLO","ANNE","PAUL","DANIEL",
    "MARK","ANGEL","PATRICK","SARAH","KEVIN","MICHAEL",
    "JOSHUA","NICOLE","JAMES","JOSE","JUAN"
]

middle_names = [
    "MAGBANUA","REYES","SANTOS","CRUZ","LOPEZ",
    "GARCIA","RAMOS","MENDOZA","TORRES"
]

last_names = [
    "CALDERON","DELA CRUZ","RAMOS","NAVARRO",
    "SANTOS","REYES","GARCIA","TORRES","SALAZAR"
]

branch_codes = [
    "AAA"
]

pawn_items = [
    "ONE PC(S) YG CREOLLA EARRINGS",
    "ONE PC(S) YG DAMASCUS NECKLACE",
    "ONE PC(S) YG LADIES' RING",
    "ONE PC(S) YG BRACELET",
    "ONE PC(S) YG NECKLACE",
    "ONE PC(S) YG PENDANT"
]

pawn_details = [
    ("Color", "Yellow Gold", "YG"),
    ("Design", "", "Creolla"),
    ("Karat", "", "21K"),
    ("Customized Design", "", "DAMASCUS"),
    ("Weight", "", "5.2G"),
    ("Condition", "", "GOOD")
]

purposes = [
    "BUDGET",
    "TUITION",
    "MEDICAL",
    "EMERGENCY",
    "BUSINESS"
]

def random_date(start_year=2019, end_year=2025):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)

    delta = end - start
    random_days = random.randint(0, delta.days)

    return start + timedelta(days=random_days)

def format_date(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")

def random_phone():
    return "09" + "".join(str(random.randint(0, 9)) for _ in range(9))

def random_amount():
    return round(random.randint(3000, 50000) / 100 * 100, 1)

def random_reference():
    branch = random.choice(branch_codes)
    year = random.randint(2019, 2025)
    number = str(random.randint(1, 9999999)).zfill(7)

    return f"{branch}-{year}-{number}"

def random_oldpn():
    chars = string.hexdigits.upper()

    return "".join(random.choice(chars) for _ in range(32))

def random_birthdate():
    start = datetime(1950, 1, 1)
    end = datetime(2004, 12, 31)

    delta = end - start
    random_days = random.randint(0, delta.days)

    return format_date(start + timedelta(days=random_days))

def generate_row():
    first = random.choice(first_names)
    middle = random.choice(middle_names)
    last = random.choice(last_names)

    amount = random_amount()

    trans_date = random_date()
    maturity_date = trans_date + timedelta(days=30)
    actual_closed = maturity_date + timedelta(days=random.randint(30, 180))
    redemption = maturity_date + timedelta(days=1)

    branch = random.choice(branch_codes)

    description = random.choice(pawn_items)

    pawn_detail = random.choice(pawn_details)

    row = [
        "",                                     # Customer ID
        "PAL2",                                 # Source System ID
        "Pawning",                              # Product Type
        random_reference(),                     # TransactionReferenceNumber
        format_date(trans_date),                # TransactionDate
        amount,                                 # TransactionAmount
        "",                                     # Principal
        "",                                     # Discount
        random.choice(purposes),                # PurposeOfTransaction
        "2",                                    # TransactionStatus
        "",                                     # CalcMode
        "",                                     # SCRate
        "",                                     # Commission
        branch,                                 # ToBranchCode
        "",                                     # FromBranchCode
        "1",                                    # LoanType
        "1",                                    # LoanProductType
        amount,                                 # LoanAmount
        format_date(maturity_date),             # MaturityDate
        format_date(actual_closed),             # ActualClosedDate
        description,                            # Description
        pawn_detail[0],                         # PawnItemDetails
        pawn_detail[1],                         # Label
        pawn_detail[2],                         # Value
        format_date(redemption),                # RedemptionDate
        random_oldpn(),                         # OldPNNumber
        "",                                     # trxn_type
        "",                                     # trxn_currency_code
        "",                                     # Response
        "",                                     # custom_ref_no
        "",                                     # BeneficiarySukiCard
        "",                                     # BeneficiaryLastName
        "",                                     # BeneficiaryFirstName
        "",                                     # BeneficiaryMiddleName
        "",                                     # BeneficiaryAddress1
        "",                                     # BeneficiaryTelephoneNumber
        "",                                     # BenificiarySukipoints
        "",                                     # SenderSukiCard
        last,                                   # SenderLastName
        first,                                  # SenderFirstName
        middle,                                 # SenderMiddleName
        "",                                     # SenderAddress1
        random_birthdate(),                     # SenderBirthDate
        random_phone(),                         # SenderTelephoneNumber
        ""                                      # SenderSukipoints
    ]

    return row

def generate_csv(rows, filename):
    with open(filename, "w", encoding="utf-16be", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(headers)

        for _ in range(rows):
            writer.writerow(generate_row())

if __name__ == "__main__":
    rows = int(input("Enter number of rows: "))

    filename = "PAL2_Daily.csv"

    generate_csv(rows, filename)

    print(f"File generated: {filename}")
    print("Rename using format: PAL2_MMDDYY.csv")