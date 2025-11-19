import time
import sys

# Fungsi untuk menampilkan teks berwarna
def print_color(text, color_code):
    print(f"\033[{color_code}m{text}\033[0m")

# Fungsi untuk teks muncul perlahan
def slowprint(text, delay=0.05):
    for char in text:
        print(char, end="")
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Garis pemisah berwarna
def sep():
    print_color("=" * 60, "93")  # Kuning muda

# Opening yang menarik
def opening():
    sep()
    print_color("                 LEGACY OF MAJAPAHIT", "95")
    print_color("        PENULISAN ULANG SEJARAH ADA DITANGANMU", "95")
    sep()
    slowprint("Angin membawa kabar tentang sebuah negeri besar...", 0.07)
    slowprint("Majapahit berdiri megah.", 0.07)
def slowprint(text, delay=0.05):
    for char in text:
        print(char, end="")
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Garis pemisah berwarna
def sep():
    print_color("=" * 60, "93")  # Kuning muda

# Opening yang menarik
def opening():
    sep()
    print_color("                 LEGACY OF MAJAPAHIT", "95")
    print_color("        PENULISAN ULANG SEJARAH ADA DITANGANMU", "95")
    sep()
    slowprint("Angin membawa kabar tentang sebuah negeri besar...", 0.07)
    slowprint("Majapahit berdiri megah.", 0.07)
def slowprint(text, delay=0.05):
    for char in text:
        print(char, end="")
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Garis pemisah berwarna
def sep():
    print_color("=" * 60, "93")  # Kuning muda

# Opening yang menarik
def opening():
    sep()
    print_color("                 LEGACY OF MAJAPAHIT", "95")
    print_color("        PENULISAN ULANG SEJARAH ADA DITANGANMU", "95")
    sep()
    slowprint("Angin membawa kabar tentang sebuah negeri besar...", 0.07)
    slowprint("Majapahit berdiri megah.", 0.07)
def slowprint(text, delay=0.05):
    for char in text:
        print(char, end="")
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Garis pemisah berwarna
def sep():
    print_color("=" * 60, "93")  # Kuning muda

# Opening yang menarik
def opening():
    sep()
    print_color("                 LEGACY OF MAJAPAHIT", "95")
    print_color("        PENULISAN ULANG SEJARAH ADA DITANGANMU", "95")
    sep()
    slowprint("Angin membawa kabar tentang sebuah negeri besar...", 0.07)
    slowprint("Majapahit berdiri megah.", 0.07)
    slowprint("")
    slowprint("Namun kemakmuran bukanlah janji… melainkan pilihan.")
    slowprint("")
    slowprint("Ketika masa berubah,")
    slowprint("para raja bangkit satu per satu—")
    slowprint("mewariskan kejayaan, peperangan, intrik,")
    slowprint("dan keputusan yang mengguncang Nusantara.")
    slowprint("")
    slowprint("Kini, sejarah ada di tanganmu.")
    slowprint("mewakili para raja yang pernah memegang Praja Wisesa.")
    slowprint("Menentukan arah:")
    slowprint("Apakah Majapahit akan Makmur?")
    slowprint("Atau Runtuh?")
    slowprint("")
    slowprint("Kerajaan menunggu titahmu…")
    slowprint("Pilihan ada di tanganmu, Sang Pewaris Tahta.")
    sep()

# PEMILIHAN RAJA, DESKRIPSI RAJA, STATS RAJA
def sep():
    print("=" * 45)

