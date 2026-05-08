import qrcode
import os

# Link Deep Link (Berhenti tepat di tanda sama dengan)
base_url = "https://docs.google.com/forms/d/e/1FAIpQLScMoO7KCFGgdLlopOOdjOu0LYpbb15_5gx6Oo6OPS5SKX_3Zg/viewform?usp=pp_url&entry.1228532296="

# Daftar nama motor (harus sama persis ejaannya dengan di Form)
# Catatan: Di form kamu ada yang pakai 'V' besar dan 'v' kecil. Saya samakan di sini:
motors = [
    "Motor 24V - 1",
    "Motor 24v - 2",
    "Motor 24v - 3"
]

# Membuat folder penyimpanan jika belum ada
if not os.path.exists('QR_Gedung_A'):
    os.makedirs('QR_Gedung_A')

for m in motors:
    # Format nama untuk URL (mengubah spasi menjadi +)[cite: 1]
    formatted_name = m.replace(" ", "+")
    full_url = base_url + formatted_name
    
    # Membuat QR Code[cite: 1]
    qr = qrcode.make(full_url)
    
    # Simpan file[cite: 1]
    file_name = f"QR_Gedung_A/{m.replace(' ', '_')}.png"
    qr.save(file_name)
    print(f"Berhasil membuat QR untuk: {m}")

print("\nSukses! Sekarang buka folder 'QR_Gedung_A' di VS Code untuk melihat hasilnya.")