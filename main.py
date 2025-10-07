from modules.analyzer import load_samples, analyze_packet

def main():
    samples = load_samples("samples.json")
    for sample in samples:
        result = analyze_packet(sample["payload"])
        print(f"ID {sample['id']} → Protocolo detectado: {result}")

if __name__ == "__main__":
    main()