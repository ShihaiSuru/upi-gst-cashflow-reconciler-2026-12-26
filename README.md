# UPI-GST Cashflow Reconciler for Indian MSMEs

**Practical AI-assisted tool to match UPI payments with GST invoices and improve cash-flow visibility.**

Indian MSMEs face constant friction reconciling digital payments (UPI) against GST invoices. Manual matching wastes time, causes receivable delays, and creates compliance risk. This starter project demonstrates a simple, extendable reconciliation engine focused on real MSME cash-flow needs.

## The Problem
- High volume of UPI transactions with incomplete references
- GST invoices that don’t always match payment amounts or dates exactly
- Limited visibility into matched vs unmatched cash inflows
- Difficulty forecasting working capital when receivables are unclear

## The Solution
This tool:
1. Loads sample or real UPI transaction and GST invoice data
2. Matches records by amount (with small tolerance) and date proximity
3. Flags unmatched items and potential discrepancies
4. Produces a simple cash-flow impact summary

It is designed as a practical starting point that can later integrate AI for fuzzy matching, OCR invoice parsing, or predictive cash-flow models.

## Features
- Pure Python (no external dependencies for the starter)
- Clear comments explaining each step
- Sample Indian MSME-style data included
- Easy to extend with pandas, fuzzy matching, or LLM-based classification

## Usage
```bash
python reconciler.py
```

The script will print a reconciliation report showing matched pairs, unmatched UPI payments, unmatched invoices, and a basic cash-flow summary.

## Next Steps for Production
- Add CSV/Excel upload support
- Integrate UPI statement parsers
- Add GST portal export handling
- Layer on AI for reference text matching
- Build a simple dashboard for cash-flow forecasts

Built as a profile project for founders creating practical fintech tools for Indian MSMEs.
