import csv
import random
import uuid
from datetime import datetime, timedelta

rows_needed = int(input("Enter number of rows to generate: "))

# -----------------------------
# Names
# -----------------------------
first_names_male = [
"Peter","Vincent","Joshua","Jordan","Arnold","Lance","Marvin",
"Adrian","Bryan","Kevin","Carlo","Miguel","Daniel","Jose"
]

first_names_female = [
"Cherry","Rizabelle","Maribel","Angelica","Patricia",
"Sarah","Andrea","Joy","Anna","Karen","Julia"
]

middle_names = [
"Santos","Flores","Ramos","Villanueva","Abad","Chua",
"Uy","Santiago","Garcia","Lopez","Torres","Reyes"
]

last_names = [
"Ocampo","Cruz","Agsalud","Santos","Santiago",
"Flores","Alvarez","Garcia","Mercado","Torres"
]

# -----------------------------
# Locations (City, Region)
# -----------------------------
locations = [
("Caloocan","NCR"),
("Quezon City","NCR"),
("Mandaue","Region VII"),
("Lipa","Region IV-A"),
("San Fernando","Region I"),
("Baguio","CAR"),
("Angeles City","Region III")
]

industries = [
"Healthcare",
"Information Technology",
"Government Employee",
"Finance and Accounting",
"Retail"
]

employers = [
"ACCENTURE","SM SUPERMALL","MEGAWORLD","CONCENTRIX",
"ALORICA","LBC EXPRESS","ILOILO DOCTORS","METRO RETAIL"
]

branches = [
"QC01","MNL01","CL01","PSG01","CEB01",
"BAG01","DVO01","ILO01","TAG01"
]

# -----------------------------
# Headers
# -----------------------------
headers = [
"_id","ID","CustomerFirstName","CustomerMiddleName","CustomerLastName","SUFFIX",
"CustomerType","Gender","CustomerBirthDate","BirthPlace","MotherName","Civilstatus",
"Nationality","IsMinor","IsPep","SourceOFfund","MonthlyIncome","Occupation",
"CreatedDate","Industrytype","Positions","Nameofemployer","RESPHONE","MOBPHONE",
"EMAIL","BranchCode","CompanyAddress","CustomerAddress1","CustomerAddress2",
"CustomerAddress3","CustomerAddress4","PRIMARYIDTYPE","PRIMARYID","ISSUEDATE",
"EXPIRYDATE","SukiCardPoints","CARDNO","ISSUINGBRANCH"
]

# -----------------------------
# Helper functions
# -----------------------------
def random_birthdate():
    start = datetime(1965,1,1)
    end = datetime(2005,12,31)
    delta = end - start
    d = start + timedelta(days=random.randint(0,delta.days))
    return d.strftime("%Y-%m-%dT00:00:00Z")

def random_created():
    start = datetime(2026,1,1)
    end = datetime(2026,1,31)
    delta = end - start
    d = start + timedelta(seconds=random.randint(0,delta.days*86400))
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")

def random_phone():
    prefixes = ["0917","0918","0919","0920","0921","0928","0930","0945","0956","0963","0981","0991"]
    return random.choice(prefixes) + str(random.randint(1000000,9999999))

def random_email(first,last):
    domains = ["gmail.com","yahoo.com"]
    return f"{first.lower()}{last.lower()}{random.randint(1,99)}@{random.choice(domains)}"

# -----------------------------
# Generate CSV
# -----------------------------
with open("CDMS_RAW_MMDDYY.csv","w",encoding="utf-16be",newline="") as f:

    writer = csv.writer(f, delimiter=",")
    writer.writerow(headers)

    for i in range(rows_needed):

        gender = random.choice(["M","F"])
        first = random.choice(first_names_male) if gender=="M" else random.choice(first_names_female)
        middle = random.choice(middle_names)
        last = random.choice(last_names)

        city, region = random.choice(locations)
        street_no = random.randint(1,999)
        street = f"{street_no} sample street"
        industry = random.choice(industries)
        employer = random.choice(employers)
        phone = random_phone()
        email = random_email(first,last)

        row = [
            uuid.uuid4().hex[:24],                        # _id
            33488465+i,                                   # ID
            first,                                        # CustomerFirstName
            middle,                                       # CustomerMiddleName
            last,                                         # CustomerLastName
            "",                                           # SUFFIX
            "USER",                                       # CustomerType
            gender,                                       # Gender
            random_birthdate(),                           # CustomerBirthDate
            city,                                         # BirthPlace
            "",                                           # MotherName
            "Filipino",                                   # Civilstatus
            "",                                           # Nationality
            "",                                           # IsMinor
            "",                                           # IsPep
            "",                                           # SourceOFfund
            "",                                           # MonthlyIncome
            industry,                                     # Occupation
            random_created(),                             # CreatedDate
            industry,                                     # Industrytype
            "",                                           # Positions
            employer,                                     # Nameofemployer
            "",                                           # RESPHONE
            phone,                                        # MOBPHONE
            email,                                        # EMAIL
            "",                                           # BranchCode
            street,                                       # CompanyAddress
            city.upper(),                                 # CustomerAddress1
            region,                                       # CustomerAddress2
            "PH",                                         # CustomerAddress3
            "",                                           # CustomerAddress4
            "primary",                                    # PRIMARYIDTYPE
            f"PR{1234567+i}",                             # PRIMARYID
            "",                                           # ISSUEDATE
            "",                                           # EXPIRYDATE
            "",                                           # SukiCardPoints
            "",                                           # CARDNO
            random.choice(branches)                       # ISSUINGBRANCH
        ]

        writer.writerow(row)


print("File generated: CDMS_Daily_RAW_MMDDYY.csv")
print("Need to rename it to CDMS_RAW_MMDDYY")