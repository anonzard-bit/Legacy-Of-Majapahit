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
    slowprint("")
    slowprint("Namun kemakmuran bukanlah janji… melainkan pilihan.", 0.07)
    slowprint("")
    slowprint("Ketika masa berubah,", 0.07)
    slowprint("para raja bangkit satu per satu—", 0.07)
    slowprint("mewariskan kejayaan, peperangan, intrik,", 0.07)
    slowprint("dan keputusan yang mengguncang Nusantara.", 0.07)
    slowprint("")
    slowprint("Kini, sejarah ada di tanganmu.", 0.07)
    slowprint("Menentukan arah: Makmur atau Runtuh?", 0.07)
    sep()

# Fungsi untuk menampilkan pilihan dengan warna
def tampilkan_pilihan(pilihan_list):
    for idx, pilihan in enumerate(pilihan_list, 1):
        print_color(f"{idx}. {pilihan}", "96")  # Cyan muda

# Fungsi untuk mendapatkan input dari pengguna
def get_input(prompt):
    print_color(prompt, "92")  # Hijau muda
    return input(">>> ")

# ======================= GAME MULAI =======================

# Pilihan raja dan ceritanya
def pilih_raja():
    sep()
    print_color("PILIH PERIODE RAJA:\n", "93")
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
            "benefit": "EKONOMI +15%, DIPLOMASI +10%",
            "minus": "Resiko pemberontakan meningkat",
            "stats": "EKONOMI 9 | MILITER 8 | STABILISASI 7 | DIPLOMASI 8 | MORAL 9",
            "krisis": "Ekspansi wilayah dan konsolidasi kekuasaan.",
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
        sep()

    elif pilihan1 == "3":
        sep()
        slowprint("Kamu memutuskan untuk meraih hati rakyat terlebih dahulu.")
        slowprint("Desa dibangun, lumbung dibuka, keadilan ditegakkan.")
        sep()
        slowprint("• STABILISASI +20")
        slowprint("• EKONOMI +10")
        slowprint("Namun tanpa kekuatan militer, ancaman dari Jayakatwang semakin dekat.")
        sep()
    else:
        sep()
        slowprint("Pilihan tidak valid. Asumsikan pilihan '3'.")
        pilihan1 = "3"

    # DECISION 2 – MENGHADAPI MONGOL
    sep()
    slowprint("Beberapa minggu berlalu…")
    slowprint("Bara perang akhirnya mereda. Jayakatwang tertangkap dan Kadiri runtuh.")
    slowprint("")
    slowprint("Namun kemenangan ini membawa masalah baru.")
    slowprint("Pasukan Mongol kini menuntut wilayah, upeti, dan kesetiaan.")
    sep()

    print("\nDECISION 2 – APA LANGKAHMU TERHADAP MONGOL?\n")
    print("1. Mengusir Mongol dengan tipu daya.")
    print("2. Menyerang Mongol secara langsung.\n")

    pilihan2 = input("Pilihanmu: ")
    if pilihan2 not in ("1","2"):
        sep(); slowprint("Pilihan tidak valid. Asumsikan '1'."); pilihan2 = "1"

    if pilihan2 == "1":
        sep()
        slowprint("Kamu mengundang para petinggi Mongol ke pesta kemenangan.")
        slowprint("Saat mereka lengah, kamu menyerang secara cepat dan tepat.")
        sep()
        slowprint("• DIPLOMASI +20")
        slowprint("• STABILITAS +10")
        sep()

    elif pilihan2 == "2":
        sep()
        slowprint("Kamu memilih perang terbuka melawan Mongol!")
        slowprint("Pertempuran besar terjadi di tepi Kali Brantas.")
        sep()
        slowprint("• MILITER +20")
        slowprint("• EKONOMI -20")
        sep()

    # DECISION 3 – MENGHADAPI RANGGALAWÉ
    sep()
    slowprint("Tak lama setelah Mongol terusir, muncul masalah baru.")
    slowprint("Ranggalawe, salah satu pengikutmu, merasa tidak puas.")
    sep()

    print("\nDECISION 3 – BAGAIMANA MENGHADAPI RANGGALAWÉ?\n")
    print("1. Diplomasi — beri jabatan untuk meredakan kemarahan.")
    print("2. Tumpas pemberontakan secara cepat.\n")

    pilihan3 = input("Pilihanmu: ")
    if pilihan3 not in ("1","2"):
        sep(); slowprint("Pilihan tidak valid. Asumsikan '1'."); pilihan3 = "1"

    if pilihan3 == "1":
        sep()
        slowprint("Kamu memilih jalan damai.")
        sep()
        slowprint("• DIPLOMASI +20")
        slowprint("• STABILISASI +10")
        slowprint("• MORAL +10")
        sep()
    else:
        sep()
        slowprint("Kamu memerintahkan operasi militer kilat.")
        sep()
        slowprint("• MILITER +20")
        slowprint("• MORAL -10")
        sep()

    # DECISION 4 – MENATA ADMINISTRASI
    sep()
    slowprint("Administrasi kerajaan berantakan. Saatnya menentukan model pemerintahan.")
    print("\nDECISION 4 – BAGAIANA MENATA ADMINISTRASI?\n")
    print("1. Menunjuk pejabat dari kerabat dekat dan bangsawan.")
    print("2. Memilih pejabat dari rakyat berbakat yang loyal.")
    print("3. Membagi kekuasaan ke daerah (proto–mantri sistem).\n")

    pilihan4 = input("Pilihanmu: ")
    if pilihan4 not in ("1","2","3"):
        sep(); slowprint("Pilihan tidak valid. Asumsikan '2'."); pilihan4 = "2"

    if pilihan4 == "1":
        sep(); slowprint("• STABILISASI +20"); slowprint("• MORAL -10"); sep()
    elif pilihan4 == "2":
        sep(); slowprint("• MORAL +20"); slowprint("• DIPLOMASI +10"); slowprint("• STABILISASI -10"); sep()
    else:
        sep(); slowprint("• EKONOMI +10"); slowprint("• MILITER +10"); slowprint("• STABILISASI -10"); sep()

    # DECISION 5 – LANGKAH STRATEGIS BERIKUTNYA
    sep()
    slowprint("Apakah kerajaan harus memperluas wilayah atau memperkuat diri dahulu?")
    print("\nDECISION 5 – LANGKAH STRATEGIS BERIKUTNYA?\n")
    print("1. Ekspansi ke wilayah pinggiran (Tumapel ~ Kediri).")
    print("2. Konsolidasi internal: fokus infrastruktur & pertanian.")
    print("3. Latihan militer besar-besaran untuk mempersiapkan perang.\n")

    pilihan5 = input("Pilihanmu: ")
    if pilihan5 not in ("1","2","3"):
        sep(); slowprint("Pilihan tidak valid. Asumsikan '2'."); pilihan5 = "2"

    if pilihan5 == "1":
        sep(); slowprint("• MILITER +10"); slowprint("• DIPLOMASI +10"); slowprint("• EKONOMI -10"); sep()
    elif pilihan5 == "2":
        sep(); slowprint("• EKONOMI +20"); slowprint("• MORAL +10"); slowprint("• MILITER -10"); sep()
    else:
        sep(); slowprint("• MILITER +30"); slowprint("• EKONOMI -10"); slowprint("• MORAL -10"); sep()

    #   STATISTIK AKHIR 
    MILITER = 0
    EKONOMI = 0
    STABILISASI = 0
    DIPLOMASI = 0
    MORAL = 0

    # PILIHAN 1
    if pilihan1 == "1":
        MILITER += 20
        DIPLOMASI += 10
    elif pilihan1 == "2":
        MILITER += 15
        MORAL += 20
    elif pilihan1 == "3":
        STABILISASI += 20
        EKONOMI += 10

    # PILIHAN 2
    if pilihan2 == "1":
        DIPLOMASI += 20
        STABILISASI += 10
    elif pilihan2 == "2":
        MILITER += 20
        EKONOMI -= 20

    # PILIHAN 3
    if pilihan3 == "1":
        DIPLOMASI += 20
        STABILISASI += 10
        MORAL += 10
    elif pilihan3 == "2":
        MILITER += 20
        MORAL -= 10

    # PILIHAN 4
    if pilihan4 == "1":
        STABILISASI += 20
        MORAL -= 10
    elif pilihan4 == "2":
        MORAL += 20
        DIPLOMASI += 10
        STABILISASI -= 10
    elif pilihan4 == "3":
        EKONOMI += 10
        MILITER += 10
        STABILISASI -= 10

    # PILIHAN 5
    if pilihan5 == "1":
        MILITER += 10
        DIPLOMASI += 10
        EKONOMI -= 10
    elif pilihan5 == "2":
        EKONOMI += 20
        MORAL += 10
        MILITER -= 10
    elif pilihan5 == "3":
        MILITER += 30
        EKONOMI -= 10
        MORAL -= 10

    # PRINT ENDING
    sep()
    slowprint("Kini masa depan Majapahit ditentukan oleh kondisi akhir kerajaannya…")
    sep()

    print("\n=== STATUS AKHIR MAJAPAHIT ===")
    print(f"MILITER      : {MILITER}")
    print(f"EKONOMI      : {EKONOMI}")
    print(f"STABILISASI  : {STABILISASI}")
    print(f"DIPLOMASI    : {DIPLOMASI}")
    print(f"MORAL        : {MORAL}")
    sep()

    # STATISTIK ENDING
    poin_mil = MILITER >= 10
    poin_eco = EKONOMI >= 0
    poin_stb = STABILISASI >= 10
    poin_dip = DIPLOMASI >= 5
    poin_mor = MORAL >= 5

    if poin_mil and poin_eco and poin_stb and poin_dip and poin_mor:
        sep()
        slowprint("=== GOOD ENDING — 'Cikal Bakal Kejayaan Majapahit' ===")
        slowprint("Semua pilar kerajaan tercapai. Era keemasan menanti.")
        sep()
    else:
        sep()
        slowprint("=== BAD ENDING — 'Kerajaan yang Rapuh' ===")
        if not poin_mil:
            slowprint("- Militer terlalu lemah.")
        if not poin_eco:
            slowprint("- Ekonomi kolaps.")
        if not poin_stb:
            slowprint("- Stabilitas terguncang.")
        if not poin_dip:
            slowprint("- Diplomasi bermasalah.")
        if not poin_mor:
            slowprint("- Moral rakyat/prajurit rendah.")
        sep()

