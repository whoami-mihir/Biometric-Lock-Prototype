#!/usr/bin/env python3
"""
lock_controller.py

Prototype lock controller for Raspberry Pi.
- Listens to fingerprint module over serial (TTL)
- Scans BLE for proximity token (ESP32)
- Reads PIN via 4x4 keypad (GPIO)
- If all checks pass, triggers relay to unlock
- Logs events to /var/log/biolock.log (or local file for demo)

Note: This is a demo prototype. For production, implement secure storage,
HSM-backed template management, signed firmware verification, and hardened OS.
"""
import time
import json
import logging
import argparse
from pathlib import Path

# For demo, we simulate hardware interactions.
LOGFILE = Path(__file__).resolve().parent.parent / "logs" / "biolock.log"
LOGFILE.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(filename=str(LOGFILE), level=logging.INFO, format='%(asctime)s %(message)s')

# Demo config (real system should be in protected config + secrets store)
CONFIG = {
    "proximity_token": "LSI-DEMO-TOKEN-202508",
    "pin_db": {
        # store hashed PINs in production
        "alex.hayes": "1234",
        "bianca.ortiz": "5678"
    },
    "unlock_duration_s": 8,
    "proximity_rssi_threshold": -70  # dBm (demo)
}

def simulate_fingerprint_scan(user_hint=None):
    """
    Simulate fingerprint sensor. In real life: read serial, parse module response.
    Return a user_id if matched, else None.
    """
    # For demo, accept 'alex' or 'bianca' via user_hint
    if user_hint == "alex":
        return "alex.hayes"
    if user_hint == "bianca":
        return "bianca.ortiz"
    # else no match
    return None

def check_pin(user_id, pin):
    stored = CONFIG["pin_db"].get(user_id)
    return stored == pin

def check_proximity_scan():
    """
    Simulated BLE scan for the beacon token. Real code uses bluepy/bleak to scan and check manufacturer data and RSSI.
    """
    # Demo simply returns True (found) and an example rssi
    return True, -60

def unlock_sequence(duration_s):
    logging.info("UNLOCK: relay_on")
    print("[HARDWARE] relay on (simulated)")
    time.sleep(duration_s)
    logging.info("UNLOCK: relay_off")
    print("[HARDWARE] relay off (simulated)")

def log_event(event_type, detail):
    logging.info(json.dumps({"event": event_type, "detail": detail}))
    print(event_type, detail)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo-user", help="Simulate fingerprint for demo user (alex|bianca)")
    parser.add_argument("--pin", help="PIN entry for demo")
    args = parser.parse_args()

    user = simulate_fingerprint_scan(args.demo_user)
    if not user:
        log_event("auth_failure", {"stage": "fingerprint", "user_hint": args.demo_user})
        print("Fingerprint not recognized.")
        return

    log_event("fingerprint_match", {"user": user})
    if not args.pin:
        log_event("auth_failure", {"stage": "pin_missing"})
        print("No PIN provided.")
        return

    if not check_pin(user, args.pin):
        log_event("auth_failure", {"stage": "pin_mismatch", "user": user})
        print("PIN mismatch.")
        return

    log_event("pin_verified", {"user": user})

    prox_ok, rssi = check_proximity_scan()
    if not prox_ok or rssi < CONFIG["proximity_rssi_threshold"]:
        log_event("auth_failure", {"stage": "proximity", "user": user, "rssi": rssi})
        print("Proximity token not found or out of range.")
        return

    log_event("proximity_verified", {"user": user, "rssi": rssi})

    # All checks passed
    unlock_sequence(CONFIG["unlock_duration_s"])
    log_event("access_granted", {"user": user})

if __name__ == "__main__":
    main()
