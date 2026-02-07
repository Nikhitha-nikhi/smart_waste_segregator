import serial
import time

def main():
    port = "COM12"   # ← Your Arduino COM port
    baud = 9600

    print(f"🔌 Connecting to Arduino on {port}...")

    try:
        ser = serial.Serial(port, baud, timeout=1)
        print(f"✔ Connected to {port}")
    except Exception as e:
        print(f"❌ Could not open {port}: {e}")
        return

    time.sleep(2)
    print("📡 Listening to Arduino...\n")

    while True:
        try:
            line = ser.readline().decode("utf-8").strip()
        except:
            print("⚠ Serial Error — reconnecting...")
            try:
                ser.close()
            except:
                pass
            time.sleep(1)
            ser = serial.Serial(port, baud, timeout=1)
            continue

        if line:
            print("Arduino:", line)

        time.sleep(0.05)

if __name__ == "__main__":
    main()
