import time
from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient('127.0.0.1', port=5020)

if client.connect():
    print("[+] Terhubung. Sistem monitoring otomatis dimulai...")
    
    # Loop selamanya (seperti SCADA yang tidak pernah tidur)
    while True:
        result = client.read_holding_registers(address=1, count=3, device_id=1)
        
        if not result.isError():
            suhu = result.registers[0] # Indeks 0 adalah Suhu
            print(f"[*] Membaca data... Suhu saat ini: {suhu}°C")
            
            # Logika Deteksi Anomali
            if suhu > 85:
                print("[!] BAHAYA! Suhu > 85°C. Mengirim perintah darurat...")
                client.write_register(address=2, value=0, device_id=1) # Matikan Inverter
                print("[+] Inverter berhasil dimatikan. Sistem aman.")
                break # Keluar dari loop setelah aksi darurat
        else:
            print("[-] Gagal membaca data dari inverter.")
            
        time.sleep(5) # Tunggu 5 detik sebelum membaca lagi
        
    client.close()
else:
    print("[-] Gagal terhubung. Pastikan server.py masih berjalan.")