#   TRUE ENDING — Penjelasan Sejarah Nyata
        sep()
        slowprint("=== TRUE ENDING — SEJARAH NYATA ===")

    if poin_mil and poin_eco and poin_stb and poin_dip and poin_mor:
        slowprint("Selamat! Keputusanmu membawa Majapahit menuju era keemasan.")
        slowprint("Di dunia nyata, Raden Wijaya berhasil mendirikan Majapahit pada tahun 1293,")
        slowprint("setelah mengalahkan Jayakatwang dan memanfaatkan pasukan Mongol secara cerdik.")
        slowprint("Kerajaan ini menjadi pusat kekuatan politik, militer, dan ekonomi di Nusantara.")
        slowprint("Rakyat mulai merasakan stabilitas, pertanian dan perdagangan berkembang,")
        slowprint("dan moral serta loyalitas prajurit tinggi.")
        slowprint("Keputusanmu untuk membangun aliansi yang tepat dan menata administrasi")
        slowprint("mencerminkan strategi nyata Raden Wijaya dalam menyatukan berbagai faksi.")
        slowprint("Majapahit menjadi pondasi bagi kejayaan masa depan kerajaan ini,")
        slowprint("menguasai perdagangan, budaya, dan diplomasi di seluruh kepulauan Nusantara.")
    else:
        slowprint("Keputusanmu menyebabkan beberapa masalah besar bagi Majapahit.")
        slowprint("Di dunia nyata, meski Raden Wijaya tetap mendirikan Majapahit,")
        slowprint("tantangan internal dan eksternal sering melemahkan stabilitas awal kerajaan.")
        slowprint("Konflik internal dengan bangsawan atau pemberontakan prajurit bisa terjadi,")
        slowprint("menghambat pembangunan ekonomi dan menurunkan moral rakyat.")
        slowprint("Ketidakmampuan mengatur diplomasi atau administrasi yang baik")
        slowprint("dapat menyebabkan tekanan dari kerajaan tetangga atau sisa pasukan Mongol.")
        slowprint("Hasilnya, Majapahit mungkin tetap berdiri, tetapi tidak sekuat dan secepat")
        slowprint("dalam merebut kejayaan yang nyata terjadi di sejarah.")
        slowprint("Sejarah mengajarkan bahwa kepemimpinan yang bijak, strategi cerdas,")
        slowprint("dan pengelolaan rakyat adalah kunci kesuksesan kerajaan.")
