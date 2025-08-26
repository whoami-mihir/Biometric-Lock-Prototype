# Biometric-Lock-Prototype

**Repository:** github.com/whoami-mihir/Biometric-Lock-Prototype (local scaffold)

**Version:** 1.0.0 — 2025-08-26

## Portfolio Hook (lead)
> Multi-factor Biometric Lock — proof-of-concept that protects critical enterprise devices and C-level hardware using resilient, layered authentication: **fingerprint + PIN + Wi-Fi/BLE proximity**. This prototype demonstrates how organizations can reduce the risk of physical compromise of high-value devices (laboratory equipment, proprietary servers, executive laptops) with minimum operational friction.

## Problem
Traditional enterprise security focuses on network and host controls; physical access to critical devices (DNA sequencers, industrial controllers, executive laptops, cabinets holding encryption keys) is often underprotected. Attackers or insider threats with physical proximity can bypass digital controls, extract data, or compromise experiments.

## Solution
A multi-factor lock prototype that requires:
1. **Biometric (fingerprint)** — local verification (something you are)
2. **PIN** — local knowledge factor (something you know)
3. **Wi-Fi/BLE proximity token (ESP32 beacon or smartphone)** — possession factor (something you have)

Unlock only occurs when all three factors are validated within a policy window. The prototype supports audit logging, tamper detection, and configurable fallback/exception handling for emergency access.

## What’s in this repo
-  — proposal, architecture, threat model, compliance & privacy guidance.
-  — BOM, wiring diagrams (SVG), enclosure notes, PCB suggestions.
-  — ESP32 proximity beacon sketch.
-  — Raspberry Pi lock controller (Python), enrollment & demo scripts.
-  — diagrams and photos (conceptual SVG).
-  — helper scripts: flash, run demo, generate reports.
-  — version, changelog
-  — MIT (example)

**Important:** This is a demonstration prototype. Do not deploy without security hardening, physical tamper protections, and adherence to local biometric privacy laws.