def pilih_raja():
    sep()
    print("                 PILIH PERIODE RAJA MAJAPAHIT")
    sep()
    print("Pilih raja yang ingin kamu mainkan:\n")

    raja_list = {
        "1": {
            "nama": "Raden Wijaya (1293–1309 M)",
            "desc": "Pendiri Majapahit, ahli strategi dan diplomasi.",
            "benefit": "DIPLOMASI +10%, MILITER +15%",
            "minus": "Loyalitas pejabat rendah",
            "stats": "EKONOMI 5 | MILITER 6 | STABILISASI 5 | DIPLOMASI 5 | MORAL 6",
            "krisis": "Kekacauan pasca Singasari, dan ancaman Mongol.",
            "opening": "Kamu memulai di tengah kehancuran Singasari."
        },
        "2": {
            "nama": "Jayanegara (1309–1328 M)",
            "desc": "Raja muda yang menghadapi banyak pemberontakan.",
            "benefit": "STABILISASI +10%, MORAL +10%",
            "minus": "Tidak mendapat kepercayaan rakyat",
            "stats": "EKONOMI 8 | MILITER 7 | STABILISASI 6 | DIPLOMASI 7 | MORAL 8",
            "krisis": "Banyak pemberontakan internal.",
            "opening": "Pengkhianatan mengintai di setiap sudut istana."
        },
        "3": {
            "nama": "Tribhuwana Wijayatunggadewi (1328–1350 M)",
            "desc": "Ratu yang memperluas wilayah Majapahit secara signifikan.",

    pilihan = get_input("Pilih raja: ")
    if pilihan not in raja_list:
        print_color("Pilihan tidak valid, otomatis memilih opsi 1.", "91")
        pilihan = "1"

    r = raja_list[pilihan]
    sep()
    print_color(f"RAJA TERPILIH: {r['nama']}", "92")
    sep()
    print(r["desc"])
    sep()
    print(r["opening"])

    # Lanjut ke decision masing-masing raja
    if pilihan == "1":
        mulai_raden_wijaya()
    elif pilihan == "2":
        mulai_jayanegara()
    elif pilihan == "3":
        mulai_tribhuwana_wijayatunggadewi()
    elif pilihan == "4":
        mulai_hayam_wuruk()
    elif pilihan == "5":
        mulai_wikramawardhana()
    elif pilihan == "6":
        mulai_suhita()
    elif pilihan == "7":
        mulai_kertawijaya()
    elif pilihan == "8":
        mulai_rajasawardhana()
    elif pilihan == "9":
        mulai_purwawisesa()
    elif pilihan == "10":
        mulai_bhre_pandansalas()
    elif pilihan == "11":
        mulai_bhre_kertabhumi()
    elif pilihan == "12":
        mulai_girindrawardhana()
    elif pilihan == "13":
        mulai_patih_udara()

# =================== CERITA RAJA ===================

# Berikut adalah contoh lengkap decision dan ending dari masing-masing raja.
# Saya akan mengisi semua decision dan ending dari semua raja selanjutnya.

# =================== Raden Wijaya ===================

def mulai_raden_wijaya():
    # DECISION 1 – MEMBANGUN ALIANSI ATAU MENGUMPULKAN PASUKAN
    sep()
    slowprint("Tahun 1293. Nusantara bergolak.")
    slowprint("Singasari runtuh di tangan Jayakatwang, Kadiri kembali berkuasa, dan dari utara…")
    slowprint("Datang armada Mongol, membawa ambisi dan ketakutan bagi seluruh Jawa.")
    slowprint("")
    slowprint("Di tengah kekacauan ini, Raden Wijaya berdiri sebagai satu-satunya harapan.")
    sep()
    slowprint("Langkah pertamamu akan menentukan apakah Majapahit akan lahir… atau hancur sebelum waktunya.")
    sep()

    print("PILIH KEPUTUSAN AWAL:\n")
    print("1. Membangun aliansi dengan Mongol untuk menjatuhkan Jayakatwang.")
    print("2. Mengumpulkan pasukan dari sisa prajurit Singasari.")
    print("3. Menenangkan rakyat dan fokus pada stabilisasi internal.\n")

    # --- pastikan input dijalankan di dalam fungsi ---
    pilihan1 = input("Pilihanmu: ")

    if pilihan1 == "1":
        sep()
        slowprint("Kamu memilih untuk bekerja sama dengan Mongol.")
        slowprint("Meski berbahaya, ini adalah cara tercepat membalas kekalahan Singasari.")
        slowprint("Jenderal Mongol menghormatimu karena kecerdikanmu.")
        sep()
        slowprint("• MILITER +20")
        slowprint("• DIPLOMASI +10 (sementara dengan Mongol)")
        slowprint("Namun mereka tidak menyukai pengkhianatan. Hati-hatilah di kemudian hari.")
        sep()

    elif pilihan1 == "2":
        sep()
        slowprint("Kamu memanggil sisa prajurit Singasari untuk kembali berjuang.")
        slowprint("Mereka datang dengan dendam membara atas kehancuran kerajaan mereka.")
        sep()
        slowprint("• MILITER +15")
        slowprint("• MORAL +20")
        slowprint("Namun Jayakatwang mulai curiga dan bersiap menghadangmu.")
            "opening": "Kamu memimpin ekspansi besar Majapahit."
        },
        "4": {
            "nama": "Hayam Wuruk (1350–1389 M)",
            "desc": "Raja terbesar Majapahit.",
            "benefit": "EKONOMI +20%, MILITER +15%",
            "minus": "Ketergantungan pada tokoh besar",
            "stats": "EKONOMI 10 | MILITER 9 | STABILISASI 8 | DIPLOMASI 9 | MORAL 10",
            "krisis": "Ancaman eksternal meningkat.",
            "opening": "Kamu berada di puncak kejayaan Majapahit."
        },
        "5": {
            "nama": "Wikramawardhana (1389–1429 M)",
            "desc": "Raja di masa Perang Paregreg.",
            "benefit": "MILITER +25%, STABILISASI +10%",
            "minus": "EKONOMI -30%, Kesejahteraan rakyat turun drastis.",
            "stats": "EKONOMI 5 | MILITER 7 | STABILISASI 4 | DIPLOMASI 6 | MORAL 5",
            "krisis": "Perang Paregreg.",
            "opening": "Majapahit mulai melemah, perang saudara pecah."
        },
        "6": {
            "nama": "Suhita (1429–1447 M)",
            "desc": "Memimpin pada masa kemunduran Majapahit.",
            "benefit": "DIPLOMASI +15%, MORAL +10%",
            "minus": "MILITER -20%, Kekuatan menurun.",
            "stats": "EKONOMI 6 | MILITER 5 | STABILISASI 5 | DIPLOMASI 7 | MORAL 6",
            "krisis": "Tekanan dari kerajaan tetangga.",
            "opening": "Kamu memimpin di masa serba sulit."
        },
        "7": {
            "nama": "Kertawijaya (1447–1451 M)",
            "desc": "Berusaha memperkuat kembali Majapahit.",
            "benefit": "MILITER +20%, STABILISASI +15%",
            "minus": "DIPLOMASI -15%, hubungan memburuk.",
            "stats": "EKONOMI 7 | MILITER 6 | STABILISASI 6 | DIPLOMASI 5 | MORAL 7",
            "krisis": "Tekanan eksternal meningkat.",
            "opening": "Kamu memperkuat militer untuk bertahan."
        },
        "8": {
            "nama": "Rajasawardhana (1451–1453 M)",
            "desc": "Menghadapi pemberontakan internal.",
            "benefit": "STABILISASI +20%, MORAL +15%",
            "minus": "EKONOMI -20%, konflik internal.",
            "stats": "EKONOMI 6 | MILITER 7 | STABILISASI 7 | DIPLOMASI 6 | MORAL 8",
            "krisis": "Pemberontakan internal.",
            "opening": "Istana bergolak dan rakyat resah."
        },
        "9": {
            "nama": "Purwawisesa (1456–1466 M)",
            "desc": "Mencoba memperbaiki ekonomi Majapahit.",
            "benefit": "EKONOMI +15%, DIPLOMASI +10%",
            "minus": "Pendapatan kerajaan menurun drastis.",
            "stats": "EKONOMI 7 | MILITER 6 | STABILISASI 6 | DIPLOMASI 7 | MORAL 7",
            "krisis": "Ekonomi melemah.",
            "opening": "Padi gagal panen, kas menipis."
        },
        "10": {
            "nama": "Bhre Pandansalas (1466–1468 M)",
            "desc": "Raja lemah tanpa pengaruh besar.",
            "benefit": "MILITER +15%, STABILISASI +10%",
            "minus": "EKONOMI -25%, tekanan eksternal.",
            "stats": "EKONOMI 3 | MILITER 4 | STABILISASI 2 | DIPLOMASI 3 | MORAL 3",
            "krisis": "Semua indikator menurun perlahan.",
            "opening": "Majapahit kini hanya nama."
        },
        "11": {
            "nama": "Bhre Kertabhumi (1468–1478 M)",
            "desc": "Cerdas tapi lambat beradaptasi.",
            "benefit": "EKONOMI +15%, STABILISASI +15%",
            "minus": "MILITER -20%, kekuatan melemah.",
            "stats": "EKONOMI 6 | MILITER 5 | STABILISASI 4 | DIPLOMASI 5 | MORAL 4",
            "krisis": "Tekanan kerajaan tetangga.",
            "opening": "Musuh-musuh mulai mengepung Majapahit."
        },
        "12": {
            "nama": "Girindrawardhana (1478–1489 M)",
            "desc": "Naik tahta lewat kudeta.",
            "benefit": "MILITER +45%",
            "minus": "DIPLOMASI -30%, chaos effect.",
            "stats": "EKONOMI 5 | MILITER 7 | STABILISASI 4 | DIPLOMASI 3 | MORAL 3",
            "krisis": "Perang saudara.",
            "opening": "Kamu merebut tahta dengan darah."
        },
        "13": {
            "nama": "Patih Udara (1489–1527 M)",
            "desc": "Raja terakhir Majapahit.",
            "benefit": "DIPLOMASI +20% (jalur era baru)",
            "minus": "MILITER -15%, tidak bisa mempertahankan wilayah.",
            "stats": "EKONOMI 3 | MILITER 4 | STABILISASI 2 | DIPLOMASI 3 | MORAL 3",
            "krisis": "Serangan Kesultanan Demak.",
            "opening": "Kamu adalah perisai terakhir Majapahit."
        },
    }
    for k, v in raja_list.items():
        print_color(f"{k}. {v['nama']} — {v['desc']}", "96")
        print(f"   {v['benefit']}")
        print(f"   {v['minus']}")
        print(f"   {v['stats']}\n")
    sep()
    pilihan = input("Pilih raja (1-13): ")

    if pilihan in raja_list:
        r = raja_list[pilihan]
        sep()
        print(f"RAJA TERPILIH: {r['nama']}")
        sep()
        print("DESKRIPSI :", r["desc"])
        print("STATS     :", r["stats"])
        print("KRISIS    :", r["krisis"])
        print("BENEFIT   :", r["benefit"])
        sep()
        print("OPENING:")
        print(r["opening"])
        sep()
    else:
        print("Pilihan tidak valid!")

