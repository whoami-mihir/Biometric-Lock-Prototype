# Proposal: Multi-Factor Biometric Lock Prototype for Enterprise Devices

**Prepared by:** Lancer Security Inc. — security-lab@lancersec.example  
**Project:** Biometric-Lock-Prototype  
**Version:** 1.0.0 — 2025-08-26

## Executive Summary
We propose a proof-of-concept Multi-Factor Biometric Lock that provides strong physical access controls to high-value enterprise devices. The prototype enforces three factors: fingerprint biometric, PIN, and Wi-Fi/BLE proximity. The key objective is to demonstrate an integrated control that is resilient against credential theft, remote bypass, and common physical tampering techniques.

## Goals & Success Criteria
- Implement a working prototype with Raspberry Pi 4 (controller), optical fingerprint sensor (TTL), 4x4 keypad, ESP32 proximity beacon (BLE), and an electric strike / solenoid lock.
- Unlock occurs only when (1) authorized fingerprint, (2) valid PIN, and (3) proximity token present within X meters of the device.
- Logs every unlock attempt, includes device timestamp, method, and authorization result.
- Demonstrate emergency override (one-time code) with strict audit trail.
- Provide documentation: BOM, wiring diagrams, assembly guide, enrollment & test plan, threat model.

## Use Cases
- Protect laboratory instruments (DNA sequencers, mass spectrometers).
- Secure executive laptop docking stations or portable hardware.
- Restrict physical access to server appliance racks or HSM cabinets.

## Architecture Overview
- **Raspberry Pi 4** — primary lock controller, runs Python service (lock_controller.py). Handles fingerprint sensor (serial/TX-RX TTL), keypad (GPIO), relay (GPIO), local logs, basic web status UI.
- **Fingerprint Sensor** — e.g., R307 or GT-521F32 (TTL). Stores templates locally (encrypted) or uses secure enclave; for demo, templates are hashed and simulated.
- **Keypad** — 4x4 matrix keypad for PIN input.
- **ESP32 Beacon** — low-cost device that advertises a secure token via BLE or replies to WiFi probe; Raspberry Pi verifies presence with RSSI threshold.
- **Solenoid Lock / Electric Strike** — actuated via relay controlled by Raspberry Pi with driver/transistor and flyback diode.
- **Tamper Switch** — reed or microswitch to detect enclosure opening; triggers alarm and locks.

## Data Flow
1. User approaches device; ESP32 beacon presence is detected (RSSI check).
2. User scans fingerprint; fingerprint module returns match (template id) to Pi.
3. User enters PIN on keypad; Pi validates PIN against template policy (per-user PIN or shared emergency).
4. If all three pass within 30s, Pi activates bridge relay to unlock for configurable time (e.g., 8 seconds) and logs event to local file and optional remote syslog over TLS.

## Security Controls & Hardening (prototype guidance)
- Use hashed templates (e.g., HMAC-SHA256) when storing fingerprints. In production, use secure elements.
- Disable network access for enrollment endpoints; perform enrollment in secure mode.
- Sign firmware for ESP32 and validate on Pi (firmware integrity).
- Tamper detection: if enclosure opened while locked, record event and raise alarm.
- Audit trail: append tamper-protected append-only logs; exportable as signed records.
- Emergency override: one-time codes, OTP issued from admin console with short TTL.

## Timeline & Deliverables
- Week 1: Hardware procurement, BOM, initial wiring diagrams.
- Week 2: Raspberry Pi firmware and fingerprint integration.
- Week 3: ESP32 beacon integration and proximity logic.
- Week 4: Test plan execution, collect results, finalize documentation.

