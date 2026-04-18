import csv
import re


def clean_name(value: str) -> str:
    return value.strip().title()


def clean_email(value: str) -> str:
    return value.replace(" ", "").lower()


def clean_phone(value: str) -> str:
    digits = re.sub(r"\D", "", value)
    # Strip leading country code '1' from 11-digit US numbers
    if len(digits) == 11 and digits[0] == "1":
        digits = digits[1:]
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    # Empty or malformed — return blank so the field is clearly invalid
    return ""


def load_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_csv(path: str, rows: list[dict], fieldnames: list[str]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def clean(input_path: str, output_path: str) -> None:
    rows = load_csv(input_path)
    cleaned = []
    seen_emails = set()

    for row in rows:
        row["first_name"] = clean_name(row["first_name"])
        row["last_name"] = clean_name(row["last_name"])
        row["email"] = clean_email(row["email"])
        row["phone"] = clean_phone(row["phone"])

        if row["email"] in seen_emails:
            print(f"  Duplicate removed: {row['email']}")
            continue

        seen_emails.add(row["email"])
        cleaned.append(row)

    save_csv(output_path, cleaned, fieldnames=["first_name", "last_name", "phone", "email"])
    print(f"\nDone. {len(rows)} rows read → {len(cleaned)} clean rows written to '{output_path}'.")


if __name__ == "__main__":
    print("Cleaning messy_leads.csv...\n")
    clean("messy_leads.csv", "crm_ready_leads.csv")
