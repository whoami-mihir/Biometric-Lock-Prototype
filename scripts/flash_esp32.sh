#!/usr/bin/env bash
# flash_esp32.sh <serial-port> <firmware.bin>
# Example: ./flash_esp32.sh /dev/ttyUSB0 firmware.bin
set -euo pipefail
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <serial-port> <firmware.bin>"
  exit 2
fi
PORT="$1"
BIN="$2"
echo "Flashing $BIN to $PORT (ensure esptool is installed)"
esptool.py --chip esp32 --port "$PORT" --baud 460800 write_flash -z 0x1000 "$BIN"
echo "Flash complete."
