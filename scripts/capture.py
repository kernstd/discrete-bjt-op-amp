
import serial

PORT = "/dev/cu.usbmodem101"  
BAUD = 9600                    
FILENAME = "filenamehere.csv"

with serial.Serial(PORT, BAUD, timeout=1) as ser, open(FILENAME, "w") as f:
    f.write("Vin,Vout\n")
    print(f"Logging to {FILENAME}... Wait 1s then sweep pot from 0V to 5V, Ctrl + C to save")
    try:
        while True:
            line = ser.readline().decode("utf-8", errors="ignore").strip()
            if "|" in line:
                vin, vout = [val.strip() for val in line.split("|")]
                f.write(f"{vin},{vout}\n")
                print(f"Vin={vin}V | Vout={vout}V")
    except KeyboardInterrupt:
        print(f"\nSaved {FILENAME}!")