sep()

def ending():
        sep()
        print("👋 Terima kasih telah memainkan 'Legacy of Majapahit'!")
        print("Semoga kamu menikmati perjalanan sejarah ini.")
        sep()
        print("Apakah kamu ingin mencoba lagi dengan raja atau keputusan berbeda?")
        ulang = input("Ketik 'y' untuk mengulang, atau enter untuk keluar: ")
        if ulang.lower() == 'y':
            pilih_raja()

# =================== Jayanegara ===================

def mulai_jayanegara():
    sep()
    print_color("Tahun 1309. Pemerintahan muda penuh tantangan...", "93")
    slowprint("Banyak pemberontakan dan ketidakpercayaan rakyat.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Memperkuat kekuasaan melalui kekerasan.", "96")
    print_color("2. Melakukan reformasi dan menenangkan rakyat.", "96")
    print_color("3. Mengirim utusan untuk diplomasi ke tetangga.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Kekerasan memperkuat kekuasaan, tapi rakyat semakin resah.")
        print("Kamu memperketat kendali, tapi risiko pemberontakan semakin tinggi.")
        akhir_buruk("Kerusakan internal mempercepat kejatuhan.")
    elif pilihan1 == "2":
        print("Reformasi dan diplomasi membuat rakyat merasa dihargai.")
        print("Kekuasaanmu stabil, namun ancaman tetap ada.")
        akhir_baik("Majapahit bertahan dan memperkuat fondasi.")
    elif pilihan1 == "3":
        print("Diplomasi meningkatkan hubungan dengan tetangga.")
        print("Namun, ancaman dari dalam tetap mengintai.")
        akhir_neutral("Kekuasaanmu stabil, tapi belum kokoh.")
    else:
        print("Pilihan tidak valid, asumsikan '2'.")
        print("Kamu memilih jalan damai dan stabilisasi.")
        akhir_baik()

