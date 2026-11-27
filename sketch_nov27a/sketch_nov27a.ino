#include <Servo.h>

const int trigPin = 10;
const int echoPin = 11;
const int servoPin = 9;

const int minAngle = 15;
const int maxAngle = 165;
const int maxDistanceCm = 200;

Servo radarServo;

int measureDistanceCm() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);

  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // Timeout after ~12ms (~200 cm max range) so loop stays responsive
  long duration = pulseIn(echoPin, HIGH, 12000);
  if (duration == 0) {
    return maxDistanceCm;
  }

  int distance = duration * 0.0343 / 2;
  if (distance <= 0 || distance > maxDistanceCm) {
    return maxDistanceCm;
  }
  return distance;
}

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);

  radarServo.attach(servoPin);
  radarServo.write(minAngle);
  delay(500);
}

void loop() {
  // Sweep forward
  for (int angle = minAngle; angle <= maxAngle; angle++) {
    radarServo.write(angle);
    delay(25);
    int dist = measureDistanceCm();
    Serial.print(angle);
    Serial.print(",");
    Serial.println(dist);
  }

  // Sweep backward
  for (int angle = maxAngle; angle >= minAngle; angle--) {
    radarServo.write(angle);
    delay(25);
    int dist = measureDistanceCm();
    Serial.print(angle);
    Serial.print(",");
    Serial.println(dist);
  }
}