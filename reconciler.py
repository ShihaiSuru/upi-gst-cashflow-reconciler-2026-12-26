"""
UPI-GST Cashflow Reconciler — Starter Script
Matches UPI transactions with GST invoices for Indian MSMEs.
Demonstrates practical cash-flow reconciliation logic.
"""

from datetime import datetime, timedelta

# Sample UPI transactions (amount in INR, date, reference)
upi_transactions = [
    {"id": "UPI001", "amount": 25000.00, "date": "2026-12-20", "ref": "INV-4521 payment"},
    {"id": "UPI002", "amount": 18500.50, "date": "2026-12-21", "ref": "GST invoice 782"},
    {"id": "UPI003", "amount": 42000.00, "date": "2026-12-22", "ref": "Order payment"},
    {"id": "UPI004", "amount": 9999.00, "date": "2026-12-23", "ref": "Partial"},
]

# Sample GST invoices (amount, date, invoice number, vendor)
gst_invoices = [
    {"id": "INV-4521", "amount": 25000.00, "date": "2026-12-18", "vendor": "ABC Traders"},
    {"id": "INV-782", "amount": 18500.00, "date": "2026-12-19", "vendor": "XYZ Supplies"},
    {"id": "INV-901", "amount": 42000.00, "date": "2026-12-21", "vendor": "PQR Services"},
    {"id": "INV-333", "amount": 15000.00, "date": "2026-12-15", "vendor": "LMN Industries"},
]

def parse_date(date_str):
    """Convert date string to datetime object."""
    return datetime.strptime(date_str, "%Y-%m-%d")

def is_amount_match(upi_amt, inv_amt, tolerance=1.0):
    """Check if amounts match within a small tolerance (for rounding)."""
    return abs(upi_amt - inv_amt) <= tolerance

def is_date_close(upi_date, inv_date, max_days=7):
    """Check if payment date is within a reasonable window of invoice date."""
    delta = abs((parse_date(upi_date) - parse_date(inv_date)).days)
    return delta <= max_days

def reconcile(upi_list, invoice_list):
    """
    Simple matching engine.
    Returns matched pairs, unmatched UPI, unmatched invoices.
    """
    matched = []
    unmatched_upi = []
    used_invoices = set()

    for upi in upi_list:
        found = False
        for inv in invoice_list:
            if inv["id"] in used_invoices:
                continue
            if is_amount_match(upi["amount"], inv["amount"]) and is_date_close(upi["date"], inv["date"]):
                matched.append({
                    "upi_id": upi["id"],
                    "invoice_id": inv["id"],
                    "amount": upi["amount"],
                    "vendor": inv["vendor"],
                    "upi_ref": upi["ref"]
                })
                used_invoices.add(inv["id"])
                found = True
                break
        if not found:
            unmatched_upi.append(upi)

    unmatched_invoices = [inv for inv in invoice_list if inv["id"] not in used_invoices]
    return matched, unmatched_upi, unmatched_invoices

def generate_report(matched, unmatched_upi, unmatched_invoices):
    """Print a clear reconciliation summary for cash-flow review."""
    print("=" * 60)
    print("UPI-GST CASHFLOW RECONCILIATION REPORT")
    print("=" * 60)
    
    print(f"\nMatched Transactions ({len(matched)}):")
    total_matched = 0
    for m in matched:
        print(f"  {m['upi_id']} ↔ {m['invoice_id']} | ₹{m['amount']:,.2f} | {m['vendor']}")
        total_matched += m["amount"]
    
    print(f"\nUnmatched UPI Payments ({len(unmatched_upi)}):")
    for u in unmatched_upi:
        print(f"  {u['id']} | ₹{u['amount']:,.2f} | {u['date']} | {u['ref']}")
    
    print(f"\nUnmatched GST Invoices ({len(unmatched_invoices)}):")
    for inv in unmatched_invoices:
        print(f"  {inv['id']} | ₹{inv['amount']:,.2f} | {inv['date']} | {inv['vendor']}")
    
    print("\n" + "-" * 60)
    print(f"Total Matched Cash Inflow: ₹{total_matched:,.2f}")
    print(f"Unmatched UPI (needs review): {len(unmatched_upi)}")
    print(f"Open Invoices (potential receivables): {len(unmatched_invoices)}")
    print("-" * 60)
    print("Tip: Extend this with AI fuzzy matching on references or full CSV import.")

if __name__ == "__main__":
    matched, unmatched_upi, unmatched_invoices = reconcile(upi_transactions, gst_invoices)
    generate_report(matched, unmatched_upi, unmatched_invoices)