# =================== Tribhuwana Wijayatunggadewi ===================

def mulai_tribhuwana_wijayatunggadewi():
    sep()
    print_color("Tahun 1328. Ratu memimpin ekspansi besar-besaran...", "93")
    slowprint("Wilayah diperluas, kekuasaan makin kokoh.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Fokus pada pembangunan pelabuhan dan perdagangan.", "96")
    print_color("2. Memperkuat militer dan menaklukkan tetangga.", "96")
    print_color("3. Menjaga stabilitas dan memperbaiki ekonomi.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Perdagangan berkembang, ekonomi majapahit meningkat.")
        print("Namun, militer dan stabilitas masih menjadi tantangan.")
        akhir_baik("Majapahit menjadi pusat kekuasaan dan kekayaan.")
    elif pilihan1 == "2":
        print("Militer besar, tapi ekonomi dan rakyat terbebani.")
        print("Perlawanan dari tetangga muncul.")
        akhir_buruk("Konflik berkepanjangan dan keruntuhan.")
    elif pilihan1 == "3":
        print("Stabilitas dan ekonomi membaik, kerajaan kuat dan damai.")
        akhir_baik("Majapahit mencapai puncak kejayaannya.")
    else:
        print("Pilihan tidak valid, asumsikan '3'.")
        print("Fokus pada stabilitas dan ekonomi.")
        akhir_baik()

# =================== Hayam Wuruk ===================

def mulai_hayam_wuruk():
    sep()
    print_color("Tahun 1350. Puncak kejayaan Majapahit...", "93")
    slowprint("Kamu memimpin di masa kejayaan dan kekuasaan penuh.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Memperluas kekuasaan melalui ekspansi militer.", "96")
    print_color("2. Fokus pada kebudayaan dan keagamaan.", "96")
    print_color("3. Menjalin aliansi dengan kerajaan tetangga.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Ekspansi besar-besaran, wilayah luas dan kekayaan melimpah.")
        print("Tapi, beban militer dan administrasi menjadi berat.")
        akhir_baik("Majapahit berada di puncak kekuasaan.")
    elif pilihan1 == "2":
        print("Kebudayaan dan keagamaan berkembang pesat, memperkuat identitas.")
        print("Kekuasaan stabil dan dihormati.")
        akhir_baik("Kejayaan budaya Majapahit bersinar sepanjang masa.")
    elif pilihan1 == "3":
        print("Aliansi memperkuat posisi, namun mengurangi kedaulatan.")
        print("Perjanjian dan politik rumit.")
        akhir_neutral("Kekuatan Majapahit tetap kokoh.")
    else:
        print("Pilihan tidak valid, asumsikan '2'.")
        print("Fokus pada budaya dan stabilitas.")
        akhir_baik()

