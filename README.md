Visible Light Communication for Smart Homes (SDG 7)
💡 Mini Project | Python Simulation | Sustainable Development Goal 7 – Affordable and Clean Energy
📖 Overview

This project demonstrates a Visible Light Communication (VLC) system for smart homes, where data is transmitted using LED light pulses instead of radio waves. The system simulates how regular lighting infrastructure can double as a communication channel, enabling energy-efficient, secure, and interference-free smart home automation.

By using LED-based data transmission, the project supports SDG 7 – Affordable and Clean Energy, promoting sustainable technology and efficient power usage.

🧠 Key Features

💡 Simulates LED-based data transmission (light ON/OFF pulses)

📡 Implements a receiver decoding system (photodiode simulation)

🏠 Controls smart home devices (lights, fans)

🔋 Displays energy efficiency statistics

🌱 Promotes clean energy communication systems

⚙️ System Architecture
+------------------+       Visible Light       +------------------+
|  Transmitter     |-------------------------->|  Receiver        |
| (LED Simulation) |                          | (Photodiode)     |
+--------+---------+                          +--------+---------+
         |                                             |
         |                                             |
         v                                             v
  Binary Encoding                            Binary Decoding
         |                                             |
         +------------------> Smart Home Controller --->+

🧩 Technologies Used
Component	Description
Language	Python 3.x
Modules Used	time, random
Platform	GitHub + Local Execution
SDG Alignment	SDG 7: Affordable and Clean Energy
🚀 How to Run
1️⃣ Clone this repository
git clone https://github.com/nikx-bot/vlc-smart-home.git
cd vlc-smart-home

2️⃣ Run the Python simulation
python vlc_smart_home.py

3️⃣ Choose a command when prompted:
1. TURN_ON_LIGHT
2. TURN_OFF_LIGHT
3. TURN_ON_FAN
4. TURN_OFF_FAN
5. STATUS

💻 Example Output
=== 🌍 Visible Light Communication for Smart Homes ===
Select a Command to Transmit:
1. TURN_ON_LIGHT
2. TURN_OFF_LIGHT
3. TURN_ON_FAN
4. TURN_OFF_FAN
5. STATUS

Enter your choice: 1

🔦 Transmitting via Visible Light...
💡 Light ON
🌑 Light OFF
💡 Light ON
...

📡 Receiving Signal...
🧩 Decoded Message: TURN_ON_LIGHT
💡 Smart Light: ON
🔋 Energy Efficiency: 68.45% (via LED-based VLC)

🌿 SDG 7 – Affordable and Clean Energy Alignment

This project directly supports SDG 7 by:

Using energy-efficient LEDs for dual-purpose lighting and communication.

Reducing radio frequency (RF) interference.

Demonstrating low-power, sustainable smart home connectivity.

Encouraging green technology innovation in IoT systems.

🔮 Future Enhancements

🔧 Hardware integration using Arduino + LED + LDR sensor

📱 IoT dashboard connection (e.g., Blynk or ThingSpeak)

🔒 Data encryption for secure VLC communication

🌤️ Adaptive brightness and real-time energy monitoring

🧾 Project Structure
vlc-smart-home/
│
├── vlc_smart_home.py        # Main Python simulation
├── README.md                # Project documentation (this file)
└── LICENSE (optional)

🧑‍💻 Author

Mona (nikx-bot)
🎓 Mini Project: Visible Light Communication for Smart Homes
🌱 Guided by SDG 7 — Affordable and Clean Energy

📜 License

This project is open-source and available under the MIT License.
