import csv
import random
import uuid
from datetime import datetime, timedelta

headers = [
"_id","ID","CustomerFirstName","CustomerMiddleName","CustomerLastName","SUFFIX",
"CustomerType","Gender","CustomerBirthDate","BirthPlace","MotherName","Civilstatus",
"Nationality","IsMinor","IsPep","SourceOFfund","MonthlyIncome","Occupation",
"CreatedDate","Industrytype","Positions","Nameofemployer","RESPHONE","MOBPHONE",
"EMAIL","BranchCode","CompanyAddress","CustomerAddress1","CustomerAddress2",
"CustomerAddress3","CustomerAddress4","PRIMARYIDTYPE","PRIMARYID","ISSUEDATE",
"EXPIRYDATE","SukiCardPoints","CARDNO","ISSUINGBRANCH"
]

first_names = [
"Rizabelle","Chabelita","Lexter","Primo","Anne","Carlo","Maria","John",
"Kevin","Daniel","Sarah","Angel","Patrick","Nicole","Karen","Juan","Jose",
"Maria","Ana","Mark","John","Michael","James","Paul","Daniel","Carlo","Carla",
"Paolo","Paula","Angelo","Angel","Joshua","Jasmine","Jerome","Jerica","Ryan","Rhea",
"Russell","Ruth","Patrick","Patricia","Kevin","Katherine","Christian","Christine",
"Adrian","Andrea","Anthony","Antonio","Anton","Arthur","Arnold","Albert","Alfred",
"Allan","Aldrin","Aileen","Aira","Alyssa","Bea","Bianca","Ben","Benjamin","Bryan",
"Brandon","Brian","Caroline","Catherine","Charlene","Cherry","Clarissa","Cristina",
"Danica","Dennis","Derrick","Diana","Dominic","Edgar","Edward","Edwin","Elaine",
"Elena","Erica","Erick","Erwin","Felix","Fernando","Francis","Frances","Gabriel",
"Gabriela","Gerald","Gina","Grace","Hannah","Harold","Hazel","Ian","Irene","Isabel",
"Ivan","Jasper","Jean","Jeffrey","Jessa","Jocelyn","Joel","Jonathan","Jordan","Joy",
"Judith","Julian","Karen","Kenneth","Kristine","Kyle","Lance","Leo","Leah","Leslie",
"Lester","Liza","Louie","Lucas","Luis","Manny","Marian","Maribel","Marvin","Matthew",
"Melanie","Michelle","Miguel","Monica","Nathan","Nicole","Noel","Norman","Oliver",
"Pamela","Peter","Philip","Ralph","Raymond","Rea","Regina","Rene","Ricardo","Robert",
"Ronald","Rose","Roy","Samuel","Sarah","Sharon","Sheila","Sophia","Stanley","Stephanie",
"Steven","Teresa","Theodore","Timothy","Vanessa","Victor","Vincent","Vince","Wilfred",
"William"
]

middle_names = [
"Julio","Eks","Managbanag","Aradilla","Tinio","Reyes","Santos","Lopez",
"Cruz","Garcia","Valdez","Tan","Uy","Lim","Santos","Reyes","Cruz","Bautista","Garcia",
"Mendoza","Torres","Flores","Rivera","Ramos","Gonzales","Lopez","Aquino","Castro",
"Navarro","Domingo","Villanueva","Salazar","De Leon","Santiago","Mercado","Pascual",
"Ocampo","Delos Santos","Rosales","Velasco","Estrada","Alvarez","Aguilar","Pineda","Padilla",
"Soriano","Manalo","Abad","Cabrera","Del Rosario","Francisco","Lim","Tan","Yu","Co","Go","Sy",
"Uy","Ang","Chua","Kho","Ong"
]

last_names = [
"Tolentino","Suelto","Israel","Ramos","Agsalud","Dela Cruz",
"Navarro","Salazar","Domingo","Torres","Velasco","Rivera","Santos","Reyes",
"Cruz","Garcia","Mendoza","Torres","Flores","Rivera","Ramos","Gonzales",
"Lopez","Aquino","Castro","Navarro","Domingo","Villanueva","Salazar","De Leon",
"Santiago","Mercado","Pascual","Ocampo","Delos Santos","Rosales","Velasco","Estrada",
"Alvarez","Aguilar","Pineda","Padilla","Soriano","Manalo","Abad","Cabrera","Del Rosario",
"Francisco"
]

