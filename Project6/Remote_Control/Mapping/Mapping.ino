const int triggerPin = 2; // Ultrasonic trigger pin
const int echoPin = 3; // Ultrasonic echo pin

void setup() {
  Serial.begin(9600); // Initialize serial communication
  pinMode(triggerPin, OUTPUT); // Set trigger pin as output
  pinMode(echoPin, INPUT); // Set echo pin as input
}

void loop() {
  // Send ultrasonic pulse
  digitalWrite(triggerPin, LOW);
  delayMicroseconds(2);
  digitalWrite(triggerPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(triggerPin, LOW);

  // Read echo duration
  long duration = pulseIn(echoPin, HIGH);

  // Calculate distance in cm
  int distance = duration / 58;

  // Print distance to serial monitor
  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  // Wait before taking next measurement
  delay(500);
}
