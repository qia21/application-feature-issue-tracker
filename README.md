# Application Feature Issue Tracker

A terminal-based Python CRUD program that demonstrates feature-level issue recording and tracking for digital products, built using standard Python (no external libraries).

## Business Context & Problem Solved

In digital product operations, bug reports and feature feedback often arrive from fragmented channels such as QA testing, Customer Support tickets, Product Team reviews, and end-user feedback. Without a consistent tracking structure, teams risk losing context on severity, progress, and investigation notes.

This tool provides an operational log that standardizes:
- **Prioritization:** Categorizing issues by severity (`Low`, `Medium`, `High`, `Critical`) and lifecycle stage (`Open`, `In Progress`, `Resolved`, `Closed`).
- **Cross-Functional Traceability:** Recording the reporting `source` and maintaining chronological `note` entries per issue.
- **Controlled Data Quality:** Enforcing input validation, preview checks, and explicit confirmation prompts before saving or permanently removing records.

## Core Capabilities

- **Read & Monitoring:** Review all logged issues in a compact table, inspect full details with notes, and filter records by ID, severity, or status to support daily status checks and issue prioritization.
- **Create New Issue:** Log new issues with automated sequential IDs, guided input with validation, optional initial notes, and a pre-save preview.
- **Update & Lifecycle Tracking:** Adjust severity or progress status and add follow-up investigation notes without recreating records.
- **Controlled Deletion:** Inspect full issue context, confirm permanent deletion, and review the updated list (or confirm the database is now empty).

## Data Schema

Records are stored in memory as a list of dictionaries (`main_data`), structured as follows:
```python
{
    "id": 1001, 1002, ...,      # int (unique identifier)
    "feature_name": "string",   # str (impacted product feature)
    "source": "string",         # str (origin of report)
    "severity": "High",         # Low | Medium | High | Critical
    "status": "Open",           # Open | In Progress | Resolved | Closed
    "note": ["string", ...]     # list of str (chronological context)
}
```

## Menu Overview

- `1` — Read Issue
- `2` — Create New Issue
- `3` — Update Existing Issue
- `4` — Delete Issue
- `5` — Exit

## Limitations 
Changes exist only in memory during the session and reset on exit.
