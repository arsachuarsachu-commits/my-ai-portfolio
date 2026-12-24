int last = 0;
void setup() { pinMode(13, OUTPUT); }
void loop() {
  if (millis() - last >= 1000) {
    last = millis();
    digitalWrite(13, !digitalRead(13));
  }
}
