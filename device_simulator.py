import paho.mqtt.client as mqtt
import time
import json
import random
import ssl

BROKER = "064c96de5cd6466bbbc1e7c796747b87.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "clabra1" 
PASSWORD = "Pw0294474$"  
TOPIC = "cst481/sensor/data"

client = mqtt.Client()

client.username_pw_set(USERNAME, PASSWORD)

client.tls_set(cert_reqs=ssl.CERT_NONE)
client.tls_insecure_set(True)

print(f"Connecting to YOUR HiveMQ cluster...")
client.connect(BROKER, PORT, 60)

print("✅ Connected! Sending simulated sensor data...")

door_states = ["DOOR_CLOSED", "DOOR_OPENED", "MOTION_DETECTED"]
event_counter = 0

for i in range(25):
    event_counter += 1
    state = random.choice(door_states)

    data = {
        "device_id": "security_sensor_001",
        "event_id": event_counter,
        "status": state,
        "location": "Main Entrance",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "battery": random.randint(80, 100)  
    }
    
    message = json.dumps(data)
    
    client.publish(TOPIC, message, qos=1)
    print(f"📤 sent #{event_counter}: {state}")
    
    time.sleep(2)

client.disconnect()
print("🎯 Done! Data sent to YOUR HiveMQ cluster.")
