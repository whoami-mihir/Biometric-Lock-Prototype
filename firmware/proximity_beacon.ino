/*
  proximity_beacon.ino
  Simple BLE advertiser that broadcasts a signed token for proximity detection.
  For demo only: token is illustrative and NOT cryptographically secure.
  In production: implement rotating tokens, signature verification, and secure provisioning.
*/

#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEAdvertising.h>

const char* beaconName = "LSI-BEACON-01";
const char* beaconToken = "LSI-DEMO-TOKEN-202508"; // demo token

void setup() {
  Serial.begin(115200);
  BLEDevice::init(beaconName);
  BLEAdvertising *pAdvertising = BLEDevice::getAdvertising();
  std::string advPayload = std::string(beaconToken);
  pAdvertising->addServiceUUID(BLEUUID((uint16_t)0xFEAA));
  pAdvertising->setManufacturerData(advPayload);
  pAdvertising->setScanResponse(false);
  pAdvertising->start();
  Serial.println("BLE Beacon started (demo token)");
}

void loop() {
  delay(1000);
}