# =================== Wikramawardhana ===================

def mulai_wikramawardhana():
    sep()
    print_color("Tahun 1389. Masa perang saudara dan kemunduran...", "93")
    slowprint("Majapahit mulai kehilangan kekuatannya.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Menggalang kekuatan militer dan merebut kembali kekuasaan.", "96")
    print_color("2. Menyerahkan kekuasaan secara damai.", "96")
    print_color("3. Fokus pada ekonomi dan perbaikan internal.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Perang saudara berkecamuk, kekuatan menurun.")
        print("Kerajaan terpecah dan rentan serangan.")
        akhir_buruk("Keadaan semakin memburuk dan Majapahit melemah.")
    elif pilihan1 == "2":
        print("Damai dan stabilisasi dilakukan, tapi kekuasaan melemah.")
        print("Majapahit perlahan-lahan kehilangan pengaruh.")
        akhir_neutral("Kerajaan tetap ada, tapi bukan kekuatan utama.")
    elif pilihan1 == "3":
        print("Perbaikan ekonomi membantu bertahan, tapi kekuasaan terbatas.")
        akhir_neutral("Kekuatan menurun namun tetap bertahan.")
    else:
        print("Pilihan tidak valid, asumsikan '3'.")
        print("Fokus pada ekonomi dan internal.")
        akhir_neutral()

# =================== Suhita ===================

def mulai_suhita():
    sep()
    print_color("Tahun 1429. Kemunduran dan tekanan eksternal...", "93")
    slowprint("Kamu memimpin di masa sulit dan penuh tekanan.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Berusaha merebut kembali kekuasaan.", "96")
    print_color("2. Mengurangi konflik dan melakukan diplomasi.", "96")
    print_color("3. Menjalankan reformasi internal.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Upaya militer gagal, kekuasaan melemah.")
        akhir_buruk("Kerusakan Majapahit makin dekat.")
    elif pilihan1 == "2":
        print("Diplomasi mengurangi tekanan eksternal.")
        print("Kamu memperpanjang usia kerajaan.")
        akhir_neutral("Majapahit bertahan tapi melemah.")
    elif pilihan1 == "3":
        print("Reformasi internal memperbaiki ekonomi dan stabilitas.")
        print("Masa sulit perlahan berlalu.")
        akhir_baik("Majapahit bertahan di masa sulit.")
    else:
        print("Pilihan tidak valid, asumsikan '2'.")
        print("Fokus pada diplomasi dan stabilisasi.")
        akhir_neutral()

# =================== Kertawijaya ===================

def mulai_kertawijaya():
    sep()
    print_color("Tahun 1447. Upaya memperkuat kembali...", "93")
    slowprint("Kekuatan militer dan ekonomi mulai membaik.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Fokus pada pertahanan dan stabilisasi.", "96")
    print_color("2. Melanjutkan ekspansi dan kekuasaan.", "96")
    print_color("3. Menjalin hubungan dagang dan diplomasi.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Pertahanan kuat, kerajaan stabil.")
        akhir_baik("Majapahit bertahan di masa sulit.")
    elif pilihan1 == "2":
        print("Ekspansi berisiko, kemungkinan konflik baru.")
        print("Kerajaan menjadi rentan.")
        akhir_neutral("Kekuasaan tetap, tapi risiko tinggi.")
    elif pilihan1 == "3":
        print("Hubungan dagang memperkuat ekonomi.")
        print("Majapahit tetap kokoh.")
        akhir_baik("Kekuatan ekonomi dan diplomasi berjalan seiring.")
    else:
        print("Pilihan tidak valid, asumsikan '1'.")
        print("Fokus pada pertahanan dan stabilisasi.")
        akhir_baik()

