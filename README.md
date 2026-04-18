# CRM Data Cleaning Automation

A lightweight Python automation tool that takes messy, inconsistent lead data exported from any source and transforms it into a clean, CRM-ready CSV — with zero third-party dependencies.

---

## The Problem It Solves

Raw lead data collected from forms, spreadsheets, or scraped sources is rarely consistent. Names come in all caps or all lowercase, phone numbers appear in five different formats, emails have accidental spaces, and duplicate contacts slip through. Uploading this directly into a CRM creates dirty records that are hard to search, segment, or act on.

This tool fixes all of that automatically in one run.

---

## What It Cleans

| Issue | Example Input | Cleaned Output |
|---|---|---|
| Inconsistent name casing | `JOHN doe` / `alice JOHNSON` | `John Doe` / `Alice Johnson` |
| Leading/trailing spaces in names | `  ANNA  anderson  ` | `Anna Anderson` |
| Mixed phone formats | `5551234567` / `555-123-4567` / `555.123.4567` / `(555) 123-4567` | `(555) 123-4567` |
| 11-digit US numbers with country code | `+15558901234` / `1-555-901-2345` | `(555) 890-1234` |
| Invalid/malformed phone numbers | `555-234-87650000` / `,` | *(blank — flagged for review)* |
| Email spaces & wrong casing | ` Sarah.Miller @YAHOO.COM ` | `sarah.miller@yahoo.com` |
| Duplicate contacts | Same email appearing twice | Second occurrence removed |

---

## How It Works

```
messy_leads.csv  ──►  cleaner.py  ──►  crm_ready_leads.csv
  (raw input)          (processes)        (clean output)
```

1. **`cleaner.py`** reads `messy_leads.csv` row by row.
2. Each field is passed through a dedicated cleaning function:
   - `clean_name()` — strips whitespace, applies Title Case.
   - `clean_email()` — removes all spaces, converts to lowercase.
   - `clean_phone()` — extracts digits via Regex, strips leading country code if present, reformats valid 10-digit numbers to `(XXX) XXX-XXXX`, and blanks out anything unrecoverable.
3. Duplicate rows are detected by email address — the first occurrence is kept, the rest are dropped and logged to the terminal.
4. The cleaned data is written to **`crm_ready_leads.csv`**.

---

## Project Structure

```
Project2/
├── cleaner.py           # Main cleaning script
├── messy_leads.csv      # Raw input data
└── crm_ready_leads.csv  # Clean output (auto-generated)
```

---

## Example

**Input — `messy_leads.csv`**
```
first_name,last_name,phone,email
SARAH,miller,1-555-901-2345, sarah.miller @yahoo.com
michael,BROWN,+15558901234,michael.brown@gmail.com
john,doe,5551234567,john.doe@gmail.com
john,doe,5551234567,john.doe@gmail.com
```

**Output — `crm_ready_leads.csv`**
```
first_name,last_name,phone,email
Sarah,Miller,(555) 901-2345,sarah.miller@yahoo.com
Michael,Brown,(555) 890-1234,michael.brown@gmail.com
John,Doe,(555) 123-4567,john.doe@gmail.com
```
*(duplicate john.doe row removed and logged to terminal)*

---

## How to Use

**1. Drop your raw data into `messy_leads.csv`** (keeping the same headers):
```
first_name, last_name, phone, email
```

**2. Run the script:**
```bash
python3 cleaner.py
```

**3. Pick up the clean file at `crm_ready_leads.csv`.**

The terminal will log any duplicates removed so you have a clear audit trail.

---

## Requirements

- Python 3.x
- No third-party libraries — uses `csv` and `re` from the standard library only.

---

## Customization

| What you want to change | Where to change it |
|---|---|
| Input/output file names | `clean()` call at the bottom of `cleaner.py` |
| Duplicate detection field | `seen_emails` logic in `clean()` |
| Phone format | `clean_phone()` in `cleaner.py` |
| Add more columns to clean | Add a new `clean_x()` function and call it inside `clean()` |

---

## Use Case

Built for freelancers and businesses that need to:
- Sanitize lead exports before importing into HubSpot, Salesforce, or any CRM
- Automate a recurring data cleaning step in a sales or marketing workflow
- Deliver clean, deduplicated contact lists as a service to clients
