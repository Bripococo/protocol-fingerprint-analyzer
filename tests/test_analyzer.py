from modules.analyzer import analyze_packet

def test_mqtt():
    assert analyze_packet("CONNECT client123") == "MQTT"

def test_modbus():
    assert analyze_packet("0x03 0x00 0x10") == "Modbus"

def test_bacnet():
    assert analyze_packet("Who-Is device42") == "BACnet"

def test_unknown():
    assert analyze_packet("PING 192.168.1.1") == "Desconocido"