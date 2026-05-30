const int IR_PIN = 2; // IR sensor input pin
volatile int rpm;
unsigned long lastTime;
volatile bool rpmReady = false;

void setup() {
  Serial.begin(9600);
  attachInterrupt(digitalPinToInterrupt(IR_PIN), calcRPM, RISING);
  lastTime = millis();
}

void loop() {
  if (rpmReady) {
    Serial.println(rpm);
    rpmReady = false;
  }
}

void calcRPM() {
  unsigned long now = millis();
  unsigned long timeDiff = now - lastTime;
  lastTime = now;

  if (timeDiff > 100) { // Ignore false triggers
    float rpmCalc = 60000.0 / (float)timeDiff;
    rpm = (int)rpmCalc;
    rpmReady = true;
  }
}
