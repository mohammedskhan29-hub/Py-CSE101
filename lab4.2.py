import pandas as pd

n = int(input("Enter n: "))

records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append((name, float(marks), float(attendance)))

df = pd.DataFrame(records, columns=["name", "marks", "attendance"])

# Eligible: marks >= 60 and attendance >= 75
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]

# Marks descending; ties broken by name alphabetically
eligible = eligible.sort_values(by=["marks", "name"], ascending=[False, True])

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False, formatters={
        "marks": "{:g}".format,
        "attendance": "{:g}".format,
    }))
    print("Total eligible students:", len(eligible))