# =================== Rajasawardhana ===================

def mulai_rajasawardhana():
    sep()
    print_color("Tahun 1451. Menghadapi pemberontakan internal...", "93")
    slowprint("Kamu harus menyatukan kembali kerajaan yang retak.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Menggunakan kekerasan untuk menumpas pemberontakan.", "96")
    print_color("2. Memberikan amnesti dan membangun dialog.", "96")
    print_color("3. Mengalihkan perhatian ke proyek pembangunan.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Kekerasan menumpuk kebencian, tapi mengamankan kekuasaan.")
        akhir_buruk("Kerusakan internal dan eksternal.")
    elif pilihan1 == "2":
        print("Dialog dan rekonsiliasi memperbaiki hubungan.")
        print("Kekuasaan stabil dan rakyat puas.")
        akhir_baik("Majapahit kembali kokoh.")
    elif pilihan1 == "3":
        print("Proyek pembangunan memperkuat kekuasaan.")
        print("Namun, masalah internal tetap ada.")
        akhir_neutral("Kerajaan bertahan, tapi rapuh.")
    else:
        print("Pilihan tidak valid, asumsikan '2'.")
        print("Dialog dan rekonsiliasi.")
        akhir_baik()

# =================== Purwawisesa ===================

def mulai_purwawisesa():
    sep()
    print_color("Tahun 1456. Upaya memperbaiki ekonomi...", "93")
    slowprint("Kamu fokus pada reformasi ekonomi dan keadilan.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Meningkatkan produksi dan perdagangan.", "96")
    print_color("2. Memperketat pengumpulan pajak.", "96")
    print_color("3. Menggalang aliansi dagang.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Perdagangan meningkat, ekonomi membaik.")
        akhir_baik("Majapahit kembali makmur.")
    elif pilihan1 == "2":
        print("Pajak tinggi menekan rakyat dan pengusaha.")
        print("Ekonomi melemah, rakyat resah.")
        akhir_buruk("Kegagalan ekonomi dan kerusuhan.")
    elif pilihan1 == "3":
        print("Aliansi dagang memperluas kekuasaan.")
        print("Ekonomi bertumbuh dan stabil.")
        akhir_baik("Majapahit makmur dan kuat.")
    else:
        print("Pilihan tidak valid, asumsikan '1'.")
        print("Fokus pada produksi dan perdagangan.")
        akhir_baik()

# =================== Bhre Pandansalas ===================

def mulai_bhre_pandansalas():
    sep()
    print_color("Tahun 1466. Raja lemah dan kekuasaan menurun...", "93")
    slowprint("Majapahit mulai kehilangan kendali.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Melakukan reformasi besar-besaran.", "96")
    print_color("2. Mengurangi kekuasaan raja dan memberi kekuasaan pada pejabat.", "96")
    print_color("3. Menghadapi ancaman eksternal dengan kekuatan militer.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Reformasi memperkuat stabilitas.")
        print("Namun, tidak cukup untuk mencegah kejatuhan.")
        akhir_neutral("Kerajaan melemah perlahan.")
    elif pilihan1 == "2":
        print("Pejabat berkuasa, kekuasaan raja melemah.")
        print("Kerajaan tidak terkendali.")
        akhir_buruk("Keruntuhan semakin dekat.")
    elif pilihan1 == "3":
        print("Militer diperkuat, tapi ekonomi tetap buruk.")
        print("Majapahit tetap bertahan, tapi sangat lemah.")
        akhir_buruk("Kerajaan hampir runtuh.")
    else:
        print("Pilihan tidak valid, asumsikan '2'.")
        print("Kekuasaan pejabat meningkat.")
        akhir_buruk()

# =================== Bhre Kertabhumi ===================

