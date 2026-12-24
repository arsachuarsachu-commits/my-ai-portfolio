void setup() { Serial.begin(9600); }
void loop() {
  float volts = analogRead(A0) * (5 / 1023);
  Serial.println(volts);
  delay(500);
}
