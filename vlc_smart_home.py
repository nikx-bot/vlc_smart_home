import time
import random

# -------------------------------
# Simulated Visible Light Communication System
# -------------------------------

# Dictionary of Smart Home Commands
COMMANDS = {
    "1": "TURN_ON_LIGHT",
    "2": "TURN_OFF_LIGHT",
    "3": "TURN_ON_FAN",
    "4": "TURN_OFF_FAN",
    "5": "STATUS"
}

# Encode message into binary
def encode_message(message):
    binary = ''.join(format(ord(char), '08b') for char in message)
    return binary

# Simulate LED Light Transmission
def transmit(binary_data):
    print("\n🔦 Transmitting via Visible Light...")
    transmitted_signal = []
    for bit in binary_data:
        if bit == '1':
            print("💡 Light ON")
            transmitted_signal.append(1)
        else:
            print("🌑 Light OFF")
            transmitted_signal.append(0)
        time.sleep(0.1)
    return transmitted_signal

# Simulate Receiver (Photodiode)
def receive(transmitted_signal):
    print("\n📡 Receiving Signal...")
    received_binary = ''.join(str(bit) for bit in transmitted_signal)
    return received_binary

# Decode Binary Back to Text
def decode_message(binary_data):
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_message = ''.join(chr(int(char, 2)) for char in chars)
    return decoded_message

# Smart Home Controller
def control_device(command):
    if command == "TURN_ON_LIGHT":
        print("💡 Smart Light: ON")
    elif command == "TURN_OFF_LIGHT":
        print("💡 Smart Light: OFF")
    elif command == "TURN_ON_FAN":
        print("🌀 Smart Fan: ON")
    elif command == "TURN_OFF_FAN":
        print("🌀 Smart Fan: OFF")
    elif command == "STATUS":
        print("🏠 Smart Home Status: All systems operational.")
    else:
        print("⚠️ Unknown Command.")

# Energy Efficiency Tracker
def energy_usage(transmitted_signal):
    total_bits = len(transmitted_signal)
    on_bits = transmitted_signal.count(1)
    energy_saved = (1 - (on_bits / total_bits)) * 100
    print(f"\n🔋 Energy Efficiency: {energy_saved:.2f}% (via LED-based VLC)")

# -------------------------------
# Main Execution
# -------------------------------
def main():
    print("=== 🌍 Visible Light Communication for Smart Homes ===")
    print("Select a Command to Transmit:")
    for key, value in COMMANDS.items():
        print(f"{key}. {value}")

    choice = input("\nEnter your choice: ")
    if choice not in COMMANDS:
        print("Invalid choice!")
        return

    message = COMMANDS[choice]
    binary_data = encode_message(message)
    signal = transmit(binary_data)
    received_binary = receive(signal)
    decoded_message = decode_message(received_binary)

    print(f"\n🧩 Decoded Message: {decoded_message}")
    control_device(decoded_message)
    energy_usage(signal)

if __name__ == "__main__":
    main()
