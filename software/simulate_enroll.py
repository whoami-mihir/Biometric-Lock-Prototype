#!/usr/bin/env python3
"""
simulate_enroll.py

Demo enrollment script that "creates" a hashed template entry for a user.
In production: perform secure enrollment via direct fingerprint sensor API,
store templates encrypted, never export raw fingerprint images.
"""
import hashlib
import json
from pathlib import Path

DB = Path(__file__).resolve().parent / "enrollment_db.json"

def hash_template(template_str):
    # For demo only; in production use HMAC with key in secure storage
    return hashlib.sha256(template_str.encode()).hexdigest()

def enroll(username, template_sample):
    db = {}
    if DB.exists():
        db = json.loads(DB.read_text())
    db[username] = {"template_hash": hash_template(template_sample), "enrolled_on": "2025-08-25T00:00:00Z"}
    DB.write_text(json.dumps(db, indent=2))
    print(f"Enrolled {username}")

if __name__ == "__main__":
    enroll("alex.hayes", "demo-template-alex-001")
    enroll("bianca.ortiz", "demo-template-bianca-001")
