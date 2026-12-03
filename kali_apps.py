import subprocess
import csv

# Get all installed packages
result = subprocess.run(
    ["dpkg-query", "-W", "-f=${binary:Package}\t${binary:Summary}\n"],
    capture_output=True,
    text=True
)

with open("kali_applications.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Application", "Comment / Description"])

    for line in result.stdout.splitlines():
        parts = line.split("\t", 1)

        if len(parts) == 2:
            writer.writerow(parts)

print("Application list saved to kali_applications.csv")