cities = [
    "Quezon City","Manila","Caloocan","Las Pinas","Makati","Malabon","Mandaluyong","Marikina",
    "Muntinlupa","Navotas","Paranaque","Pasay","Pasig","San Juan","Taguig","Valenzuela",
    "Cebu City","Mandaue","Lapu-Lapu","Davao City","Tagum","Panabo","Butuan","Cagayan de Oro",
    "Iligan","Zamboanga City","Baguio","Dagupan","San Fernando","Angeles City","Tarlac City",
    "Batangas City","Lipa","Calamba","San Pablo","Legazpi","Naga","Tacloban","Ormoc","Dumaguete",
    "Roxas City","Bacolod","Iloilo City","General Santos","Koronadal"
]

regions = [
    "NCR","CAR","Region I","Region II","Region III","Region IV-A","Region IV-B","Region V",
    "Region VI","Region VII","Region VIII","Region IX","Region X","Region XI","Region XII",
    "Region XIII","BARMM"
]

industries = [
"Finance and Accounting","Government Employee",
"Information Technology","Retail","Healthcare",""
]


city_region_map = {
"Quezon City":"NCR",
"Manila":"NCR",
"Caloocan":"NCR",
"Las Pinas":"NCR",
"Makati":"NCR",
"Malabon":"NCR",
"Mandaluyong":"NCR",
"Marikina":"NCR",
"Muntinlupa":"NCR",
"Navotas":"NCR",
"Paranaque":"NCR",
"Pasay":"NCR",
"Pasig":"NCR",
"San Juan":"NCR",
"Taguig":"NCR",
"Valenzuela":"NCR",

"Cebu City":"Region VII",
"Mandaue":"Region VII",
"Lapu-Lapu":"Region VII",

"Davao City":"Region XI",
"Tagum":"Region XI",
"Panabo":"Region XI",

"Butuan":"Region XIII",

"Cagayan de Oro":"Region X",
"Iligan":"Region X",

"Zamboanga City":"Region IX",

"Baguio":"CAR",

"Dagupan":"Region I",
"San Fernando":"Region I",

"Angeles City":"Region III",
"Tarlac City":"Region III",

"Batangas City":"Region IV-A",
"Lipa":"Region IV-A",
"Calamba":"Region IV-A",
"San Pablo":"Region IV-A",

"Legazpi":"Region V",
"Naga":"Region V",

"Tacloban":"Region VIII",
"Ormoc":"Region VIII",

"Dumaguete":"Region VII",

"Roxas City":"Region VI",
"Bacolod":"Region VI",
"Iloilo City":"Region VI",

"General Santos":"Region XII",
"Koronadal":"Region XII"
}

def random_birthdate():
    start = datetime(1965,1,1)
    end = datetime(2005,12,31)
    delta = end - start
    random_days = random.randrange(delta.days)
    return (start + timedelta(days=random_days)).strftime("%Y-%m-%dT00:00:00Z")

def random_created():
    start = datetime(2026,1,1)
    delta = timedelta(days=random.randint(0,30),
                      seconds=random.randint(0,86400))
    return (start + delta).strftime("%Y-%m-%dT%H:%M:%SZ")

def random_phone():
    return "09" + "".join([str(random.randint(0,9)) for _ in range(9)])

def random_email(first,last):
    return (first+last+str(random.randint(1,99))+"@gmail.com").lower()

def generate_row(i):
    first = random.choice(first_names)
    middle = random.choice(middle_names)
    last = random.choice(last_names)

    city = random.choice(list(city_region_map.keys()))
    region = city_region_map[city]

    row = [
        str(26400000 + i),
        "WLT@" + str(33480000 + i),
        first,
        middle,
        last,
        "",
        "USER",
        random.choice(["M","F"]),
        random_birthdate(),
        city,
        "",
        "",
        "Filipino",
        "",
        "",
        "",
        "",
        "",
        random_created(),
        random.choice(industries),
        "",
        "",
        "",
        random_phone(),
        random_email(first,last),
        "",
        "",
        f"{random.randint(1,999)} sample street",
        city.upper(),
        region,
        "PH",
        "primary",
        "",
        "",
        "",
        "",
        "",
        ""
    ]

    return row

def generate_csv(rows, filename):
    with open(filename,"w",encoding="utf-16be",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)

        for i in range(rows):
            writer.writerow(generate_row(i))

if __name__ == "__main__":
    rows = int(input("Enter number of rows: "))
    generate_csv(rows,"PPAY_Customer_Daily.csv")
    print("File generated: PPAY_Customer_Daily.csv")
    print("You need to follow this Format PPAY_MMDDYY")