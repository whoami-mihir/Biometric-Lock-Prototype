# Architecture — Biometric Lock Prototype

## Components
- Raspberry Pi 4 Model B (4GB recommended)
- Optical fingerprint sensor (TTL serial) — e.g., R307 or GT-521F32
- 4x4 matrix keypad (KY-040 style)
- ESP32 dev board (e.g., ESP32-WROOM-32)
- 5V solenoid lock or electric strike (appropriate to cabinet/door)
- N-channel MOSFET / relay module (to drive lock)
- 5V DC power supply (regulated) + backup battery option
- Tamper microswitch
- Level shifting for 3.3V UART lines where required

## Logical Layers
1. **Hardware/Peripherals**
   - Fingerprint sensor (UART)
   - Keypad (GPIO matrix)
   - Lock actuator (relay/MOSFET)
   - Tamper sensor (GPIO)
   - ESP32 (BLE/WiFi)
2. **Lock Controller (Pi)**
   - Fingerprint driver (serial)
   - PIN validation
   - Proximity verifier (BLE scanner)
   - Policy engine (configurable)
   - Logger + web status API (HTTP on localhost, auth-protected)
3. **Admin tools**
   - Enrollment scripts (secure mode)
   - Remote logs exporter (syslog/TLS)
   - Firmware updater for ESP32

