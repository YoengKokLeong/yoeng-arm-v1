int pinX = 34;   // ADC input
int pinY = 35;   // ADC input
int pinSW = 27;  // digital input

void setup() {
  Serial.begin(115200);

  pinMode(pinSW, INPUT_PULLUP);  // joystick button: LOW when pressed
}

void loop() {
  int xVal = analogRead(pinX);     // 0–4095
  int yVal = analogRead(pinY);     // 0–4095
  int swVal = digitalRead(pinSW);  // LOW = pressed

  Serial.print("X: ");
  Serial.print(xVal);
  Serial.print(" | Y: ");
  Serial.print(yVal);
  Serial.print(" | SW: ");
  Serial.println(swVal == LOW ? "PRESSED" : "RELEASED");

  delay(100);
}