def mulai_bhre_kertabhumi():
    sep()
    print_color("Tahun 1468. Cerdas tapi lambat beradaptasi...", "93")
    slowprint("Kamu berusaha menjaga kestabilan dan pengaruh.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Perkuat militer dan pertahanan.", "96")
    print_color("2. Fokus pada hubungan diplomatik dan ekonomi.", "96")
    print_color("3. Melakukan reformasi internal.", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Militer diperkuat, ancaman berkurang.")
        akhir_baik("Kerajaan bertahan dan stabil.")
    elif pilihan1 == "2":
        print("Hubungan dagang dan diplomasi memperkuat posisi.")
        print("Majapahit tetap kuat di tengah tekanan.")
        akhir_baik("Kekuasaan tetap terjaga.")
    elif pilihan1 == "3":
        print("Reformasi internal memperbaiki ekonomi.")
        print("Kerajaan tetap bertahan di masa sulit.")
        akhir_baik("Majapahit tetap kokoh.")
    else:
        print("Pilihan tidak valid, asumsikan '1'.")
        print("Fokus pada pertahanan.")
        akhir_baik()

# =================== Girindrawardhana ===================

def mulai_girindrawardhana():
    sep()
    print_color("Tahun 1478. Naik tahta lewat kudeta...", "93")
    slowprint("Kekacauan dan kekerasan menyelimuti kerajaan.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Memerintah dengan kekerasan dan intimidasi.", "96")
    print_color("2. Mencari perdamaian dan stabilitas.", "96")
    print_color("3. Melakukan reformasi besar.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Kekerasan menegaskan kekuasaan, tapi memperkeruh suasana.")
        print("Keruntuhan semakin dekat.")
        akhir_buruk("Kerusakan internal dan eksternal.")
    elif pilihan1 == "2":
        print("Perdamaian sementara, tapi stabilitas rapuh.")
        print("Kerajaan tetap ada, tapi lemah.")
        akhir_neutral("Kerajaan bertahan di masa sulit.")
    elif pilihan1 == "3":
        print("Reformasi membantu stabilisasi.")
        print("Kekuatan kerajaan kembali pulih.")
        akhir_baik("Majapahit kembali kokoh.")
    else:
        print("Pilihan tidak valid, asumsikan '2'.")
        print("Fokus pada perdamaian dan stabilisasi.")
        akhir_neutral()

# =================== Patih Udara ===================

def mulai_patih_udara():
    sep()
    print_color("Tahun 1489. Raja terakhir Majapahit...", "93")
    slowprint("Kekuasaan mulai goyah dan ancaman datang dari berbagai pihak.", 0.07)
    sep()
    print_color("PILIH KEPUTUSAN:\n", "93")
    print_color("1. Berperang mempertahankan kekuasaan.", "96")
    print_color("2. Menyerah dan melepas kekuasaan.", "96")
    print_color("3. Berusaha berdamai dan memperkuat diplomasi.\n", "96")
    pilihan1 = get_input("Pilihanmu: ")
    if pilihan1 == "1":
        print("Perang berkepanjangan, kekuasaan hilang.")
        akhir_buruk("Keruntuhan dan kekalahan total.")
    elif pilihan1 == "2":
        print("Kamu menyerah dan kerajaan runtuh.")
        akhir_buruk("Majapahit berakhir.")
    elif pilihan1 == "3":
        print("Diplomasi dan perdamaian, meski kerajaan berkurang.")
        print("Majapahit bertahan sebagai keraton kecil.")
        akhir_neutral("Majapahit tetap ada, tapi lemah.")
    else:
        print("Pilihan tidak valid, asumsikan '3'.")
        print("Fokus pada diplomasi dan perdamaian.")
        akhir_neutral()

# =================== ENDINGS ===================

def akhir_baik(pesan):
    print_color(pesan, "92")
    sep()
    print_color("✨ Sejarah baru terbentuk berkat keputusanmu!", "92")
    sep()

def akhir_neutral(pesan="Kerajaan bertahan, tapi tidak lagi seperti dulu..."):
    print_color(pesan, "94")
    sep()
    print_color("🔵 Masa depan kerajaan masih bergantung padamu...", "94")
    sep()

def akhir_buruk(pesan="Kerajaan runtuh dan hilang dari sejarah..."):
    print_color(pesan, "91")
    sep()
    print_color("🔴 Masa kelam menantimu...", "91")
    sep()

# =================== MAIN ===================

def main():
    opening()
    pilih_raja()
    print("\n\n--- GAME BERAKHIR ---\n")
    print_color("Terima kasih telah bermain!", "95")
    print_color("Ingin bermain lagi? (y/n)", "92")
    lagi = input(">>> ")
    if lagi.lower() == 'y':
        main()
    else:
        print_color("Sampai jumpa lagi!", "95")

if __name__ == "__main__":
    main()