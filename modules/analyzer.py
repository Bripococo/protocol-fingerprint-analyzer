import json

FINGERPRINTS = {
    "MQTT": ["CONNECT", "PUBLISH", "SUBSCRIBE"],
    "Modbus": ["0x01", "0x03", "0x04"],
    "CoAP": ["GET", "POST", "ACK"],
    "BACnet": ["Who-Is", "I-Am", "Read-Property"]
}

def load_samples(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def analyze_packet(payload):
    for proto, markers in FINGERPRINTS.items():
        if any(marker in payload for marker in markers):
            return proto
    return "Desconocido"