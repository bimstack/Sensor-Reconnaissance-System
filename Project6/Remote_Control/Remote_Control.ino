#include <SoftwareSerial.h>

SoftwareSerial BTSerial(10, 11); // RX, TX pins of Bluetooth module
int leftMotorPin1 = 2; // Arduino digital pin connected to left motor pin 1
int leftMotorPin2 = 3; // Arduino digital pin connected to left motor pin 2
int rightMotorPin1 = 4; // Arduino digital pin connected to right motor pin 1
int rightMotorPin2 = 5; // Arduino digital pin connected to right motor pin 2

void setup() {
  // Initialize serial communication with Bluetooth module
  BTSerial.begin(9600);
  // Set motor pins as output
  pinMode(leftMotorPin1, OUTPUT);
  pinMode(leftMotorPin2, OUTPUT);
  pinMode(rightMotorPin1, OUTPUT);
  pinMode(rightMotorPin2, OUTPUT);
}

void loop() {
  // Wait for a command from the Bluetooth module
  while (BTSerial.available() == 0) {}
  
  // Read the command and act on it
  char command = BTSerial.read();
  if (command == 'F') { // Forward
    digitalWrite(leftMotorPin1, HIGH);
    digitalWrite(leftMotorPin2, LOW);
    digitalWrite(rightMotorPin1, HIGH);
    digitalWrite(rightMotorPin2, LOW);
  } else if (command == 'B') { // Backward
    digitalWrite(leftMotorPin1, LOW);
    digitalWrite(leftMotorPin2, HIGH);
    digitalWrite(rightMotorPin1, LOW);
    digitalWrite(rightMotorPin2, HIGH);
  } else if (command == 'L') { // Left
    digitalWrite(leftMotorPin1, LOW);
    digitalWrite(leftMotorPin2, HIGH);
    digitalWrite(rightMotorPin1, HIGH);
    digitalWrite(rightMotorPin2, LOW);
  } else if (command == 'R') { // Right
    digitalWrite(leftMotorPin1, HIGH);
    digitalWrite(leftMotorPin2, LOW);
    digitalWrite(rightMotorPin1, LOW);
    digitalWrite(rightMotorPin2, HIGH);
  } else if (command == 'S') { // Stop
    digitalWrite(leftMotorPin1, LOW);
    digitalWrite(leftMotorPin2, LOW);
    digitalWrite(rightMotorPin1, LOW);
    digitalWrite(rightMotorPin2, LOW);
  }
}
