// include the required libraries
#include <AFMotor.h>

// create motor objects for each of the four motors
AF_DCMotor motor1(1, MOTOR12_1KHZ);
AF_DCMotor motor2(2, MOTOR12_1KHZ);
AF_DCMotor motor3(3, MOTOR34_1KHZ);
AF_DCMotor motor4(4, MOTOR34_1KHZ);

void setup() {
  // set the maximum speed of each motor
  motor1.setSpeed(200);
  motor2.setSpeed(200);
  motor3.setSpeed(200);
  motor4.setSpeed(200);
}

void loop() {
  // run each motor in a loop to test if they are working
  motor1.run(FORWARD);
  delay(1000);
  motor1.run(BACKWARD);
  delay(1000);
  motor2.run(FORWARD);
  delay(1000);
  motor2.run(BACKWARD);
  delay(1000);
  motor3.run(FORWARD);
  delay(1000);
  motor3.run(BACKWARD);
  delay(1000);
  motor4.run(FORWARD);
  delay(1000);
  motor4.run(BACKWARD);
  delay(1000);
}
