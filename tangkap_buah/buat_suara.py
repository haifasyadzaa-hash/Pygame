import math, struct, wave

RATE = 22050

def simpan(nama, nada):
    """nada: daftar (frekuensi_awal, frekuensi_akhir, durasi); 0 = diam"""
    data = bytearray()
    for f1, f2, durasi in nada:
        n, fase = int(RATE * durasi), 0.0
        for i in range(n):
            fase += 2 * math.pi * (f1 + (f2 - f1) * i / n) / RATE
            volume = 0.35 * min(1, i / 200) * (1 - i / n)
            data += struct.pack("<h", int(32767 * volume * math.sin(fase)))
    with wave.open("sounds/" + nama, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(bytes(data))

simpan("lompat.wav", [(300, 700, 0.18)])
simpan("poin.wav", [(988, 988, 0.07), (1319, 1319, 0.12)])
simpan("kalah.wav", [(500, 350, 0.2), (350, 120, 0.4)])
simpan("tangkap.wav", [(880, 1320, 0.12)])
simpan("bom.wav", [(200, 50, 0.45)])
simpan("kalah.wav", [(500, 350, 0.2), (350, 120, 0.4)])
melodi = [523, 659, 784, 659, 587, 698, 880, 698, 523, 659, 784, 1047, 988, 784, 587, 0]
simpan("musik.wav", [(f, f, 0.22) for f in melodi])
