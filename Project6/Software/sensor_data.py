import serial
import time

# Set up serial connection with Arduino
ser = serial.Serial('COM6', 9600) # Bot port COM6

while True:
    # Send signal to trigger ultrasonic sensor
    ser.write(b'1')
    
    # Wait for the ultrasonic sensor to send back data
    time.sleep(0.1) # Adjust this delay as needed
    
    # Read the data sent back by the ultrasonic sensor
    ultrasonic_data = ser.readline().decode().strip()
    
    # Print the ultrasonic data
    print(ultrasonic_data)
    
    # Wait for a moment before sending the next trigger signal
    time.sleep(0.5) # Adjust this delay as needed
    
# Close the serial connection
ser.close()
