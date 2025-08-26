# Threat Model & Mitigations

## Assets
- Device access (physical)
- Biometric templates
- PIN secrets
- Proximity tokens
- Logs and audit trail

## Threat Actors
- Opportunistic intruder with physical access
- Insider with limited privileges
- Attacker with network access close to the device
- Supply-chain attacker replacing ESP32 or Pi

## Threat Scenarios & Controls
1. **Stolen proximity token**: Token alone isn't sufficient; requires fingerprint + PIN.
   - Mitigation: Token bound to user ID; token replay resistance via rolling nonce and signature.
2. **Skimming fingerprint data**: Attacker extracts raw images from sensor.
   - Mitigation: Store only hashed / template data; if sensor supports, enable secure enrollment and encrypted template storage.
3. **Brute-forcing PIN**: Attempt many PIN tries.
   - Mitigation: Lockout policy after N failed PINs, increased authentication friction, and alerting.
4. **Tamper / physical bypass**: Remove lock or open enclosure.
   - Mitigation: Tamper switch, detection alarms, and forensic logging of last events.
5. **Firmware compromise (ESP32)**: Malicious advert to gain proximity recognition.
   - Mitigation: Sign firmware and verify signature on Pi before trusting beacon IDs.

