# Test Plan — Functional & Security Tests

## Functional Tests
1. Enrollment flow: enroll two demo users, verify fingerprint matches.
2. PIN validation: test correct and incorrect PINs; verify lockout behavior.
3. Proximity detection: place ESP32 beacon in/out of range and test behavior.
4. Unlock path: confirm unlock occurs only when all factors present.
5. Emergency override: test one-time code generation and expiry.

## Security Tests
1. Attempt PIN brute force: confirm rate-limiting and alerting.
2. Tamper test: open enclosure while locked; verify tamper log event.
3. Rogue beacon: present unauthenticated BLE adverts; ensure rejection.
4. Firmware tamper: flash modified ESP32 firmware and verify signature rejection (if implemented).

