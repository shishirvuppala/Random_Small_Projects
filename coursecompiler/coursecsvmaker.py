import re
import pandas as pd
from bs4 import BeautifulSoup
import csv

INPUT_FILE = "courselists.txt"
OUTPUT_FILE = "courses.csv"


def clean_text(x):
    if x is None:
        return ""

    x = x.replace("\xa0", " ")
    x = x.replace("\n", " ")

    x = re.sub(r"\s+", " ", x)

    return x.strip()


def clean_venue(x):

    x = clean_text(x)

    x = x.replace("FullSemester", "")
    x = x.strip()

    if x.startswith("Class Room :"):
        x = x[len("Class Room :"):].strip()

    return x


def clean_slot(x):

    if x is None:
        return ""

    lines = [
        clean_text(line)
        for line in x.splitlines()
    ]

    lines = [line for line in lines if line]

    if not lines:
        return ""

    first = lines[0]

    # Normal slot like 10, X1, etc.
    if first != "L":
        return first

    slots = []

    for line in lines[1:]:

        m = re.search(r"-(L\d+|\d+[A-Z]?)-", line)

        if m:
            slots.append(m.group(1))

    return "-".join(slots)

def clean_instructors(x):

    if x is None:
        return ""

    lines = [
        clean_text(line)
        for line in x.splitlines()
    ]

    cleaned = []

    for line in lines:

        if not line:
            continue

        line = re.sub(r"^[AI]\s*-\s*", "", line)

        cleaned.append(line)

    return ", ".join(cleaned)

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    content = f.read()


# Split into department sections
parts = re.split(r"--- DEPT:\s*(.*?)\s*---", content)

rows = []

# parts format:
# [before_text, dept1, html1, dept2, html2, ...]

for i in range(1, len(parts), 2):

    dept = parts[i].strip()
    html = parts[i + 1]

    soup = BeautifulSoup(html, "html.parser")

    tables = soup.find_all("table")

    target_table = None

    # Find table containing "Course Code"
    for table in tables:

        txt = table.get_text(" ", strip=True)

        if "Course Code" in txt and "Course Name" in txt:
            target_table = table
            break

    if target_table is None:
        print(f"Could not find course table for {dept}")
        continue

    trs = target_table.find_all("tr")

    for tr in trs:

        tds = tr.find_all("td")

        if len(tds) < 13:
            continue

        cols = [td.get_text("\n", strip=True) for td in tds]

        course_code = clean_text(cols[2])

        # Skip junk rows
        if not re.search(r"[A-Z]{1,4}\s*\d+", course_code):
            continue

        row = {
            "Department": dept,
            "Course Code": course_code,
            "Course Name": clean_text(cols[3]),
            "Course Type": clean_text(cols[4]),
            "Course Category": clean_text(cols[5]),
            "Instructors": clean_instructors(cols[6]),
            "Venue": clean_venue(cols[7]),
            "Slot": clean_slot(cols[8]),
            "Division": clean_text(cols[9]),
            "Reg Limit": clean_text(cols[11]),
        }

        if(row["Course Category"]):
            rows.append(row)

df = pd.DataFrame(rows)

df.to_csv(
    OUTPUT_FILE,
    index=False,
    quoting=csv.QUOTE_MINIMAL
)

print(f"Saved {len(df)} rows to {OUTPUT_FILE}")