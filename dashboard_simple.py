from flask import Flask, render_template_string
import paho.mqtt.client as mqtt
import json
import threading
import ssl

app = Flask(__name__)
messages = []

BROKER = "064c96de5cd6466bbbc1e7c796747b87.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "clabra1"
PASSWORD = "Pw0294474$"
TOPIC = "cst481/sensor/data"

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>IoT Dashboard</title>
    <style>
        body {font-family: Arial; padding: 20px;}
        .message {
            background: #f0f0f0; 
            padding: 15px; 
            margin: 10px; 
            border-radius: 8px;
            border-left: 5px solid #4CAF50;
        }
        .header {
            background: #2196F3;
            color: white;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🔐 IoT Security Dashboard</h1>
        <p>Connected to HiveMQ Cloud | TLS Encrypted</p>
    </div>
    
    <h3>📨 Live Messages Received:</h3>
    {% if messages %}
        {% for msg in messages|reverse %}
        <div class="message">{{ msg }}</div>
        {% endfor %}
    {% else %}
        <p>Waiting for messages... Run the device simulator!</p>
    {% endif %}
    
    <p><strong>Total Messages:</strong> {{ messages|length }}</p>
</body>
</html>
'''

def on_connect(client, userdata, flags, rc):
    """Called when connected to MQTT broker"""
    if rc == 0:
        print("✅ Connected to HiveMQ Cloud!")
        client.subscribe(TOPIC)
        print(f"✅ Subscribed to topic: {TOPIC}")
    else:
        print(f"❌ Connection failed with code: {rc}")

def on_message(client, userdata, msg):
    """Called when a message is received"""
    try:
        data = msg.payload.decode()
        messages.append(data)
        print(f"📥 Received message #{len(messages)}: {data[:50]}...")
        
        if len(messages) > 10:
            messages.pop(0)
            
    except Exception as e:
        print(f"❌ Error processing message: {e}")

def mqtt_thread():
    """Run MQTT client in background thread"""
    client = mqtt.Client()
    client.username_pw_set(USERNAME, PASSWORD)
    
    client.tls_set(cert_reqs=ssl.CERT_NONE)
    client.tls_insecure_set(True)
    
    client.on_connect = on_connect
    client.on_message = on_message
    
    print("🔄 Connecting to HiveMQ Cloud...")
    print(f"   Broker: {BROKER}")
    print(f"   Port: {PORT} (TLS)")
    print(f"   Username: {USERNAME}")
    
    try:
        client.connect(BROKER, PORT, 60)
        print("✅ Connection established!")
        client.loop_forever()
    except Exception as e:
        print(f"❌ Connection error: {e}")

@app.route('/')
def home():
    """Render the dashboard"""
    return render_template_string(HTML, messages=messages)

@app.route('/clear')
def clear_messages():
    """Clear all messages"""
    global messages
    messages.clear()
    return "Messages cleared! <a href='/'>Go back</a>"

if __name__ == '__main__':
    thread = threading.Thread(target=mqtt_thread, daemon=True)
    thread.start()
    
    print("="*60)
    print("🌐 IoT Security Dashboard")
    print("="*60)
    print("Dashboard URL: http://localhost:5000")
    print("Clear messages: http://localhost:5000/clear")
    print("="*60)
    print("⏳ Waiting for messages from device simulator...")
    print("="*60)
    
    app.run(debug=True, use_reloader=False, port=5000)