# RADEN WIJAYA

def sep():
    print("=" * 70)

# -----------------------------------------
# RAJA 1 — RADEN WIJAYA
# -----------------------------------------

def raja1_opening():
    sep()
    print("                  RAJA 1 — RADEN WIJAYA (1293–1309)")
    print("               Era Pendirian & Penataan Fondasi")
    sep()
    print("Dari reruntuhan Singasari, sebuah kerajaan baru mencoba lahir.")
    print("Kau adalah RADEN WIJAYA — ahli strategi, licik, dan cerdik.")
    print("Majapahit masih berupa desa kecil di hutan Tarik. Pasukan kecil.")
    print("Mongol datang dari utara. Jayakatwang menguasai Kediri.")
    print("Keputusanmu menentukan apakah Majapahit lahir... atau mati.")
    sep()

def raja1_deskripsi():
    sep()
    print("🌱 KONDISI KERAJAAN (Awal Majapahit)")
    sep()
    print("- Negara baru berdiri dari hutan Tarik.")
    print("- Ekonomi lemah, bergantung pada bertani & hasil hutan.")
    print("- Pasukan sedikit, ancaman: Kediri, Mongol, dan pemberontak.")
    print("- Administrasi belum rapi, banyak wilayah belum setia.")
    sep()
    print("📊 STAT AWAL RADEN WIJAYA")
    print("ECO: 2/10")
    print("MIL: 7/10")
    print("STB: 6/10")
    print("DIP: 3/10")
    print("MOR: 6/10")
    sep()
    print("🎮 BENEFIT & MINUS")
    print("+ Bonus:")
    print("  +2 MIL   (strategi perang kuat)")
    print("  +1 STB   (loyalitas rakyat awal cukup stabil)")
    print("- Minus:")
    print("  ECO rendah, DIP lemah (kerajaan baru tidak dikenal)")
    sep()








# DATA RAJA
