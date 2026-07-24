const int ledPins[5] = {7, 8, 9, 10, 11}; 

void setup() {
  Serial.begin(9600);
  for (int i = 0; i < 5; i++) {
    pinMode(ledPins[i], OUTPUT);
    digitalWrite(ledPins[i], LOW);
  }
}

void loop() {
  if (Serial.available() > 0) {
    String fingerData = Serial.readStringUntil('\n');
    fingerData.trim(); 

    if (fingerData.length() == 5) {
      for (int i = 0; i < 5; i++) {
        if (fingerData.charAt(i) == '1') {
          digitalWrite(ledPins[i], HIGH);
        } else {
          digitalWrite(ledPins[i], LOW);
        }
      }
    }
  }
}