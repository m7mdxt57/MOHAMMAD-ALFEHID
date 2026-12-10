// Smart Mosque Lighting System
// PIR motion sensor -> Arduino Uno -> relay module -> light
// Light turns ON on motion and OFF after IDLE_TIMEOUT_MS with no motion.

const uint8_t PIR_PIN   = 2;   // PIR sensor output
const uint8_t RELAY_PIN = 7;   // Relay IN1
const bool RELAY_ACTIVE_LOW = true;          // most relay boards are active-LOW
const unsigned long IDLE_TIMEOUT_MS = 5000;  // 5 s in the demo

unsigned long lastMotionMs = 0;
bool lightOn = false;

void setLight(bool on) {
  digitalWrite(RELAY_PIN, (on ^ RELAY_ACTIVE_LOW) ? HIGH : LOW);
  lightOn = on;
}

void setup() {
  pinMode(PIR_PIN, INPUT);
  pinMode(RELAY_PIN, OUTPUT);
  setLight(false);
  Serial.begin(9600);
}

void loop() {
  if (digitalRead(PIR_PIN) == HIGH) {
    lastMotionMs = millis();
    if (!lightOn) {
      setLight(true);
      Serial.println("Motion detected: light ON");
    }
  }

  if (lightOn && millis() - lastMotionMs >= IDLE_TIMEOUT_MS) {
    setLight(false);
    Serial.println("No motion: light OFF");
  }
}
