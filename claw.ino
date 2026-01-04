#include <ESP32Servo.h>

Servo myServo;
int servoPin = 5;   // GPIO0 (P0 on your board)

void setup() {
  Serial.begin(115200);

  // Attach servo
  myServo.attach(servoPin);
  myServo.write(0);  // start at 0 degrees

  Serial.println("Type '1' to swing the servo.");
}

void loop() {
  if (Serial.available()) {
    char incoming = Serial.read();

    if (incoming == '1') {
      closeServo();
    }
    if (incoming == '0') {
      openServo();
    }
  }
}

void openServo() {
  Serial.println("Swinging servo...");

  for (int pos = 90; pos >= 0; pos--) {
    myServo.write(pos);
    delay(10);
  }

  Serial.println("Done.");
}

void closeServo() {
  Serial.println("Swinging servo...");

  for (int pos = 0; pos <= 90; pos++) {
    myServo.write(pos);
    delay(10);
  }

  Serial.println("Done.");
}