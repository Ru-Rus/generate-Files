import csv
import random
from datetime import datetime, timedelta

# Ask user for number of rows
num_rows = int(input("Enter number of rows to generate: "))

# Headers
headers = [
    "Customer ID","Source System ID","Product Type","TransactionReferenceNumber","TransactionDate",
    "Transaction Amount","Principal","Discount","PurposeOfTransaction","TransactionStatus","CalcMode",
    "SCRate","Commission","ToBranchCode","FromBranchCode","LoanType","LoanProductType","LoanAmount",
    "MaturityDate","ActualClosedDate","Description","PawnItemDetails","Label","Value","RedemptionDate",
    "OldPNNumber","trxn_type","trxn_currency_code","Response","custom_ref_no","Status","BeneficiarySukiCard",
    "BeneficiaryLastName","BeneficiaryFirstName","BeneficiaryMiddleName","BeneficiaryAddress1",
    "BeneficiaryTelephoneNumber","BenificiarySukipoints","SenderSukiCard","SenderLastName","SenderFirstName",
    "SenderMiddleName","SenderAddress1","SenderBirthDate","SenderTelephoneNumber","SenderSukipoints"
]

# Sample lists of names
first_names = ["ROMAR","JEREMIE","LEO","HERMOSO","LEONARDO","STELLA","EDITH","MANUELITA","ALFRED","JOJIE"]
middle_names = ["A.","B.","C.","D.","E.","F.","G.","H.","I.","J.","K.","L.","M."]
last_names = ["TRINIDAD","MONTILLANO","TABANAO","VILCHES","RICO","SARAOS","MASAYON","LUMAGBAS","DIMALALUAN","GALES"]
cities = ["PALAWAN","DAVAO_CITY","ILOILO","LAGUNA","MANILA"]
branch_codes = ["PLW","BYD","CEA","ADF","PMQ","DMG","BBF","AYZ","AKD"]

# Helper to generate random transaction data
def random_transaction():
    ref_number = "PLW" + str(random.randint(6037000, 6037999))
    transaction_date = datetime(2025, 11, 1, random.randint(0,23), random.randint(0,59), random.randint(0,59))
    amount = round(random.uniform(500, 31000), 2)
    principal = amount - round(random.uniform(0, 50), 2)
    commission = round(amount * random.uniform(0.005, 0.01), 2)
    scrate = round(random.uniform(5,9),2)
    to_branch = random.choice(branch_codes)
    from_branch = random.choice(branch_codes)
    ben_first = random.choice(first_names)
    ben_middle = random.choice(middle_names)
    ben_last = random.choice(last_names)
    ben_city = random.choice(cities)
    ben_phone = "09" + "".join([str(random.randint(0,9)) for _ in range(9)])
    sender_first = random.choice(first_names)
    sender_middle = random.choice(middle_names)
    sender_last = random.choice(last_names)
    sender_birth = datetime(1990,1,1) + timedelta(days=random.randint(0,10000))
    sender_phone = "09" + "".join([str(random.randint(0,9)) for _ in range(9)])
    
    row = [
        "", "PEPP-IIS", "Domestic Remittance - SEND", ref_number, transaction_date.isoformat() + "Z",
        amount, principal, 0.0, "", 2, "Z15", scrate, commission, to_branch, from_branch,
        "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ben_last, ben_first,
        ben_middle, ben_city, ben_phone, "", "", sender_last, sender_first, sender_middle, "",
        sender_birth.strftime("%Y-%m-%d"), sender_phone, ""
    ]
    return row

# Generate data
data = [random_transaction() for _ in range(num_rows)]

# Save CSV
filename = "PEPP_TRANX_MMDDYY.csv"
with open(filename, "w", newline="", encoding="utf-16-be") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(data)

print(f"{num_rows} rows generated and saved to {filename}")