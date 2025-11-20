import os
import time
import json
import random
from typing import Dict, Any, Optional

# -------------------------
# ANSI color constants (untuk terminal yang mendukung)
# -------------------------
MERAH = '\033[91m'
HIJAU = '\033[92m'
KUNING = '\033[93m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'

# -------------------------
# Utility kecil untuk output berwarna dan estetika
# -------------------------
def color(text: str, code: str) -> str:
    return f"{code}{text}{RESET}"

def sep(char_count: int = 60) -> None:
    print(f"{CYAN}{'_' * char_count}{RESET}")

def slowprint(text: str, delay: float = 0.08) -> None:
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()

# -------------------------
# Save / Load (JSON)
# -------------------------
SAVE_FILE = "save_majapahit.json"

# State global aktif
current_gamestate: Dict[str, Any] = {}
current_raja: Optional[str] = None  # mis: "raden", "jayanegara", dst

def safe_get(gs: Dict[str, Any], key: str, default):
    return gs.get(key, default)

def save_game() -> None:
    global current_gamestate, current_raja
    if not current_gamestate or not current_raja:
        print(color("Tidak ada game yang aktif untuk disimpan.", MERAH))
        return
    try:
        save_obj = {
            "raja": current_raja,
            "state": current_gamestate
        }
        with open(SAVE_FILE, 'w', encoding='utf-8') as f:
            json.dump(save_obj, f, ensure_ascii=False, indent=2)
        print(color("Game berhasil disimpan.", HIJAU))
    except Exception as e:
        print(color(f"Gagal menyimpan game: {e}", MERAH))


def back_to_main_menu():
    sep()
    print(color("Apakah kamu ingin menyimpan game sebelum kembali ke menu utama?", KUNING))
    print("1. Simpan dan kembali ke menu utama")
    print("2. Kembali ke menu utama tanpa menyimpan")
    print("3. Batal dan kembali ke permainan")

    pilihan = ambil_input("> ")

    if pilihan == "1":
        save_game()
        print(color("Kembali ke menu utama...", CYAN))
        time.sleep(1)
        main_menu()  # pastikan fungsi main_menu() ada di kode utama
    elif pilihan == "2":
        print(color("Kembali ke menu utama tanpa menyimpan...", CYAN))
        time.sleep(1)
        main_menu()
    elif pilihan == "3":
        print(color("Kembali ke permainan...", CYAN))
        time.sleep(1)
    else:
        print(color("Pilihan tidak valid.", MERAH))
        back_to_main_menu()

def load_game() -> Optional[Dict[str, Any]]:
    global current_gamestate, current_raja
    if not os.path.exists(SAVE_FILE):
        print(color("File save tidak ditemukan.", KUNING))
        return None
    try:
        with open(SAVE_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        loaded_raja = data.get("raja")
        loaded_state = data.get("state", {})

        # Map saved id to a default factory so missing keys are filled.
        factory_map = {
            "raden": raden_wijaya,
            "jayanegara": mulai_jayanegara,
            "tribhuwana": mulai_tribhuwana,
            "hayam": mulai_hayam_wuruk,
            "wikramawardhana": mulai_wikramawardhana,
            "suhita": mulai_suhita,
            "kertawijaya": mulai_kertawijaya,
            "rajasawardhana": mulai_rajasawardhana,
            "purwawisesa": mulai_purwawisesa,
            "pandansalas": mulai_pandansalas,
            "kertabhumi": mulai_kertabhumi,
            "girindrawardhana": mulai_girindrawardhana,
            "udara": mulai_udara
        }
        

        factory = factory_map.get(loaded_raja, raden_wijaya)
        default_state = factory()
        # overlay loaded values safely
        default_state.update(loaded_state)
        current_raja = loaded_raja or "raden"
        current_gamestate = default_state

        print(color(f"Game berhasil dimuat. Raja: {current_raja}", HIJAU))
        return current_gamestate
    except Exception as e:
        print(color(f"Gagal memuat save: {e}", MERAH))
        return None
            
# -------------------------
# Basic utilities (I/O & screen)
# -------------------------
def clear_screen() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')

def jeda(sekon: float = 0.8) -> None:
    time.sleep(sekon)

def ambil_input(prompt: str) -> str:
    try:
        return input(prompt).lower().strip()
    except EOFError:
        return ''

# -------------------------
# Tampilkan status pemain (pakai current_gamestate)
# -------------------------
def tampilkan_status() -> None:
    clear_screen()
    gs = current_gamestate
    if not gs:
        print(color("Belum ada game state aktif.", MERAH))
        return

    hp = safe_get(gs, 'hp', 0)
    maks_hp = safe_get(gs, 'maks_hp', 100)
    ekonomi = safe_get(gs, 'ekonomi', 0)
    militer = safe_get(gs, 'militer', 0)
    stabilisasi = safe_get(gs, 'stabilisasi', 0)
    diplomasi = safe_get(gs, 'diplomasi', 0)
    moral = safe_get(gs, 'moral', 0)
    lokasi = safe_get(gs, 'lokasi', 'Unknown')

    if hp <= 0:
        hp_color = MERAH
    elif hp < maks_hp * 0.08:
        hp_color = MERAH
    elif hp < maks_hp * 0.50:
        hp_color = KUNING
    else:
        hp_color = HIJAU

    print(f"{BOLD}{'=' * 60}{RESET}")
    print(f"{CYAN}  LOKASI: {lokasi.upper():<40}{RESET}")
    print(f"{BOLD}{'=' * 60}{RESET}")
    print(f"| {BOLD}NAMA:{RESET} {gs.get('nama','-'):<20} | {BOLD}HP:{RESET} {hp_color}{hp}/{maks_hp}{RESET}")
    print(f"| {BOLD}EKONOMI:{RESET} {ekonomi:<4} | {BOLD}MILITER:{RESET} {militer:<4} "
          f"| {BOLD}STABILISASI:{RESET} {stabilisasi:<4}")
    print(f"| {BOLD}DIPLOMASI:{RESET} {diplomasi:<4} | {BOLD}MORAL:{RESET} {moral:<4} |")
    print(f"{BOLD}{'=' * 60}{RESET}\n")

# -------------------------
# Helper stat modification (pakai current_gamestate)
# -------------------------
def add_stat(name: str, delta: int) -> None:
    if name in current_gamestate and isinstance(current_gamestate[name], (int, float)):
        current_gamestate[name] += delta
    else:
        # create stat if missing
        current_gamestate[name] = delta

# -------------------------
# STATS FACTORY UNTUK SETIAP RAJA
# -------------------------
def raden_wijaya() -> Dict[str, Any]:
    return {
        'nama': "Raden Wijaya",
        'hp': 100,
        'maks_hp': 100,
        'ekonomi': 50,
        'militer': 50,
        'stabilisasi': 50,
        'diplomasi': 40,
        'moral': 50,
        'lokasi': 'Majapahit',
        'loyalitas': 60,
        'status_musuh': {
            'mongol': 60,
            'jayakatwang': 80
        }
    }

def mulai_jayanegara() -> Dict[str, Any]:
    return {
        'nama': "Jayanegara",
        'hp': 100,
        'maks_hp': 100,
        'ekonomi': 80,
        'militer': 70,
        'stabilisasi': 60,
        'diplomasi': 70,
        'moral': 80,
        'lokasi': 'Kedaton',
        'loyalitas': 50,
        'status_musuh': {
            'rakyat': 0,
        }
    }

def mulai_tribhuwana() -> Dict[str, Any]:
    return {
        'nama': "Tribhuwana Wijayatunggadewi",
        'hp': 100,
        'maks_hp': 100,
        'ekonomi': 90,
        'militer': 70,
        'stabilisasi': 60,
        'diplomasi': 70,
        'moral': 80,
        'lokasi': '',
        'loyalitas': 70,
        'status_musuh': {
            'rakyat': 0,
        }
    }

def mulai_hayam_wuruk() -> Dict[str, Any]:
    return {
        'nama': "Hayam Wuruk",
        'hp': 100,
        'maks_hp': 100,
        'ekonomi': 95,
        'militer': 90,
        'stabilisasi': 95,
        'diplomasi': 88,
        'moral': 90,
        'lokasi': '',
        'loyalitas': 90,
        'status_musuh': {
            'pemberontak': 60,
        },
    }

def mulai_wikramawardhana() -> Dict[str, Any]:
    return {
        'nama': "Wikramawardhana",
        'hp': 100,
        'maks_hp': 100,
        'ekonomi': 80,            # Masa perang saudara memengaruhi ekonomi
        'militer': 85,            # Menghadapi Perang Paregreg
        'stabilisasi': 60,        # Stabilitas kerajaan menurun
        'diplomasi': 75,          # diplomasi rumit antar faksi internal
        'moral': 70,              # moral kerajaan goyah
        'lokasi': '',
        'loyalitas': 65,          # Banyak bangsawan terbagi faksi
        'status_musuh': {
            'pemberontak': 80,    # Faksi Bhre Wirabhumi sangat kuat
            'luar': 40,           # Ancaman luar lebih kecil dibanding konflik internal
            'internal': 85        # Perang saudara (Paregreg)
    }
}

def mulai_suhita() -> Dict[str,Any]:
    return {
    'nama': "Suhita",
    'hp': 100,
    'maks_hp': 100,
    'ekonomi': 85,            # Pemerintahan stabil pasca-Paregreg
    'militer': 78,            # militer cukup kuat tetapi belum pulih total
    'stabilisasi': 88,        # Stabilitas meningkat di bawah kepemimpinan Suhita
    'diplomasi': 90,          # diplomasi Suhita terkenal damai & efektif
    'moral': 92,              # Pemerintahan yang lebih lembut, rakyat menyukai
    'lokasi': '',
    'loyalitas': 82,          # Banyak faksi bersatu kembali
    'status_musuh': {
        'pemberontak': 40,    # Faksi internal mereda setelah konflik besar
        'luar': 55,           # Ancaman tetangga tetap ada tetapi terkendali
        'internal': 30        # Lebih damai dibanding era Wikramawardhana
    }
}

def mulai_kertawijaya() -> Dict[str,Any]:
    return {
    'nama': "Kertawijaya (Bhre Kahuripan)",
    'hp': 100,
    'maks_hp': 100,

    # Keadaan Majapahit pasca-Suhita relatif damai, tapi mulai melemah secara struktural.
    'ekonomi': 78,          # ekonomi mulai turun karena runtuhnya pengaruh Hayam Wuruk
    'militer': 75,          # militer cukup kuat tapi tidak ekspansif
    'stabilisasi': 80,      # cukup stabil, namun banyak daerah mulai merdeka
    'diplomasi': 82,        # terkenal sebagai raja damai, diplomasi cukup baik
    'moral': 85,            # rakyat masih percaya pada dinasti, belum masa kekacauan
    'lokasi': '',
    'loyalitas': 78,        # bangsawan terbagi dan mulai melemahkan pusat
    'status_musuh': {
        'pemberontak': 45,     # pemberontakan lokal mulai muncul (mis. daerah ujung kekuasaan)
        'luar': 50,            # kerajaan luar mulai kuat seperti Demak awal & Blambangan
        'internal': 55         # konflik keluarga istana meningkat (cikal bakal perang saudara di masa Bhre Kertabhumi)
    }
} 

def mulai_rajasawardhana() -> Dict[str, Any]:
    return {
        'nama': "Rajasawardhana",
    'hp': 100,
    'maks_hp': 100,

    # Era mulai memasuki waktu keruntuhan yang lebih terlihat.
    'ekonomi': 70,
    'militer': 68,
    'stabilisasi': 60,
    'diplomasi': 75,
    'moral': 72,
    'lokasi': '',
    'loyalitas': 60,   # Kerajaan-kerajaan vasal semakin berani memisahkan diri
    'status_musuh': {
        'pemberontak': 65,     # banyak daerah mulai melepaskan diri
        'luar': 70,            # kerajaan pesisir Islam makin kuat — terutama Tuban, Gresik, Demak awal
        'internal': 75         # konflik keluarga istana memburuk (faksi Kahuripan, Daha, Tumapel)
    }
}
    

def mulai_purwawisesa() -> Dict[str, Any]:
    return {
    'nama': "Purwawisesa",
    'hp': 100,
    'maks_hp': 100,

    # Era ini ekonomi Majapahit sudah melemah drastis.
    'ekonomi': 60,             # pelabuhan pesisir semakin mandiri
    'militer': 62,             # banyak pasukan daerah tidak lagi setia
    'stabilisasi': 55,         # konflik dinasti meningkat
    'diplomasi': 70,           # diplomasi masih ada, tapi pengaruh kecil
    'moral': 65,               # rakyat kehilangan harapan pada pusat kerajaan
    'lokasi': '',
    'loyalitas': 55,           # kadipaten semakin sering memisahkan diri
    'status_musuh': {
        'pemberontak': 72,     # pemberontakan daerah meningkat
        'luar': 78,            # kerajaan Islam pesisir semakin dominan
        'internal': 80         # konflik keluarga istana makin menjadi-jadi
    }
}

def mulai_pandansalas() -> Dict[str, Any]:
    return {
    'nama': "Bhre Pandansalas (Wijayaparakramawardhana)",
    'hp': 100,
    'maks_hp': 100,
    'ekonomi': 45,            # Pelabuhan pesisir sepenuhnya independen
    'militer': 50,            # Kekuatan militer pusat runtuh
    'stabilisasi': 40,        # Dua pusat kekuasaan saling bersaing
    'diplomasi': 55,          # diplomasi hanya formal, tanpa pengaruh nyata
    'moral': 50,              # Rakyat sudah tidak percaya pada istana
    'lokasi': '',
    'loyalitas': 35,          # Banyak daerah tidak lagi mengakui kekuasaan raja
    'status_musuh': {
        'pemberontak': 85,    # Banyak faksi dan kadipaten jalan sendiri
        'luar': 90,           # Islam pesisir, Demak, Blambangan mulai naik
        'internal': 95        # Kedaton vs Daha menjadi perang saudara besar
    }
}

def mulai_kertabhumi() -> Dict[str, Any]:
    return {
    'nama': "Bhre Kertabhumi (Brawijaya V)",
    'hp': 100,
    'maks_hp': 100,
    'ekonomi': 60,           # Pesisir makmur tapi pusat kehilangan kontrol
    'militer': 70,           # Masih cukup kuat, tetapi terbagi dua kubu
    'stabilisasi': 55,       # Perang Paregreg menghancurkan stabilitas
    'diplomasi': 80,         # Hubungan internasional (terutama Ming) sangat kuat
    'moral': 65,             # Rakyat masih hormat, namun takut perang saudara
    'lokasi': '',
    'loyalitas': 50,         # Banyak pejabat mendua: antara Kertabhumi atau Daha
    'status_musuh': {
        'pemberontak': 70,   # Banyak adipati pesisir mulai independen
        'luar': 60,          # Blambangan, Bali tidak sepenuhnya tunduk
        'internal': 90       # PERANG PAREGREG: konflik saudara paling mematikan
    }
}

def mulai_girindrawardhana() -> Dict[str, Any]:
    return {
    'nama': "Girindrawardhana (Brawijaya VI)",
    'hp': 100,
    'maks_hp': 100,
    'ekonomi': 45,        # wilayah dagang pesisir sudah dikuasai Demak
    'militer': 65,        # masih kompeten, tapi kalah jumlah & teknologi dengan armada pesisir
    'stabilisasi': 40,    # kerajaan baru saja melalui perang saudara panjang
    'diplomasi': 50,      # hubungan luar negeri runtuh
    'moral': 55,          # rakyat lelah perang dan kehilangan harapan
    'lokasi': '',
    'loyalitas': 55,      # hanya para bangsawan Daha yang masih setia
    'status_musuh': {
        'pemberontak': 75,   # Adipati pesisir menolak tunduk lagi
        'luar': 85,          # Demak mulai berekspansi, ancaman besar
        'internal': 60       # Sisa loyalis Kertabhumi masih ada
    }
}

def mulai_udara() -> Dict[str, Any]:
    return {
    'nama': "Patih Udara (Penguasa Terakhir Majapahit)",
    'hp': 100,
    'maks_hp': 100,
    'ekonomi': 25,        # hampir semua pelabuhan & pajak diambil Demak
    'militer': 35,        # hanya sisa prajurit istana & veteran tua
    'stabilisasi': 20,    # keraton rapuh, pemberontakan lokal di mana-mana
    'diplomasi': 15,      # hampir tidak ada kerajaan yang mengakui Majapahit
    'moral': 30,          # rakyat panik, banyak mengungsi ke wilayah lain
    'lokasi': '',
    'loyalitas': 25,      # bangsawan tersisa hanya beberapa yang loyal
    'status_musuh': {
        'pemberontak': 60,   # daerah-daerah menolak setoran upeti
        'luar': 95,          # Demak mengkonsolidasikan kekuatan, ancaman mematikan
        'internal': 70       # konflik internal istana & perebutan legitimasi
    }
}

# -------------------------
# Opening scene global (judul)
# -------------------------
def opening_scene_global() -> None:
    clear_screen()
    sep()
    print(color("                 LEGACY OF MAJAPAHIT", CYAN))
    print(color("        PENULISAN ULANG SEJARAH ADA DI TANGANMU", KUNING))
    sep()
    slowprint("Kerajaan-kerajaan runtuh, dinasti berganti, namun namamu bisa kekal dalam sejarah...", 0.08)
    slowprint("Angin membawa kabar tentang sebuah negeri besar...", 0.08)
    slowprint("Majapahit berdiri megah.", 0.08)
    slowprint("")
    slowprint("Namun kemakmuran bukanlah janji… melainkan pilihan.", 0.08)
    slowprint("")
    slowprint("Ketika masa berubah,", 0.08)
    slowprint("para raja bangkit satu per satu—", 0.08)
    slowprint("mewariskan kejayaan, peperangan, intrik,", 0.08)
    slowprint("dan keputusan yang mengguncang Nusantara.", 0.08)
    slowprint("")
    slowprint("Kini, sejarah ada di tanganmu.", 0.08)
    slowprint("Menentukan arah: Makmur atau Runtuh?", 0.08)
    sep()
    jeda(0.08)

# -------------------------
# MENU UTAMA (bareng dengan save/load)
# -------------------------
def main_menu() -> None:
    global current_gamestate, current_raja
    while True:
        clear_screen()
        print("Menu:")
        print("1. Mulai permainan baru")
        print("2. Muat permainan (jika ada)")
        print("3. Keluar")
        pilih = ambil_input("> ")
        if pilih == '1':
            current_gamestate = {}
            current_raja = None
            slowprint("Memulai permainan baru...", 0.01)
            jeda(0.1)
            pilih_raja()
            return
        elif pilih == '2':
            loaded = load_game()
            if loaded:
                jeda(0.2)
                # route to appropriate scene
                if current_raja == "raden":
                    scene_recap_raden_after_load()
                else:
                    # simple: go to choisefor other rulers
                    slowprint("Raja dimuat — lanjut ke jalur yang sesuai.", 0.01)
                    pilih_raja()
                return
            else:
                jeda(0.5)
                continue
        elif pilih == '3':
            print(color("Keluar. Terima kasih!", CYAN))
            return
        else:
            print(color("Input tidak valid. Pilih 1 / 2 / 3.", KUNING))

# -------------------------
# PILIH RAJA
# -------------------------
def pilih_raja():
    global current_gamestate, current_raja

    slowprint("Pilih Raja untuk memulai permainan:", 0.08)

    raja_list = { 
        "1": {
            "nomor": "1.",
            "id": "raden",
            "nama": "Raden Wijaya (1293–1309 M)",
            "desc": "Pendiri Majapahit, ahli strategi dan diplomasi.",
            "benefit": "DIPLOMASI +10%, MILITER +15%",
            "minus": "Loyalitas pejabat rendah",
            "stats": "EKONOMI 50 | MILITER 50 | STABILISASI 50 | DIPLOMASI 40 | MORAL 50 |",
            "krisis": "Kekacauan pasca Singasari, dan ancaman Mongol.",
            "opening": "Kamu memulai di tengah kehancuran Singasari."
        }, 
        

        "2": {
            "nomor": "2.",
            "id": "jayanegara",
            "nama": "Jayanegara (1309–1328 M)",
            "desc": "Raja muda yang menghadapi banyak pemberontakan internal.",
            "benefit": "STABILISASI +10%, MORAL +10%",
            "minus": "Tidak mendapat kepercayaan rakyat",
            "stats": "EKONOMI 80 | MILITER 70 | STABILISASI 60 | DIPLOMASI 70 | MORAL 80 |",
            "krisis": "Banyak pemberontakan internal.",
            "opening": "Pengkhianatan mengintai di setiap sudut istana."
        },

        "3": {
            "nomor": "3.",
            "id": "tribhuwana",
            "nama": "Tribhuwana Wijayatunggadewi (1328–1350 M)",
            "desc": "Ratu yang memperluas wilayah Majapahit secara signifikan.",
            "benefit": "STABILISASI +10%, MORAL +10%",
            "minus": "Resiko pemberontakan meningkat",
            "stats": "EKONOMI 90 | MILITER 70 | STABILISASI 60 | DIPLOMASI 70 | MORAL 80 |",
            "krisis": "Ekspansi wilayah dan konsolidasi kekuasaan.",
            "opening": "Kamu memimpin ekspansi besar Majapahit."
        },
        "4": {
            "nomor": "4.",
            "id": "hayam",
            "nama": "Hayam Wuruk (1350-1389 M)",
            "desc": "Puncak kejayaan Majapahit, memperluas wilayah dan budaya.",
            "benefit": "STABILISASI +10%, MORAL +10%",
            "minus": "Resiko pemberontakan meningkat",
            "stats": "EKONOMI 95 | MILITER 90 | STABILISASI 95 | DIPLOMASI 88 | MORAL 90 |",
            "krisis": "Ekspansi wilayah dan konsolidasi kekuasaan.",
            "opening": "Kamu memimpin ekspansi besar Majapahit."
        },
        "5": {
            "nomor": "5.",
            "id": "wikramawardhana",
            "nama": "Wikramawardhana (1389-1429 M)",
            "desc": "Menghadapi konflik internal keluarga kerajaan; mempertahankan Majapahit pasca kematian Hayam Wuruk.",
            "benefit": "MILITER +25%, STABILISASI +10%",
            "minus": "EKONOMI -30%, Kesejahteraan rakyat turun drastis.",
            "stats": "EKONOMI 80 | MILITER 85 | STABILISASI 60 | DIPLOMASI 75 | MORAL 70 |",
            "krisis": "Perang Paregreg.",
            "opening": "Majapahit mulai melemah, perang saudara pecah."

        },
        "6": {
            "nomor": "6.",
            "id": "suhita",
            "nama": "Suhita (1429–1447 M)",
            "desc": "Ratu yang memimpin dengan diplomasi dan administrasi, menjaga kedamaian istana.",
            "benefit": "DIPLOMASI +15%, MORAL +10%",
            "minus": "MILITER -20%, Kekuatan menurun.",
            "stats": "EKONOMI 85 | MILITER 78 | STABILISASI 88 | DIPLOMASI 90 | MORAL 92 |",
            "krisis": "Tekanan dari kerajaan tetangga.",
            "opening": "Kamu memimpin di masa serba sulit."
        },

        "7": {
            "nomor": "7.",
            "id": "kertawijaya",
            "nama": "Kertawijaya (1447–1451 M)",
            "desc": "Berusaha memperkuat kembali Majapahit.",
            "benefit": "MILITER +20%, STABILISASI +15%",
            "minus": "DIPLOMASI -15%, hubungan memburuk.",
            "stats": "EKONOMI 78 | MILITER 75 | STABILISASI 80 | DIPLOMASI 82 | MORAL 85 |",
            "krisis": "Tekanan eksternal meningkat.",
            "opening": "Kamu memperkuat Militer untuk bertahan."
        },

        "8": {
            "nomor": "8.",
            "id": "rajasawardhana",
            "nama": "Rajasawardhana (1451–1453 M)",
            "desc": "Menghadapi pemberontakan internal.",
            "benefit": "STABILISASI +20%, MORAL +15%",
            "minus": "EKONOMI -20%, konflik internal.",
            "stats": "EKONOMI 70 | MILITER 68 | STABILISASI 60 | DIPLOMASI 75 | MORAL 72 |",
            "krisis": "Pemberontakan internal.",
            "opening": "Istana bergolak dan rakyat resah."
        },

        "9": {
            "nomor": "9.",
            "id": "purwawisesa",
            "nama": "Purwawisesa (1456–1466 M)",
            "desc": "Menjaga warisan politik di tengah perselisihan keluarga.",
            "benefit": "EKONOMI +15%, DIPLOMASI +10%",
            "minus": "Pendapatan kerajaan menurun drastis.",
            "stats": "EKONOMI 60 | MILITER 62 | STABILISASI 55 | DIPLOMASI 70 | MORAL 65 |",
            "krisis": "Ekonomi melemah.",
            "opening": "Padi gagal panen, kas menipis."
        },

        "10": {
            "nomor": "10.",
            "id": "bhre pandansalas",
            "nama": "Bhre Pandansalas (1466–1468 M)",
            "desc": "RMemimpin singkat, menghadapi konflik internal.",
            "benefit": "MILITER +15%, STABILISASI +10%",
            "minus": "EKONOMI -25%, tekanan eksternal.",
            "stats": "EKONOMI 45 | MILITER 50 | STABILISASI 40 | DIPLOMASI 55 | MORAL 50 |",
            "krisis": "Semua indikator menurun perlahan.",
            "opening": "Majapahit kini hanya nama."
        },
        
        "11": {
            "nomor": "11.",
            "id": "bhre kertabhumi",
            "nama": "Bhre Kertabhumi (1468–1478 M)",
            "desc": "Berusaha mempertahankan legitimasi kerajaan.",
            "benefit": "EKONOMI +15%, STABILISASI +15%",
            "minus": "MILITER -20%, kekuatan melemah.",
            "stats": "EKONOMI 60 | MILITER 70 | STABILISASI 55 | DIPLOMASI 80 | MORAL 65 |",
            "krisis": "Tekanan kerajaan tetangga.",
            "opening": "Musuh-musuh mulai mengepung Majapahit."
        },

        "12": {
            "nomor": "12.",
            "id": "girindrawardhana",
            "nama": "Girindrawardhana (1478–1489 M)",
            "desc": "Memimpin dimasa Kemunduran",
            "benefit": "MILITER +45%",
            "minus": "DIPLOMASI -30%, chaos effect.",
            "stats": "EKONOMI 45 | MILITER 65 | STABILISASI 40 | DIPLOMASI 50 | MORAL 55 |",
            "krisis": "Perang saudara.",
            "opening": "Kamu merebut tahta dengan darah."
        },

        "13": {
            "nomor": "13.",
            "id": "patih udara",
            "nama": "Patih Udara (1489–1527 M)",
            "desc": "Raja terakhir Majapahit.",
            "benefit": "DIPLOMASI +20% (jalur era baru)",
            "minus": "MILITER -15%, tidak bisa mempertahankan wilayah.",
            "stats": "EKONOMI 25 | MILITER 35 | STABILISASI 20 | DIPLOMASI 15 | MORAL 30 |",
            "krisis": "Serangan Kesultanan Demak.",
            "opening": "Kamu adalah perisai terakhir Majapahit."
        }
    }

    for key in sorted(raja_list.keys(), key=int):
        r = raja_list[key]
        print(f"Raja Ke: {r['nomor']}")
        print(f"Nama: {r['nama']}")
        print(f"Deskripsi: {r['desc']}")
        print(f"Benefit: {r['benefit']}")
        print(f"Minus: {r['minus']}")
        print(f"Stats: {r['stats']}")
        print(f"Krisis: {r['krisis']}")
        print(f"Opening: {r['opening']}")
        print("-" * 50)
        # <-- tiny pause before showing the next raja
        time.sleep(3.0)

    for k, v in raja_list.items():
        print(color(f"{k}. {v['nama']} — {v['desc']}", KUNING))
        print(f"   {v['benefit']}")
        print(f"   {v['minus']}")
        print(f"   {v['stats']}\n")
    sep()

    pilihan = ambil_input("Pilih raja: ")
    if pilihan not in raja_list:
        print(color("Pilihan tidak valid, otomatis memilih opsi 1 (Raden Wijaya).", MERAH))
        pilihan = "1"

    r = raja_list[pilihan]
    current_raja = r["id"]

    sep()
    print(color(f"RAJA TERPILIH: {r['nama']}", KUNING))
    sep()
    print(r["desc"])
    sep()
    print(r["opening"])
    jeda(1.0)


    # Set state awal sesuai raja
    if current_raja == "raden":
        current_gamestate.clear()
        current_gamestate.update(raden_wijaya())
        scene_raden_opening()

    elif current_raja == "jayanegara":
        current_gamestate.clear()
        current_gamestate.update(mulai_jayanegara())
        scene_jaya_opening()

    elif current_raja == "tribhuwana":
        current_gamestate.clear()
        current_gamestate.update(mulai_tribhuwana())
        scene_tribhuwana_opening()
    
    elif current_raja == "hayam":
        current_gamestate.clear()
        current_gamestate.update(mulai_hayam_wuruk())
        scene_hayam_opening()

    elif current_raja == "wikramawardhana":
        current_gamestate.clear()
        current_gamestate.update(mulai_wikramawardhana())
        scene_wikra_opening()

    elif current_raja == "suhita":
        current_gamestate.clear()
        current_gamestate.update(mulai_suhita())
        scene_suhita_opening()

    elif current_raja == "kertawijaya":
        current_gamestate.clear()
        current_gamestate.update(mulai_kertawijaya())
        scene_kertawijaya_opening()

    elif current_raja == "rajasawardhana":
        current_gamestate.clear()
        current_gamestate.update(mulai_rajasawardhana())
        scene_rajasawardhana_opening()

    elif current_raja == "purwawisesa":
        current_gamestate.clear()
        current_gamestate.update(mulai_purwawisesa())
        scene_purwawisesa_opening()

    elif current_raja == "bhre pandansalas":
        current_gamestate.clear()
        current_gamestate.update(mulai_pandansalas())
        scene_pandansalas_opening()

    elif current_raja == "bhre kertabhumi":
        current_gamestate.clear()
        current_gamestate.update(mulai_kertabhumi())
        scene_kertabhumi_opening()

    elif current_raja == "girindrawardhana":
        current_gamestate.clear()
        current_gamestate.update(mulai_girindrawardhana())
        scene_girindrawardhana_opening()

    elif current_raja == "patih udara":
        current_gamestate.clear()
        current_gamestate.update(mulai_udara())
        scene_patih_opening()

# =======================================================
# ===============  ARC RADEN WIJAYA  ====================
# =======================================================

def scene_raden_opening() -> None:
    current_gamestate['lokasi'] = 'reruntuhan singasari'
    clear_screen()
    sep()
    print(color("LEGACY OF MAJAPAHIT — Raden Wijaya Arc", CYAN))
    sep()
    slowprint("Angin malam menghembus, membawa desah dari reruntuhan Singasari...", 0.08)
    slowprint("Kepungan, pengkhianatan, dan tentara asing — semuanya menguji batasmu.", 0.08)
    slowprint("")
    slowprint("Kini waktumu memulai langkah pertama: bertahan, membalas, dan membangun.", 0.08)
    sep()
    jeda(0.6)
    scene_hutan_tarik_offer_raden()

def scene_hutan_tarik_offer_raden() -> None:
    current_gamestate['lokasi'] = 'pertemuan aryawiraraja'
    tampilkan_status()
    slowprint("Di bawah pohon besar, seorang tetua menyodorkan garam, beras, dan kata-kata: 'Kami punya Hutan Tarik.'", 0.08)
    slowprint("Arya Wiraraja: 'Sembunyikan diri di sana. Dari sana kau bisa membangun kembali.'", 0.08)
    sep()
    print("Pilihan:")
    print("1. Terima Hutan Tarik — pindah, rekrut loyalis, dan bangun desa.")
    print("2. Tolak — bertahan di pinggiran, coba lawan sekarang.")
    print("3. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Kamu dan pengikutmu pindah ke Hutan Tarik; malam-malam penuh latihan dimulai.", 0.08)
        current_gamestate['hutan_tarik'] = True
        add_stat('militer', +10)
        add_stat('stabilisasi', +5)
        add_stat('moral', +8)
        slowprint("militer +10 | stabilisasi +5 | moral +8")
        jeda(0.6)
        scene_rekrut_desa_raden()
    elif pilih == '2':
        slowprint("Kamu tetap bertahan. Serangan awal dilakukan tetapi dengan risiko besar.", 0.08)
        add_stat('militer', -5)
        add_stat('moral', -5)
        slowprint("militer -5 | moral -5")
        jeda(0.6)
        scene_rekrut_desa_raden()
    elif pilih == '3':
        back_to_main_menu()
    else:
        slowprint("Input tidak jelas — dianggap menerima Hutan Tarik.", 0.08)
        current_gamestate['hutan_tarik'] = True
        add_stat('militer', +10)
        add_stat('moral', +8)
        scene_rekrut_desa_raden()

def scene_rekrut_desa_raden() -> None:
    current_gamestate['lokasi'] = 'hutan tarik' if current_gamestate.get('hutan_tarik') else 'pinggiran'
    tampilkan_status()
    slowprint("Beberapa musim berlalu. Desa kecil terbentuk: pondok sederhana, lumbung kecil, balai untuk rapat.", 0.08)
    sep()
    print("Decision: Fokus pembangunan desa — pilih satu:")
    print("1. Prioritaskan pertanian (irigasi) — +ekonomi & stabilitas")
    print("2. Prioritaskan militer (latihan & persenjataan) — +militer")
    print("3. Jalin hubungan lokal (diplomasi & pernikahan politik) — +diplomasi & moral")
    print("4. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Kamu membangun irigasi dan lumbung. Panen lebih stabil.", 0.08)
        add_stat('ekonomi', +15)
        add_stat('stabilisasi', +10)
        current_gamestate['desa_terbentuk'] = True
        slowprint("ekonomi +15 | stabilisasi +10")
    elif pilih == '2':
        slowprint("Kamu melatih pasukan. Roar latih terdengar di pagi hari.", 0.08)
        add_stat('militer', +18)
        add_stat('moral', +5)
        current_gamestate['desa_terbentuk'] = True
        slowprint("militer +18 | moral +5")
    elif pilih == '3':
        slowprint("Kamu mengikat aliansi lokal lewat pesta dan ikatan keluarga.", 0.08)
        add_stat('diplomasi', +15)
        add_stat('moral', +10)
        add_stat('stabilisasi', +5)
        current_gamestate['desa_terbentuk'] = True
        slowprint("diplomasi +15 | moral +10 | stabilisasi +5")
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Input tidak dipahami — default fokus pertanian.", 0.08)
        add_stat('ekonomi', +10)
        add_stat('stabilisasi', +5)
        current_gamestate['desa_terbentuk'] = True

    jeda(0.8)
    scene_mongol_deal()

def scene_mongol_deal() -> None:
    current_gamestate['lokasi'] = 'pantai_perundingan_mongol'
    tampilkan_status()
    slowprint("Kabar sampai: armada Mongol datang. Mereka menuntut balas Jayakatwang di utara.", 0.08)
    sep()
    print("Pilihan strategi terhadap Mongol:")
    print("1. Bersekutu sementara — gunakan mereka untuk menjatuhkan Jayakatwang (resiko: upeti).")
    print("2. Tipu daya — gunakan Mongol lalu usir mereka (berisiko tapi menguntungkan).")
    print("3. Tolak kerjasama — lawan Jayakatwang sendiri (resiko tinggi).")
    print("4. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Kamu berkompromi: Mongol membantu menggulingkan Jayakatwang.", 0.08)
        add_stat('militer', +12)
        add_stat('diplomasi', +5)
        add_stat('ekonomi', -6)
        slowprint("militer +12 | diplomasi +5 | ekonomi -6")
        jeda(0.6)
        joint_assault_with_mongol()
    elif pilih == '2':
        slowprint("Kamu memilih tipu daya. Rencana rumit dimulai: pura-pura bersekutu, lalu mengkhianati.", 0.08)
        add_stat('diplomasi', +10)
        add_stat('militer', +8)
        score = current_gamestate['diplomasi'] + current_gamestate['militer'] + random.randint(-10, 10)
        if score > 130:
            slowprint("Tipu daya berhasil sempurna: Jayakatwang jatuh, Mongol lengah dan akhirnya dipukul mundur.", 0.08)
            current_gamestate['status_musuh']['mongol'] = max(0, current_gamestate['status_musuh'].get('mongol', 60) - 60)
            add_stat('moral', +15)
            add_stat('ekonomi', +8)
            slowprint("moral +15 | ekonomi +8")
        else:
            slowprint("Tipu daya hampir berhasil, Mongol curiga — meletus pertempuran sengit.", 0.08)
            serang_mongol()
    elif pilih == '3':
        slowprint("Kamu menolak. Menyerang Jayakatwang sendiri adalah jalan berbahaya.", 0.08)
        add_stat('militer', -8)
        add_stat('moral', -10)
        slowprint("militer -8 | moral -10")
        direct_assault_on_jayakatwang()
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Pilihan tidak jelas — dianggap tipu daya.", 0.08)
        add_stat('diplomasi', +6)
        add_stat('militer', +6)
        serang_mongol()
    

    jeda(0.8)
    scene_settlement_and_penobatan()

def joint_assault_with_mongol() -> None:
    slowprint("Pasukan gabungan menyerang benteng Jayakatwang. Pertempuran berlangsung panas.", 0.08)
    if current_gamestate['militer'] >= 60:
        slowprint("Dengan disiplin dan strategi, Jayakatwang berhasil dijatuhkan.", 0.08)
        current_gamestate['status_musuh']['jayakatwang'] = 0
        add_stat('moral', +8)
    else:
        slowprint("Pertempuran berkepanjangan, korban besar, akhirnya Jayakatwang digulingkan.", 0.08)
        current_gamestate['status_musuh']['jayakatwang'] = 0
        add_stat('militer', -6)
        add_stat('moral', -4)

def direct_assault_on_jayakatwang() -> None:
    slowprint("Sebuah keputusan berani — kamu memimpin serangan ke Kadiri sendiri.", 0.08)
    if current_gamestate['militer'] >= 72:
        slowprint("Kemenangan! Jayakatwang jatuh, rakyat bergembira.", 0.08)
        current_gamestate['status_musuh']['jayakatwang'] = 0
        add_stat('moral', +12)
    else:
        slowprint("Pertempuran gagal. Banyak yang gugur dan pasukan melemah.", 0.08)
        add_stat('militer', -18)
        add_stat('moral', -12)

def serang_mongol() -> None:
    current_gamestate['lokasi'] = 'lapangan perang'
    if 'mongol' not in current_gamestate['status_musuh']:
        current_gamestate['status_musuh']['mongol'] = 60

    slowprint("Konfrontasi terbuka melawan pasukan Mongol!", 0.08)
    while current_gamestate['status_musuh']['mongol'] > 0 and current_gamestate['hp'] > 0:
        tampilkan_status()
        print(f"Musuh (Mongol) HP: {current_gamestate['status_musuh']['mongol']}")
        print("Aksi: serang / mundur / kembali")
        aksi = ambil_input("> ")
        if aksi == 'serang':
            damage = max(6, int(current_gamestate['militer'] / 6) + random.randint(8, 18))
            current_gamestate['status_musuh']['mongol'] -= damage
            slowprint(f"Kamu menyerang dan memberikan {damage} damage.")
            if current_gamestate['status_musuh']['mongol'] <= 0:
                slowprint(color("Mongol terpukul mundur — mereka kehilangan dominasi di Jawa!", HIJAU))
                add_stat('moral', +10)
                add_stat('ekonomi', +6)
                break
            balasan = random.randint(6, 14) + max(0, 10 - int(current_gamestate['militer']/10))
            slowprint(color(f"Mongol membalas! Kamu menerima {balasan} damage.", MERAH))
            current_gamestate['hp'] -= balasan
        elif aksi == 'mundur':
            slowprint("Kamu mundur dari pertempuran demi menyelamatkan pasukanmu.")
            current_gamestate['kabur'] = True
            add_stat('moral', -12)
            break
        elif aksi == 'kembali':
            back_to_main_menu()
        else:
            slowprint("Perintah tidak dipahami. Musuh memanfaatkan celah!", 0.08)
            current_gamestate['hp'] -= random.randint(5, 10)

        if current_gamestate['hp'] <= 0:
            slowprint(color("Kesehatanmu turun sampai nol — nyawamu habis di medan perang.", MERAH))
            break

def scene_settlement_and_penobatan() -> None:
    tampilkan_status()
    if current_gamestate['status_musuh'].get('jayakatwang', 1) == 0:
        slowprint("Dengan Jayakatwang tumbang, para pemimpin berkumpul untuk menentukan masa depan.", 0.08)
        sep()
        print("Pilihan penobatan & konsolidasi:")
        print("1. Segera dinobatkan — wujudkan legitimasi dan istana awal.")
        print("2. Tunda penobatan dan konsolidasikan administrasi & ekonomi dulu.")
        print("3. Kembali")

        pilih = ambil_input("> ")
        if pilih == '1':
            slowprint("Upacara penobatan berlangsung. Gelar Raja Majapahit disematkan padamu.", 0.08)
            current_gamestate['pendirian_majapahit'] = True
            add_stat('moral', +18)
            add_stat('diplomasi', +6)
            slowprint("moral +18 | diplomasi +6")
        elif pilih == '2':
            slowprint("Kamu menunda mahkota, fokus pada administrasi dan ekonomi.", 0.08)
            add_stat('ekonomi', +18)
            add_stat('stabilisasi', +12)
            slowprint("ekonomi +18 | stabilisasi +12")
            slowprint("Setelah musim demi musim, rakyat mengangkatmu sebagai raja karena usaha yang nyata.", 0.08)
            current_gamestate['pendirian_majapahit'] = True
            add_stat('moral', +8)
        elif pilih == '3':
            back_to_main_menu()
        else:
            slowprint("Pilihan tidak jelas — penobatan dilakukan secara sederhana.", 0.08)
            current_gamestate['pendirian_majapahit'] = True
            add_stat('moral', +8)
    else:
        slowprint("Jayakatwang masih menjadi ancaman — fokus mempertahankan basis dulu.", 0.08)
        scene_recruit_and_rebuild()

def scene_recruit_and_rebuild() -> None:
    current_gamestate['lokasi'] = 'desa majapahit awal'
    tampilkan_status()
    slowprint("Era konsolidasi: membangun fondasi negara kecil menjadi kerajaan yang stabil.", 0.08)
    sep()
    print("Pilih fokus pembangunan jangka pendek:")
    print("1. Infrastruktur pertanian (irigasi, lumbung) — +ekonomi & stabilitas.")
    print("2. Pembangunan pelabuhan & perdagangan — +ekonomi (investasi awal)")
    print("3. Sistem administrasi (birokrasi) — +stabilitas jangka panjang")
    print("4. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Irigasi dan lumbung besar dibangun; panen menjadi andalan.", 0.08)
        add_stat('ekonomi', +24)
        add_stat('stabilisasi', +15)
        slowprint("ekonomi +24 | stabilisasi +15")
    elif pilih == '2':
        slowprint("Pelabuhan kecil dibangun, jalur dagang lokal terbuka (butuh waktu).", 0.08)
        add_stat('ekonomi', +18)
        add_stat('diplomasi', +10)
        add_stat('ekonomi', -6)
        slowprint("ekonomi +12 | diplomasi +10")
    elif pilih == '3':
        slowprint("Sistem administrasi diterapkan — pungutan lebih efisien; stabilitas meningkat.", 0.08)
        add_stat('stabilisasi', +22)
        add_stat('ekonomi', +8)
        slowprint("stabilisasi +22 | ekonomi +8")
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Input tidak dipahami — default: pembangunan pertanian.", 0.08)
        add_stat('ekonomi', +12)
        add_stat('stabilisasi', +8)

    current_gamestate['desa_terbentuk'] = True
    if not current_gamestate.get('pendirian_majapahit'):
        slowprint("Karena usaha ini, rakyat mengangkatmu menjadi Raja Majapahit secara de facto.", 0.08)
        current_gamestate['pendirian_majapahit'] = True
        add_stat('moral', +8)

    jeda(0.8)
    scene_events_and_outcomes()

def scene_events_and_outcomes() -> None:
    tampilkan_status()
    slowprint("Beberapa tahun berlalu. Masa awal kerajaan diwarnai pembangunan dan tantangan.", 0.08)
    if current_gamestate['ekonomi'] > 90 and current_gamestate['stabilisasi'] > 80:
        slowprint(color("Kejayaan awal: pasar berkembang, armada dagang kecil berlayar ke pulau tetangga.", HIJAU))
        add_stat('moral', +6)
    elif current_gamestate['militer'] > 85:
        slowprint(color("Kekuatan militer menonjol. Tetangga terhitung waspada, tetapi stabilitas internal rapuh.", KUNING))
    elif current_gamestate['stabilisasi'] < 40:
        slowprint(color("Masalah internal: pemberontakan kecil muncul akibat ketidakpuasan.", MERAH))
        add_stat('moral', -6)
    else:
        slowprint(color("Perjuangan kontinyu: pembangunan masih berlangsung namun fondasi mulai kuat.", KUNING))

    sep()
    slowprint("Akhir arc: Ini adalah fondasi — masih banyak kemungkinan jika permainan dilanjutkan.", 0.08)
    sep()
    akhir_ringkasan_raden()
    ending()

def akhir_ringkasan_raden() -> None:
    tampilkan_status()
    slowprint("RINGKASAN PEMERINTAHAN AWAL:", 0.08)
    skor = sum([
        current_gamestate['ekonomi'], current_gamestate['militer'],
        current_gamestate['stabilisasi'], current_gamestate['diplomasi'],
        current_gamestate['moral']
    ])
    slowprint(f"Total indikator (sum): {skor}")
    if skor >= 350:
        slowprint(color("Majapahit berkembang cepat — era kemakmuran menanti.", HIJAU))
    elif skor >= 250:
        slowprint(color("Stabilitas terjaga. Majapahit bertahan dan siap berkembang.", KUNING))
    else:
        slowprint(color("Masih banyak pekerjaan. Tantangan besar menunggu generasi berikutnya.", MERAH))
    sep()

def scene_recap_raden_after_load() -> None:
    tampilkan_status()
    slowprint("Memuat kembali kisah awal Raden Wijaya...", 0.08)
    jeda(0.6)
    # Bisa diarahkan ke tahap lanjutan, untuk sementara ke pembangunan
    scene_recruit_and_rebuild()

def ending():
        sep()
        slowprint("👋 Terima kasih telah memainkan 'Legacy of Majapahit'!")
        slowprint("Semoga kamu menikmati perjalanan sejarah ini.")
        slowprint("Jasamu sebagai Pemimpin Majapahit yang Agung akan selamanya terukir dan diingat.")
        sep()
        print("Apakah kamu ingin mencoba lagi dengan raja atau keputusan berbeda?")
        ulang = input("Ketik 'y' untuk mengulang, atau enter untuk keluar: ")
        if ulang.lower() == 'y':
            pilih_raja()

# =======================================================
# ===============  ARC JAYANEGARA  ======================
# =======================================================

def scene_jaya_opening() -> None:
    current_gamestate['lokasi'] = 'kedaton'
    tampilkan_status()
    slowprint("Tahun 1309. Suasana kedaton berubah muram setelah wafatnya Kertarajasa (Raden Wijaya).", 0.08)
    slowprint("Sebagai putra tertua, kau—Jayanegara—mewarisi tahta Majapahit.", 0.08)
    slowprint("Namun, bayangan ayahmu begitu besar... dan para panglima meragukanmu.", 0.08)
    jeda(0.6)
    scene_ranggalawe()

def scene_ranggalawe() -> None:
    current_gamestate['lokasi'] = 'tuban / tambak beras'
    tampilkan_status()
    slowprint("Pemberontakan pertama meletus! Ranggalawe angkat senjata di Tuban.", 0.08)
    slowprint("Ia menuduhmu tidak layak menggantikan ayahmu dan marah karena jabatan senapati jatuh pada Nambi.", 0.08)
    sep()
    print("Keputusan Jayanegara:")
    print("1. Kirim utusan damai — coba meredakan konflik.")
    print("2. Kirim pasukan — tunjukkan bahwa Majapahit tidak bisa diremehkan.")
    print("3. Diamkan sementara — berharap ia lelah sendiri (berisiko).")
    print("4. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Utusan dikirim... tetapi Ranggalawe menolak mentah-mentah dan mengusir mereka.", 0.08)
        add_stat('diplomasi', +10)
        add_stat('militer', -10)
    elif pilih == '2':
        slowprint("Kau mengirim pasukan. Tuban memanas—pertempuran tak terhindarkan.", 0.08)
        add_stat('militer', +5)
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Pendekatan pasif malah membuat Ranggalawe semakin kuat.", 0.08)
        add_stat('stabilisasi', -10)
        add_stat('militer', -5)

    scene_ranggalawe_battle()

def scene_ranggalawe_battle() -> None:
    slowprint("Pertempuran di tepi sungai Brantas pecah. Ranggalawe adalah prajurit kuat.", 0.08)
    skor = current_gamestate['militer'] + random.randint(-20, 20)

    if skor >= 75:
        slowprint("Pasukanmu berhasil menjatuhkan Ranggalawe. Pemberontakan pertama padam.", 0.08)
        add_stat('moral', +10)
    else:
        slowprint("Ranggalawe berhasil memukul mundur pasukan Majapahit!", 0.08)
        add_stat('militer', -12)
        add_stat('moral', -10)

    scene_sora()

def scene_sora() -> None:
    current_gamestate['lokasi'] = 'kedaton'
    tampilkan_status()
    slowprint("Belum sempat istirahat, pemberontakan kedua muncul.", 0.08)
    slowprint("Sora, panglima setia ayahmu, menuduh Nambi tidak layak menjadi mahapatih.", 0.08)
    sep()
    print("1. Bela Nambi — dukungannya penting untuk administrasi.")
    print("2. Sisi Sora — ia lebih populer di kalangan ksatria.")
    print("3. Coba mediasi keduanya.")
    print("4. kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Kau membela Nambi. Sora murka dan angkat senjata.", 0.08)
        add_stat('diplomasi', -5)
    elif pilih == '2':
        slowprint("Kau memecat Nambi. Para birokrat marah tapi Sora senang.", 0.08)
        add_stat('stabilisasi', -10)
        add_stat('militer', +10)
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Mediasi gagal. Sora menolak mundur dan memilih perang.", 0.08)
        add_stat('moral', -5)

    scene_sora_battle()

def scene_sora_battle() -> None:
    slowprint("Bentrok terjadi di Wening. Sora terkenal cekatan dan berani.", 0.08)
    skor = current_gamestate['militer'] + random.randint(-15, 15)

    if skor >= 80:
        slowprint("Sora gugur. Namun loyalisnya menyimpan dendam.", 0.08)
        add_stat('stabilisasi', -5)
    else:
        slowprint("Sora berhasil lari—ancaman masih menggantung.", 0.08)
        add_stat('stabilisasi', -15)

    scene_nambi()

def scene_nambi() -> None:
    current_gamestate['lokasi'] = 'lumajang'
    tampilkan_status()
    slowprint("Nambi, yang dahulu kau percaya, merasa dikhianati dan angkat senjata.", 0.08)
    sep()
    print("1. Tumpas Nambi dengan kekuatan penuh.")
    print("2. Coba tarik kembali dengan jabatan lebih tinggi.")
    print("3. Biarkan waktu meredakan ketegangan (risiko besar).")
    print("4. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Kau memerintahkan operasi penuh di Lumajang.", 0.08)
        add_stat('militer', +5)
    elif pilih == '2':
        slowprint("Tawaran itu datang terlambat—Nambi tidak percaya lagi.", 0.08)
        add_stat('diplomasi', -10)
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Nambi memanfaatkan waktumu untuk memperkuat pasukan!", 0.08)
        add_stat('militer', -8)

    scene_nambi_battle()

def scene_nambi_battle() -> None:
    slowprint("Pertempuran panjang terjadi. Loyalitas pejabat pusat makin goyah.", 0.08)
    skor = current_gamestate['militer'] + random.randint(-20, 20)

    if skor >= 85:
        slowprint("Nambi tewas. Tetapi Majapahit semakin retak.", 0.08)
        add_stat('stabilisasi', -10)
        add_stat('moral', -5)
    else:
        slowprint("Nambi memenangkan beberapa wilayah! Stabilitas runtuh.", 0.08)
        add_stat('stabilisasi', -20)
        add_stat('moral', -10)

    scene_ra_kuti()

def scene_ra_kuti() -> None:
    current_gamestate['lokasi'] = 'kedaton diserbu'
    tampilkan_status()
    slowprint("Tengah malam. Ra Kuti dan konco-konconya menyerbu kedaton—kudeta!", 0.08)
    slowprint("Kau dipaksa melarikan diri ke Desa Bedander.", 0.08)
    slowprint("Hanya satu orang yang tetap setia: Gajah Mada.", 0.08)
    sep()

    print("1. Percayakan keselamatanmu pada Gajah Mada.")
    print("2. Coba melarikan diri sendiri (sangat berisiko).")
    print("3. Menyamar di antara rakyat.")
    print("4. Kembali")

    pilih = ambil_input("> ")
    if pilih == '1':
        slowprint("Gajah Mada membawa kau keluar lewat jalan rahasia. Loyalitasnya meningkat.", 0.08)
        add_stat('stabilisasi', +10)
        add_stat('militer', +10)
    elif pilih == '2':
        slowprint("Kau hampir tertangkap—Gajah Mada datang tepat waktu menyelamatkanmu.", 0.08)
        add_stat('hp', -20)
        add_stat('militer', +5)
    elif pilih == '4':
        back_to_main_menu()
    else:
        slowprint("Penyamaranmu buruk—Ra Kuti mengirim pemburu. Untung Gajah Mada cekatan.", 0.08)
        add_stat('moral', -5)

    scene_gajah_mada_counter()

def scene_gajah_mada_counter() -> None:
    slowprint("Dari Bedander, Gajah Mada menyusun rencana balasan.", 0.08)
    skor = current_gamestate['militer'] + current_gamestate['stabilisasi'] + random.randint(-20, 20)

    if skor >= 150:
        slowprint("Serangan balik berhasil! Ra Kuti tewas, para pemberontak tercerai-berai.", 0.08)
        add_stat('moral', +15)
        add_stat('diplomasi', +10)
    else:
        slowprint("Pertempuran sengit terjadi, tapi akhirnya Ra Kuti jatuh berkat strategi Gajah Mada.", 0.08)
        add_stat('militer', -10)
        add_stat('moral', +8)

    scene_jayanegara_ending()

def scene_jayanegara_ending() -> None:
    tampilkan_status()
    slowprint("Setelah tahun-tahun penuh pemberontakan, engkau kembali ke kedaton.", 0.08)
    slowprint("Majapahit aman… untuk sementara.", 0.08)

    skor = current_gamestate['stabilisasi'] + current_gamestate['militer'] + current_gamestate['diplomasi']

    if skor >= 220:
        slowprint("Rakyat mulai melihatmu bukan hanya sebagai pewaris, tapi pemimpin sejati.", 0.08)
        slowprint(color("Ending Baik: Jayanegara Bangkit", HIJAU))
    elif skor >= 150:
        slowprint("Kekuasaanmu bertahan, tapi rapuh. Majapahit terselamatkan—untuk sekarang.", 0.08)
        slowprint(color("Ending Netral", KUNING))
    else:
        slowprint("Intrik di dalam istana terus bergerak. Bahaya mengintaimu dari balik tirai.", 0.08)
        slowprint(color("Ending Buruk: Tragedi Jayanegara", MERAH))
    sep()

def scene_recap_jaya_after_load() -> None:
    tampilkan_status()
    slowprint("Memuat kembali babak kelam Jayanegara...", 0.08)
    jeda(0.6)
    # Untuk sekarang langsung ke ending / lanjutan:
    scene_jayanegara_ending()
    ending()

# =======================================================
# ========  ARC THRIBUWANA WIJAYATUNGGADEWI  ============
# =======================================================

# ------------------------------
#         PHASE 1 — OPENING
# ------------------------------

def scene_tribhuwana_opening() -> None:
    current_gamestate['lokasi'] = 'kedaton majapahit'
    clear_screen()
    sep()
    print(color("TRIBHUWANA WIJAYATUNGGADewi — SANG RATU BESI MAJAPAHIT", CYAN))
    sep()
    slowprint("Majapahit berada dalam ketidakstabilan setelah Jayanegara wafat.", 0.08)
    slowprint("Para bangsawan saling berebut pengaruh.", 0.08)
    slowprint("Namun sebuah keputusan bulat dibuat: Ratu Tribhuwana diangkat sebagai pemimpin.", 0.08)
    sep()
    jeda(0.7)
    scene_tribhuwana_rapat_awal()

# ------------------------------
#  PHASE 1 — Internal Politics
# ------------------------------

def scene_tribhuwana_rapat_awal() -> None:
    current_gamestate['lokasi'] = 'balairung'
    tampilkan_status()
    slowprint("Para menteri dan Bhattara Saptaprabhu menyambutmu.", 0.08)
    slowprint("Mereka ingin tahu kebijakan pertamamu sebagai ratu.", 0.08)
    sep()

    print("1. Stabilkan pangan dan ekonomi dulu")
    print("2. Tertibkan para bangsawan yang membangkang")
    print("3. Fokus pada keamanan dan militer")
    print("4. Kembali")

    p = ambil_input("> ")

    if p == '1':
        add_stat('ekonomi', +10)
        add_stat('stabilisasi', +8)
        slowprint("ekonomi diperkuat, stabilitas meningkat.", 0.08)
    elif p == '2':
        add_stat('stabilisasi', +14)
        add_stat('diplomasi', -5)
        slowprint("Bangsawan diperketat, sebagian tak senang.", 0.08)
    elif p == '3':
        add_stat('militer', +12)
        add_stat('moral', +6)
        slowprint("militer kembali siap tempur.", 0.08)
    elif p == '4':
        back_to_main_menu()
    else:
        slowprint("Keputusan tak jelas. Fokus pada pangan.", 0.08)
        add_stat('ekonomi', +6)

    jeda(0.7)
    scene_tribhuwana_gajah_mada_muda()

# ------------------------------
#  PHASE 2 — Rise of Gajah Mada
# ------------------------------

def scene_tribhuwana_gajah_mada_muda() -> None:
    current_gamestate['lokasi'] = 'pendapa'
    tampilkan_status()
    slowprint("Gajah Mada, tumenggung muda yang berbakat, datang membawa kabar.", 0.08)
    slowprint("Ia mengusulkan pembentukan barisan khusus untuk menghadapi ancaman luar negeri.", 0.08)
    sep()

    print("Keputusanmu?")
    print("1. Dukung ide Gajah Mada dan beri kewenangan")
    print("2. Beri kewenangan terbatas, dia masih terlalu muda")
    print("3. Tolak, fokus pada internal dulu")
    print("4. Kembali")

    p = ambil_input("> ")

    if p == '1':
        add_stat('militer', +18)
        add_stat('loyalitas', +12)
        slowprint("Gajah Mada bersumpah akan mengabdi sepenuhnya padamu.", 0.08)
    elif p == '2':
        add_stat('militer', +8)
        add_stat('loyalitas', +4)
        slowprint("Kewenangan diberikan secara terbatas.", 0.08)
    elif p == '3':
        add_stat('stabilisasi', +6)
        add_stat('loyalitas', -6)
        slowprint("Gajah Mada sedikit kecewa namun tetap loyal.", 0.08)
    elif p == '4':
        back_to_main_menu()
    else:
        slowprint("Diputuskan dukung penuh.", 0.08)
        add_stat('militer', +12)

    jeda(0.6)
    scene_tribhuwana_muncul_bali()


# ------------------------------
#   PHASE 3 — Threat from Bali
# ------------------------------

def scene_tribhuwana_muncul_bali() -> None:
    clear_screen()
    tampilkan_status()
    slowprint("Intel datang membawa kabar: Bali kembali memperkuat pasukan.")
    slowprint("Mereka menantang pengaruh Majapahit.")
    sep()

    print("Apa langkah berikutnya?")
    print("1. Siapkan ekspedisi militer")
    print("2. Kirim utusan diplomasi")
    print("3. Abaikan, fokus internal dulu")
    print("4. Kembali")

    p = ambil_input("> ")

    if p == '1':
        add_stat('militer', +10)
        slowprint("Pasukan disiapkan untuk mengarungi laut.")
        scene_tribhuwana_serang_bali()
    elif p == '2':
        add_stat('diplomasi', +12)
        slowprint("diplomasi dilakukan… tapi Bali menolak tunduk.")
        scene_tribhuwana_serang_bali()
    elif p == '3':
        add_stat('stabilisasi', +10)
        slowprint("Stabilitas internal membaik, tapi Bali menyerang lebih dulu!")
        add_stat('militer', -6)
        scene_tribhuwana_serang_bali()
    elif p == '4':
        back_to_main_menu()
    else:
        slowprint("Tanpa keputusan, Bali menyerang.")
        scene_tribhuwana_serang_bali()


# ------------------------------
#     PHASE 3 — Battle of Bali
# ------------------------------

def scene_tribhuwana_serang_bali() -> None:
    current_gamestate['lokasi'] = 'laut bali'
    tampilkan_status()
    slowprint("Kapal-kapal Majapahit mendekati pesisir Bali.")

    if 'bali' not in current_gamestate['status_musuh']:
        current_gamestate['status_musuh']['bali'] = 140

    sep()
    slowprint("Pertempuran dimulai!")

    while True:
        print("1. Serang kuat")
        print("2. Bertahan dan menunggu celah")
        print("3. Mundur taktis")
        print("4. Kembali")

        a = ambil_input("> ")

        if a == '1':
            dmg = random.randint(15,25) + current_gamestate['militer']//12
            slowprint(f"Pasukanmu menghantam keras! Damage {dmg}!")
            current_gamestate['status_musuh']['bali'] -= dmg

            if current_gamestate['status_musuh']['bali'] <= 0:
                slowprint(color("Bali ditaklukkan!", HIJAU))
                add_stat('moral', +22)
                add_stat('militer', +10)
                return scene_tribhuwana_pasca_bali()

            balasan = random.randint(10,18)
            slowprint(color(f"Serangan balik Bali! -{balasan} HP", MERAH))
            current_gamestate['hp'] -= balasan
            if current_gamestate['hp'] <= 0:
                slowprint(color("Kau gugur sebagai ratu pejuang.", MERAH))
                return

        elif a == '2':
            slowprint("Pasukanmu bertahan. militer +2.")
            add_stat('militer', +2)

        elif a == '3':
            slowprint("Mundur taktis!" )
            add_stat('moral', -10)
            return scene_tribhuwana_pasca_bali(gagal=True)

        elif a == '4':
            back_to_main_menu()

        else:
            slowprint("Aksi tidak dikenal.")


# ------------------------------
#        PHASE 4 — Aftermath
# ------------------------------

def scene_tribhuwana_pasca_bali(gagal=False) -> None:
    current_gamestate['lokasi'] = 'kedaton'
    tampilkan_status()

    if gagal:
        slowprint("Ekspedisi gagal. Stabilitas menurun.")
        add_stat('stabilisasi', -12)
        return scene_tribhuwana_reformasi()

    slowprint("Bali kini berada di bawah kendali Majapahit.")
    slowprint("Nama Tribhuwana mulai disegani di seluruh Nusantara.")
    sep()

    print("Langkah setelah kemenangan:")
    print("1. Fokus perluas wilayah timur (Dompu, Sumba)")
    print("2. Bangun administrasi & hukum baru")
    print("3. Kembali")

    p = ambil_input("> ")

    if p == '1':
        add_stat('militer', +14)
        add_stat('diplomasi', +10)
        slowprint("Ekspansi wilayah timur dimulai.")
    elif p == '2':
        add_stat('stabilisasi', +20)
        add_stat('ekonomi', +10)
        slowprint("Reformasi hukum diterapkan.")
    elif p == '3':
        back_to_main_menu()
    else:
        slowprint("Diputuskan fokus reformasi.")
        add_stat('stabilisasi', +12)

    scene_tribhuwana_reformasi()


# ------------------------------
#        PHASE 5 — Reform Era
# ------------------------------

def scene_tribhuwana_reformasi() -> None:
    current_gamestate['lokasi'] = 'paseban'
    tampilkan_status()

    slowprint("Majapahit mulai pulih. Rakyat lebih sejahtera.")
    slowprint("Namun satu peristiwa besar terjadi…")
    sep()
    slowprint(color("Gajah Mada mengucapkan Sumpah Palapa!", KUNING))
    sep()

    # Optional: stats boost
    add_stat('loyalitas', +20)
    add_stat('militer', +12)

    print("Apa responsmu terhadap sumpah itu?")
    print("1. Dukung penuh Gajah Mada")
    print("2. Dukung tapi hati-hati")
    print("3. Tolak, sumpahnya terlalu berbahaya")
    print("4. Kembali")

    p = ambil_input("> ")

    if p == '1':
        add_stat('moral', +20)
        add_stat('militer', +15)
        slowprint("Majapahit memasuki era ekspansi besar.")
    elif p == '2':
        add_stat('stabilisasi', +10)
        slowprint("Pendekatan moderat diterapkan.")
    elif p == '3':
        add_stat('loyalitas', -15)
        slowprint("Gajah Mada kecewa, tetapi tetap patuh.")
    elif p == '4':
        back_to_main_menu()
    else:
        slowprint("Diputuskan dukung penuh.")

    scene_tribhuwana_final()
    ending()


# ------------------------------
#        FINAL ENDINGS
# ------------------------------

def scene_tribhuwana_final() -> None:
    tampilkan_status()
    sep()
    slowprint("Tahun-tahun berlalu. Masa pemerintahanmu menjadi tonggak kejayaan.")
    sep()

    s = current_gamestate

    if s['militer'] >= 60 and s['stabilisasi'] >= 50:
        slowprint(color("ENDING AGUNG: Fondasi Era Keemasan Hayam Wuruk terbentuk.", HIJAU))
    elif s['stabilisasi'] < 20:
        slowprint(color("ENDING BURUK: Majapahit rapuh dan terpecah.", MERAH))
    else:
        slowprint(color("ENDING NETRAL: Majapahit bertahan, tetapi tak mencapai puncaknya.", KUNING))

    sep()
    slowprint("Arc Tribhuwana selesai.")

# HAYAM WURUK
# ------------------------------
# ========= HAYAM WURUK ARC =====
# ------------------------------
def scene_hayam_opening():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1350 M — Sri Rajasanagara naik takhta Majapahit.", 0.08)
    slowprint("Kekuasaanmu kokoh, kerajaan stabil, dan Nusantara mulai tunduk pada satu bendera.", 0.08)
    slowprint("Di sampingmu berdiri Gajah Mada—Mahapatih yang bersumpah tidak akan bersenang-senang sebelum menyatukan seluruh Nusantara.", 0.08)
    sep()
    slowprint("Majapahit memasuki era terkuatnya...", 0.08)
    sep()
    scene_hayam_pilih_awal()

def scene_hayam_pilih_awal():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("Sebagai raja baru, kamu harus memilih fokus pertama pemerintahan:")
    print("1. Memperkuat administrasi dalam negeri")
    print("2. Memperluas perdagangan internasional")
    print("3. Memberikan kekuasaan lebih besar pada Gajah Mada")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_hayam_reform_admin()
    elif pilihan == "2":
        scene_hayam_perdagangan()
    elif pilihan == "3":
        scene_hayam_percayakan_gm()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_hayam_pilih_awal()

def scene_hayam_reform_admin():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu memperkuat sistem pemerintahan dan desa. Pajak distandardisasi.", 0.08)
    current_gamestate["stabilisasi"] += 10
    current_gamestate["ekonomi"] += 5
    scene_hayam_expansion()

def scene_hayam_perdagangan():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Jalur dagang dari Tiongkok hingga India makin ramai. Pelabuhan Surabaya berkembang pesat.", 0.08)
    current_gamestate["ekonomi"] += 15
    current_gamestate["diplomasi"] += 5
    scene_hayam_expansion()

def scene_hayam_percayakan_gm():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu mempercayakan urusan ekspansi sepenuhnya pada Gajah Mada.", 0.08)
    slowprint("Sumpah Palapa diperkuat. Semua wilayah menjadi target penyatuan.", 0.08)
    current_gamestate["militer"] += 10
    # Ensure 'loyalitas' key exists before modifying (defensive)
    if "loyalitas" not in current_gamestate:
        current_gamestate["loyalitas"] = 0
    current_gamestate["loyalitas"] += 10
    scene_hayam_expansion()

def scene_hayam_expansion():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Berbagai kerajaan di Nusantara menjadi sasaran diplomasi atau kekuatan Majapahit.", 0.08)
    print("Wilayah mana yang akan kamu fokuskan?")
    print("1. Sunda")
    print("2. Bali")
    print("3. Kalimantan & Sulawesi")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_hayam_sunda()
    elif pilihan == "2":
        scene_hayam_bali()
    elif pilihan == "3":
        scene_hayam_kalimantan()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_hayam_expansion()

def scene_hayam_sunda():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu berencana menikahi Dyah Pitaloka, putri dari Kerajaan Sunda.", 0.08)
    slowprint("Kerajaan Sunda datang ke Bubat untuk pernikahan...", 0.08)
    slowprint("Namun Gajah Mada menuntut mereka menyembah sebagai vasal Majapahit.", 0.08)

    print("\nBagaimana kamu merespons Gajah Mada?")
    print("1. Ikuti keinginan Gajah Mada (sejarah asli — tragedi Bubat)")
    print("2. Tegur Gajah Mada dan selamatkan pernikahan")
    print("3. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        # Tragedi Bubat
        scene_bubat_tragedi()
    elif pilihan == "2":
        # Diplomacy, peaceful outcome
        scene_bubat_damai()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_hayam_sunda()

def scene_hayam_bali():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("🟫 EKSPEDISI BALI – REORGANISASI WILAYAH")
    sep()
    slowprint("Gajah Mada melaporkan bahwa Bali terguncang oleh perebutan kekuasaan lokal.", 0.02)
    slowprint("Majapahit harus turun tangan untuk menjaga stabilitas dan jalur perdagangan.", 0.02)
    sep()
    print("Apa yang kamu lakukan?")
    print("1. Kirim utusan diplomatik untuk menengahi konflik")
    print("2. Kirim pasukan untuk menegakkan kembali otoritas Majapahit")
    print("3. Beri Bali otonomi lebih luas untuk meredakan ketegangan")
    print("4. Kembali")
    
    pilihan = ambil_input("> ")

    if pilihan == "1":
        slowprint("diplomasi berhasil. Penguasa lokal mengakui kedaulatan Majapahit.", 0.08)
        current_gamestate["diplomasi"] += 5
        current_gamestate["stabilisasi"] += 5
    elif pilihan == "2":
        slowprint("Pasukan Majapahit dikerahkan. Pemberontakan padam, namun menimbulkan gesekan.", 0.08)
        current_gamestate["militer"] += 10
        # ensure loyalty exists
        if "loyalitas" not in current_gamestate:
            current_gamestate["loyalitas"] = 0
        current_gamestate["loyalitas"] -= 5
        current_gamestate["stabilisasi"] += 10
    elif pilihan == "3":
        slowprint("Kebijakan otonomi diberikan. Rakyat Bali merasa dihargai, tetapi pejabat pusat mengeluh.", 0.08)
        current_gamestate["stabilisasi"] += 8
        if "loyalitas" not in current_gamestate:
            current_gamestate["loyalitas"] = 0
        current_gamestate["loyalitas"] -= 3
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_hayam_bali()
        return

    sep()
    slowprint("Ekspedisi Bali selesai, Majapahit melanjutkan agenda.", 0.08)
    jeda(0.6)
    scene_hayam_expansion()

def scene_hayam_kalimantan():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("🌲 EKSPEDISI KALIMANTAN – PENGUASAAN PELABUHAN")
    sep()
    slowprint("Laporan datang bahwa kerajaan-kerajaan kecil di pesisir Kalimantan mulai mengganggu kapal dagang Majapahit.", 0.02)
    slowprint("Gajah Mada menyarankan tindakan cepat.", 0.02)
    sep()
    print("Keputusanmu:")
    print("1. Bangun pelabuhan besar Majapahit di pesisir Kalimantan")
    print("2. Kirim armada laut untuk menekan kerajaan-kerajaan kecil")
    print("3. Ajak mereka bersumpah setia dengan imbalan perdagangan bebas")
    print("4. Kembali")
    
    pilihan = ambil_input("> ")

    if pilihan == "1":
        slowprint("Pelabuhan baru meningkatkan kontrol ekonomi.", 0.08)
        current_gamestate["ekonomi"] += 15
        current_gamestate["diplomasi"] += 3
    elif pilihan == "2":
        slowprint("Armada Majapahit mendominasi Laut Jawa dan Selat Makassar.", 0.08)
        current_gamestate["militer"] += 15
        if "loyalitas" not in current_gamestate:
            current_gamestate["loyalitas"] = 0
        current_gamestate["loyalitas"] += 5
    elif pilihan == "3":
        slowprint("Kerajaan-kerajaan kecil menerima tawaran hubungan dagang.", 0.08)
        current_gamestate["diplomasi"] += 10
        current_gamestate["ekonomi"] += 8
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_hayam_kalimantan()
        return

    sep()
    slowprint("Ekspansi Majapahit semakin meluas di Nusantara.", 0.08)
    jeda(0.8)
    scene_hayam_expansion()

def scene_bubat_tragedi():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Pertempuran tak terhindarkan di Bubat.", 0.08)
    slowprint("Kerajaan Sunda kalah, dan Dyah Pitaloka tewas mempertahankan kehormatannya.", 0.08)
    slowprint("Majapahit terguncang.", 0.08)

    # defensive ensure keys exist
    for k in ("stabilisasi", "moral", "loyalitas"):
        if k not in current_gamestate:
            current_gamestate[k] = 0

    current_gamestate["stabilisasi"] -= 20
    current_gamestate["moral"] -= 25
    current_gamestate["loyalitas"] -= 15

    sep()
    slowprint("Gajah Mada kehilangan pengaruh politik setelah tragedi ini.", 0.08)
    jeda(0.6)
    scene_hayam_late_reign()

def scene_bubat_damai():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu menegur Gajah Mada dan mencegah pertumpahan darah.", 0.08)
    slowprint("Pernikahanmu dengan Dyah Pitaloka berlangsung damai.", 0.08)

    # defensive ensure keys exist
    for k in ("diplomasi", "stabilisasi", "moral"):
        if k not in current_gamestate:
            current_gamestate[k] = 0

    current_gamestate["diplomasi"] += 20
    current_gamestate["stabilisasi"] += 15
    current_gamestate["moral"] += 10

    sep()
    slowprint("Majapahit makin dihormati seluruh Nusantara.", 0.08)
    jeda(0.6)
    scene_hayam_late_reign()

def scene_hayam_late_reign():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Tahun-tahun berlalu. Majapahit berada di puncak kejayaannya.", 0.08)
    slowprint("Namun hubungan antara bangsawan, saudagar, dan daerah mulai menegang.", 0.08)

    print("\nApa yang kamu fokuskan di masa akhir pemerintahan?")
    print("1. Menguatkan ekonomi")
    print("2. Reformasi militer")
    print("3. Mencari penerus terbaik")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_hayam_end_economy()
    elif pilihan == "2":
        scene_hayam_end_military()
    elif pilihan == "3":
        scene_hayam_succession()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_hayam_late_reign()

def scene_hayam_end_economy():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("ekonomi dipusatkan. Pelabuhan makin kaya.", 0.08)
    current_gamestate["ekonomi"] += 20
    scene_hayam_final()

def scene_hayam_end_military():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Angkatan laut diperkuat untuk menjaga Nusantara.", 0.08)
    current_gamestate["militer"] += 20
    scene_hayam_final()

def scene_hayam_succession():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu memilih penerus dengan bijak, menjaga stabilitas setelah wafatmu.", 0.08)
    current_gamestate["stabilisasi"] += 20
    scene_hayam_final()

def scene_hayam_final():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1389 M — Sri Rajasanagara wafat.", 0.08)
    slowprint("Majapahit berdiri sebagai kerajaan terkuat dalam sejarah Nusantara.", 0.08)
    sep()
    slowprint("Namamu tercatat sebagai RAJA TERAGUNG MAJAPAHIT.", 0.08)
    sep()
    print(color("=== AKHIR ARC HAYAM WURUK ===", KUNING))
    ending()


# wikramawardhana

def scene_wikra_opening(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("1389 M — Masa pemerintahan Hayam Wuruk berakhir. Perebutan takhta bermula.", 0.08)
    slowprint("Kamu adalah Wikramawardhana, menantu Hayam Wuruk dan suami Kusumawardhani.", 0.08)
    slowprint("Namun seorang pesaing kuat muncul: Bhre Wirabhumi, putra selir Hayam Wuruk.", 0.08)
    sep()
    slowprint("Majapahit memasuki masa kritis...", 0.08)
    sep()
    scene_wikra_pilih_awal()

def scene_wikra_pilih_awal(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    print("Langkah awalmu sebagai raja?")
    print("1. Perkuat legitimasi lewat bangsawan istana")
    print("2. Amankan dukungan ekonomi para saudagar")
    print("3. Lakukan pendekatan damai ke Wirabhumi")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_wikra_legitimasi()
    elif pilihan == "2":
        scene_wikra_saudagar()
    elif pilihan == "3":
        scene_wikra_damai_wira()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_wikra_pilih_awal()

def scene_wikra_legitimasi(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Kamu mengumpulkan para Bhre dan menegaskan garis keturunan melalui Kusumawardhani.", 0.08)
    current_gamestate["stabilisasi"] += 10
    current_gamestate["loyalitas"] += 5
    scene_wikra_tension()

def scene_wikra_saudagar(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Para saudagar pesisir mendukungmu karena kebijakan pajak ringan.", 0.08)
    current_gamestate["ekonomi"] += 10
    current_gamestate["diplomasi"] += 5
    scene_wikra_tension()

def scene_wikra_damai_wira(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Kamu mencoba berdamai dengan Wirabhumi, namun ia menolak dan membangun kekuatan sendiri.", 0.08)
    current_gamestate["stabilisasi"] += 5
    current_gamestate["militer"] -= 5
    scene_wikra_tension()

def scene_wikra_tension(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Ketegangan politik meningkat. Dua pusat kekuasaan semakin jelas:", 0.08)
    slowprint("Pusat Barat (kamu) dan Pusat Timur (Wirabhumi).", 0.08)
    sep()
    print("Fokus apa yang kamu ambil sekarang?")
    print("1. Perkuat militer Barat")
    print("2. diplomasi ke daerah-daerah Timur")
    print("3. Perkuat pusat administrasi kerajaan")
    print("4. Kembali")

    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_wikra_perkuat_militer()
    elif pilihan == "2":
        scene_wikra_keliling_timur()
    elif pilihan == "3":
        scene_wikra_admin()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_wikra_tension()

def scene_wikra_perkuat_militer(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Kamu memperkuat pasukan inti Majapahit Barat.", 0.08)
    current_gamestate["militer"] += 12
    scene_wikra_menuju_perang()

def scene_wikra_keliling_timur(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Kamu berkeliling Jawa Timur, Madura, dan Blambangan untuk meredakan ketegangan.", 0.08)
    current_gamestate["diplomasi"] += 10
    current_gamestate["stabilisasi"] += 5
    scene_wikra_menuju_perang()

def scene_wikra_admin(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Administrasi pusat diperkuat. Pajak, hukum, dan urusan Bhre direformasi.", 0.08)
    current_gamestate["stabilisasi"] += 10
    scene_wikra_menuju_perang()

def scene_wikra_menuju_perang(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("1404 M — Konflik makin tak terkendali. Pasukan Wirabhumi mulai bergerak.", 0.08)
    sep()

    print("Bagaimana kamu memulai respon terhadap ancaman Timur?")
    print("1. Serangan cepat ke basis Wirabhumi")
    print("2. Pertahanan defensif sambil memotong logistik")
    print("3. Kirim negosiasi terakhir sebelum perang terbuka")
    print("4. Kembali")

    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_paregreg_serang()
    elif pilihan == "2":
        scene_paregreg_defensif()
    elif pilihan == "3":
        scene_paregreg_negosiasi()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_wikra_menuju_perang()

def scene_paregreg_serang(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Pasukan Barat bergerak cepat menembus wilayah Wirabhumi.", 0.08)
    current_gamestate["militer"] += 10
    current_gamestate["stabilisasi"] -= 5
    scene_paregreg_final()

def scene_paregreg_defensif(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Kamu memblokade logistik Timur. Perang berlangsung lama tapi terkontrol.", 0.08)
    current_gamestate["militer"] += 5
    current_gamestate["ekonomi"] -= 5
    scene_paregreg_final()

def scene_paregreg_negosiasi(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Negosiasi gagal. Wirabhumi memutuskan perang total.", 0.08)
    current_gamestate["diplomasi"] -= 5
    scene_paregreg_final()

def scene_paregreg_final(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("1406 M — Perang Paregreg mencapai puncaknya.", 0.08)
    slowprint("Wirabhumi akhirnya tertangkap dan dihukum sebagai pemberontak.", 0.08)

    current_gamestate["stabilisasi"] += 10
    current_gamestate["militer"] += 5

    sep()
    slowprint("Namun kemenangan ini tidak tanpa harga.", 0.08)
    slowprint("Majapahit melemah, ekonomi hancur, dan daerah mulai memberontak.", 0.08)
    sep()

    scene_wikra_late_reign()



def scene_wikra_late_reign(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Tahun-tahun berikutnya penuh pemulihan. Kamu harus menentukan arah kerajaan.", 0.08)

    print("Apa fokusmu di masa akhir pemerintahan?")
    print("1. Pemulihan ekonomi")
    print("2. Penegakan hukum dan administrasi")
    print("3. Menentukan penerus untuk mencegah konflik baru")
    print("4. Kembali")

    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_wikra_end_ekonomi()
    elif pilihan == "2":
        scene_wikra_end_hukum()
    elif pilihan == "3":
        scene_wikra_end_succession()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_wikra_late_reign()

def scene_wikra_end_ekonomi(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Perdagangan dipulihkan dan pelabuhan-pelabuhan bangkit kembali.", 0.08)
    current_gamestate["ekonomi"] += 20
    scene_wikra_final()

def scene_wikra_end_hukum(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Hukum diperketat, pemberontakan kecil dipadamkan.", 0.08)
    current_gamestate["stabilisasi"] += 15
    scene_wikra_final()

def scene_wikra_end_succession(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("Penerusmu dipilih dengan hati-hati untuk menjaga kesinambungan setelahmu.", 0.08)
    current_gamestate["stabilisasi"] += 10
    scene_wikra_final()


def scene_wikra_final(): 
    current_gamestate['lokasi'] = '' 
    tampilkan_status()

    slowprint("1429 M — Wikramawardhana wafat.", 0.08)
    slowprint("Majapahit tidak lagi sekuat masa Hayam Wuruk, tetapi tetap berdiri sebagai kerajaan besar.", 0.08)
    sep()
    slowprint("Kamu dikenang sebagai raja yang memenangkan Paregreg, walau dengan harga mahal.", 0.08)
    sep()
    print(color("=== AKHIR ARC WIKRAMAWARDHANA ===", KUNING))
    ending()

# ======================================================
#               ======== SUHITA ARC ========
# ======================================================

def scene_suhita_opening():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1429 M — Setelah wafatnya Wikramawardhana, takhta jatuh kepada Suhita.", 0.08)
    slowprint("Kamu adalah Suhita, cucu Hayam Wuruk, simbol pemulihan Majapahit.", 0.08)
    slowprint("Namun bayang-bayang Perang Paregreg masih terasa di seluruh negeri.", 0.08)
    sep()
    slowprint("Majapahit memasuki masa restorasi...", 0.08)
    sep()

    scene_suhita_pilih_awal()


def scene_suhita_pilih_awal():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("Langkah awalmu sebagai ratu?")
    print("1. Pulihkan stabilitas bekas wilayah konflik Paregreg")
    print("2. Memperkuat administrasi pusat")
    print("3. Memperkuat hubungan dengan keluarga istana")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_suhita_paregreg_heal()
    elif pilihan == "2":
        scene_suhita_admin()
    elif pilihan == "3":
        scene_suhita_keluarga()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_suhita_pilih_awal()


def scene_suhita_paregreg_heal():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu memulihkan wilayah yang rusak akibat Perang Paregreg.", 0.08)
    current_gamestate["stabilisasi"] += 10
    current_gamestate["moral"] += 5
    scene_suhita_tension()


def scene_suhita_admin():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu memperbaiki administrasi pusat: pajak, hukum, dan data Bhre.", 0.08)
    current_gamestate["stabilisasi"] += 12
    scene_suhita_tension()


def scene_suhita_keluarga():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu meredakan ketegangan keluarga besar pasca konflik takhta.", 0.08)
    current_gamestate["loyalitas"] += 10
    current_gamestate["diplomasi"] += 5
    scene_suhita_tension()


# ------------------------------------------------------
# TENSION ERA SUHITA (Konflik internal & wilayah timur)
# ------------------------------------------------------

def scene_suhita_tension():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Sisa-sisa pendukung Pusat Timur mulai bergerak diam-diam.", 0.08)
    slowprint("Wilayah Blambangan dan daerah timur lainnya mulai membangkang.", 0.08)
    sep()

    print("Apa langkahmu?")
    print("1. Ekspedisi diplomasi ke Blambangan")
    print("2. Kirim pasukan untuk menertibkan wilayah Timur")
    print("3. Fokus pada keamanan dalam negeri")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_suhita_diplomasi_timur()
    elif pilihan == "2":
        scene_suhita_militer_timur()
    elif pilihan == "3":
        scene_suhita_internal_security()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_suhita_tension()


def scene_suhita_diplomasi_timur():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Utusanmu tiba di Blambangan. Beberapa penguasa menerima diplomasi.", 0.08)
    current_gamestate["diplomasi"] += 12
    current_gamestate["stabilisasi"] += 5
    scene_suhita_ketegangan_meningkat()


def scene_suhita_militer_timur():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Pasukan dikirim ke wilayah timur. Beberapa benteng berhasil diamankan.", 0.08)
    current_gamestate["militer"] += 10
    current_gamestate["moral"] -= 3
    scene_suhita_ketegangan_meningkat()


def scene_suhita_internal_security():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kamu memperkuat keamanan ibukota dan wilayah pusat.", 0.08)
    current_gamestate["stabilisasi"] += 8
    current_gamestate["loyalitas"] += 5
    scene_suhita_ketegangan_meningkat()


# ------------------------------------------------------
# KETEGANGAN MENINGKAT
# ------------------------------------------------------

def scene_suhita_ketegangan_meningkat():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Ketegangan meningkat. Wilayah timur mulai menolak upeti.", 0.08)
    slowprint("Para Bhre meminta keputusan tegas.", 0.08)
    sep()

    print("Apa keputusan strategis berikutnya?")
    print("1. Perkuat armada laut")
    print("2. Bangun kembali pusat ekonomi")
    print("3. Stabilkan istana dan keluarga raja")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_suhita_armada()
    elif pilihan == "2":
        scene_suhita_ekonomi()
    elif pilihan == "3":
        scene_suhita_stabil_istana()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_suhita_ketegangan_meningkat()


def scene_suhita_armada():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Armada laut Majapahit diperkuat untuk mengamankan jalur dagang.", 0.08)
    current_gamestate["militer"] += 10
    current_gamestate["ekonomi"] += 5
    scene_suhita_late_reign()


def scene_suhita_ekonomi():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Pelabuhan diperbaiki dan pajak perdagangan diperlonggar.", 0.08)
    current_gamestate["ekonomi"] += 15
    scene_suhita_late_reign()


def scene_suhita_stabil_istana():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Intrik istana dikendalikan. Para Bhre kembali kooperatif.", 0.08)
    current_gamestate["loyalitas"] += 10
    current_gamestate["stabilisasi"] += 8
    scene_suhita_late_reign()


# ------------------------------------------------------
# MASA AKHIR PEMERINTAHAN SUHITA
# ------------------------------------------------------

def scene_suhita_late_reign():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1440-an — Majapahit relatif stabil tetapi tak sekuat masa sebelumnya.", 0.08)
    slowprint("Tantangan baru muncul dari perebutan wilayah di timur.", 0.08)
    sep()

    print("Fokus akhir pemerintahanmu?")
    print("1. Konsolidasi kekuasaan pusat")
    print("2. Penguatan hukum dan administrasi")
    print("3. Menentukan penerus dengan hati-hati")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_suhita_konsolidasi()
    elif pilihan == "2":
        scene_suhita_hukum()
    elif pilihan == "3":
        scene_suhita_penerus()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_suhita_late_reign()


def scene_suhita_konsolidasi():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Kekuatan pusat ditegakkan dengan tegas. Bhre tunduk pada keputusan kerajaan.", 0.08)
    current_gamestate["stabilisasi"] += 12
    scene_suhita_final()


def scene_suhita_hukum():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Reformasi hukum mengurangi korupsi dan meningkatkan kepastian wilayah.", 0.08)
    current_gamestate["stabilisasi"] += 10
    scene_suhita_final()


def scene_suhita_penerus():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("Penerus dipersiapkan untuk memastikan tidak ada konflik setelahmu.", 0.08)
    current_gamestate["loyalitas"] += 5
    scene_suhita_final()


# ------------------------------------------------------
# PENUTUP ARC SUHITA
# ------------------------------------------------------

def scene_suhita_final():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1447 M — Ratu Suhita wafat.", 0.08)
    slowprint("Ia dikenang sebagai pemulih Majapahit pasca Paregreg.", 0.08)
    sep()
    slowprint("Majapahit tetap tegak, meski perlahan meredup.", 0.08)
    sep()
    print(color("=== AKHIR ARC SUHITA ===", KUNING))
    ending()

# ============================================
#              SCENE AWAL
# ============================================

def scene_kertawijaya_opening():
    sep()
    slowprint("Tahun 1447. Kertawijaya naik takhta sebagai Brawijaya I.", 0.08)
    slowprint("Zamanmu dikenal sebagai periode damai di Majapahit.", 0.08)
    slowprint("Kamu mewarisi kerajaan yang stabil — namun masih perlu dipelihara.", 0.08)
    sep()
    print("Apa fokus kebijakan awalmu?")
    print("1. Memperkuat ekonomi dalam negeri")
    print("2. Memperluas kekuasaan melalui diplomasi")
    print("3. Mengatur kembali para pejabat bangsawan (Rakryan & Bhre)")
    print("4. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_kertawijaya_ekonomi()
    elif pilihan == "2":
        scene_kertawijaya_diplomasi()
    elif pilihan == "3":
        scene_kertawijaya_internal()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_kertawijaya_opening()


# =====================================================
#            KEBIJAKAN 1: ekonomi DALAM NEGERI
# =====================================================

def scene_kertawijaya_ekonomi():
    sep()
    slowprint("Kamu fokus memperbaiki irigasi & perdagangan beras di Jawa Timur.", 0.08)
    slowprint("Hasilnya, ekonomi mulai tumbuh dan hubungan rakyat membaik.", 0.08)
    current_gamestate['ekonomi'] += 10
    current_gamestate['moral'] += 5

    sep()
    print("Langkah selanjutnya?")
    print("1. Bangun pelabuhan baru di Canggu")
    print("2. Konsolidasi pasar dalam negeri")
    print("3. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertawijaya_pelabuhan()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_kertawijaya_pasar()


def scene_kertawijaya_pelabuhan():
    sep()
    slowprint("Pelabuhan Canggu dibangun sebagai pusat niaga sungai & laut.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 12
    tmp['diplomasi'] += 5
    tmp['loyalitas'] += 4
    scene_kertawijaya_final()


def scene_kertawijaya_pasar():
    sep()
    slowprint("Pasar-pasar kota disatukan dalam sistem pajak baru yang stabil.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 8
    tmp['stabilisasi'] += 6
    scene_kertawijaya_final()


# =====================================================
#           KEBIJAKAN 2: diplomasi NUSANTARA
# =====================================================

def scene_kertawijaya_diplomasi():
    sep()
    slowprint("Kamu menjalin hubungan damai dengan kerajaan tetangga.", 0.08)
    slowprint("Sunda, Bali, dan Palembang mengirimkan utusan.", 0.08)
    current_gamestate['diplomasi'] += 10

    sep()
    print("diplomasi mana yang ingin ditegaskan?")
    print("1. Sunda — perbaiki hubungan setelah tragedi Bubat")
    print("2. Palembang — pusat rempah Sumatra")
    print("3. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertawijaya_sunda()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_kertawijaya_palembang()


def scene_kertawijaya_sunda():
    sep()
    slowprint("Kamu mengadakan perjamuan besar untuk duta Sunda.", 0.08)
    slowprint("Hubungan Majapahit–Sunda membaik untuk pertama kalinya setelah tragedi Bubat.", 0.08)
    tmp = current_gamestate
    tmp['diplomasi'] += 15
    tmp['stabilisasi'] += 8
    scene_kertawijaya_final()


def scene_kertawijaya_palembang():
    sep()
    slowprint("Palembang menerima perlindungan Majapahit dengan imbalan pajak rempah.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 12
    tmp['loyalitas'] += 5
    scene_kertawijaya_final()


# =====================================================
#     KEBIJAKAN 3: KONSOLIDASI INTERNAL (BHRE)
# =====================================================

def scene_kertawijaya_internal():
    sep()
    slowprint("Para Bhre berebut posisi penting setelah wafatnya raja sebelumnya.", 0.08)
    slowprint("Kamu harus mengatur ulang jabatan agar tidak terjadi perebutan kekuasaan.", 0.08)

    sep()
    print("Pilih keputusan:")
    print("1. Perkuat Rakryan Mahapatih (perdana menteri)")
    print("2. Perkuat Bhre Kahuripan & Daha untuk stabilitas daerah")
    print("3. Kembali")

    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertawijaya_mahapatih()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_kertawijaya_kahuripan()


def scene_kertawijaya_mahapatih():
    sep()
    slowprint("Mahapatih diberi kewenangan lebih untuk mengatur pejabat bawahan.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 12
    tmp['loyalitas'] += 5
    scene_kertawijaya_final()


def scene_kertawijaya_kahuripan():
    sep()
    slowprint("Kahuripan dan Daha diberi hak otonomi terbatas.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 8
    tmp['loyalitas'] += 10
    scene_kertawijaya_final()


# =====================================================
#                   AKHIR ARK
# =====================================================

def scene_kertawijaya_final():
    sep()
    slowprint("Di bawah pimpinanmu, Majapahit mengalami masa damai dan kemakmuran singkat.", 0.08)
    slowprint("Kertawijaya wafat pada 1451, meninggalkan kerajaan yang stabil.", 0.08)
    sep()
    slowprint("ARC KERTAWIJAYA SELESAI.", 0.08)

# ============================================
#               SCENE AWAL
# ============================================

def scene_rajasawardhana_opening():
    sep()
    slowprint("Tahun 1451. Setelah mangkatnya Kertawijaya, kamu naik takhta sebagai Rajasawardhana.", 0.08)
    slowprint("Namun para Bhre mulai memperdebatkan garis suksesi. Gejolak terasa di seluruh kerajaan.", 0.08)
    slowprint("Majapahit memasuki periode ketidakpastian awal.", 0.08)
    sep()
    print("Apa kebijakan pertama yang kamu ambil?")
    print("1. Menenangkan para Bhre untuk mengurangi konflik suksesi")
    print("2. Memperkuat militer untuk mengintimidasi lawan politik")
    print("3. Fokus ke ekonomi agar rakyat tetap mendukungmu")
    print("4. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_rajasawardhana_bhre()
    elif pilihan == "2":
        scene_rajasawardhana_militer()
    elif pilihan == "3":
        scene_rajasawardhana_ekonomi()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_rajasawardhana_opening()


# ============================================
#        CABANG 1: MENENANGKAN PARA BHRE
# ============================================

def scene_rajasawardhana_bhre():
    sep()
    slowprint("Kamu mengadakan sidang besar dengan seluruh Bhre untuk meredam konflik.", 0.08)
    slowprint("Beberapa menerima keputusanmu, sebagian lainnya masih gelisah.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 10
    tmp['loyalitas'] += 5

    sep()
    print("Apa yang kamu prioritaskan berikutnya?")
    print("1. Perkuat Daha sebagai pusat politik")
    print("2. Perkuat Wengker sebagai basis kuasamu sendiri")
    print("3. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_rajasawardhana_daha()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_rajasawardhana_wengker()


def scene_rajasawardhana_daha():
    sep()
    slowprint("Kamu memusatkan administrasi baru di Daha, memperbaiki sistem birokrasi.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 10
    tmp['ekonomi'] += 5
    scene_rajasawardhana_final()


def scene_rajasawardhana_wengker():
    sep()
    slowprint("Wengker diperkuat menjadi basis loyalismu.", 0.08)
    tmp = current_gamestate
    tmp['loyalitas'] += 12
    tmp['militer'] += 8
    scene_rajasawardhana_final()


# ============================================
#      CABANG 2: MEMPERKUAT militer
# ============================================

def scene_rajasawardhana_militer():
    sep()
    slowprint("Kamu memperkuat pasukan kerajaan untuk menekan pembangkang.", 0.08)
    tmp = current_gamestate
    tmp['militer'] += 10
    tmp['loyalitas'] -= 5   # beberapa bangsawan tersinggung
    tmp['ANCDALAM'] += 5    # ketegangan meningkat

    sep()
    print("Bagaimana kamu menggunakan kekuatan ini?")
    print("1. Intimidasi para Bhre yang membangkang")
    print("2. Fokus melindungi jalur niaga dan pelabuhan")
    print("3. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_rajasawardhana_intimidasi()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_rajasawardhana_pelabuhan()


def scene_rajasawardhana_intimidasi():
    sep()
    slowprint("Bhre yang membangkang dipanggil dan ditekan agar tunduk.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 5
    tmp['loyalitas'] -= 10
    tmp['ANCDALAM'] += 10
    slowprint("Tapi ini meningkatkan kebencian politik terhadapmu.", 0.08)
    scene_rajasawardhana_final()


def scene_rajasawardhana_pelabuhan():
    sep()
    slowprint("Kamu menjaga pelabuhan-pelabuhan strategis untuk stabilitas ekonomi.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 10
    tmp['diplomasi'] += 5
    scene_rajasawardhana_final()


# ============================================
#             CABANG 3: ekonomi
# ============================================

def scene_rajasawardhana_ekonomi():
    sep()
    slowprint("Kamu meningkatkan pengelolaan sawah & perdagangan lokal.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 12
    tmp['moral'] += 5

    sep()
    print("Program ekonomi lanjutan?")
    print("1. Perbaiki jaringan irigasi")
    print("2. Kurangi pajak daerah untuk meredam ketegangan")
    print("3. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_rajasawardhana_irigasi()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_rajasawardhana_pajak()


def scene_rajasawardhana_irigasi():
    sep()
    slowprint("Proyek irigasi baru meningkatkan produksi beras.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 10
    tmp['stabilisasi'] += 5
    scene_rajasawardhana_final()


def scene_rajasawardhana_pajak():
    sep()
    slowprint("Pengurangan pajak meredam keresahan rakyat, tapi pemasukan menurun.", 0.08)
    tmp = current_gamestate
    tmp['moral'] += 8
    tmp['loyalitas'] += 5
    tmp['ekonomi'] -= 3
    scene_rajasawardhana_final()
    ending()
# ============================================
#                 AKHIR ARC
# ============================================

# ============================================
#               SCENE AWAL
# ============================================

def scene_purwawisesa_opening():
    sep()
    slowprint("1456 M — Kamu naik takhta sebagai Purwawisesa, Bhre Pamotan.", 0.08)
    slowprint("Majapahit telah melewati masa singkat pemerintahan Rajasawardhana.", 0.08)
    slowprint("Kini rakyat menaruh harapan agar kerajaan pulih dari konflik internal.", 0.08)
    sep()
    print("Apa fokus pertamamu?")
    print("1. Konsolidasi Bhre dan istana")
    print("2. Perbaiki ekonomi dan stabilitas desa")
    print("3. Perkuat hubungan luar negeri")
    print("4. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_purwa_konsolidasi()
    elif pilihan == "2":
        scene_purwa_ekonomi()
    elif pilihan == "3":
        scene_purwa_diplomasi()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_purwawisesa_opening()


# ============================================
#         CABANG 1: KONSOLIDASI BHRE
# ============================================

def scene_purwa_konsolidasi():
    sep()
    slowprint("Kamu mengundang seluruh Bhre untuk menyatukan arah pemerintahan.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 10
    tmp['loyalitas'] += 7
    tmp['ANCDALAM'] -= 5

    sep()
    print("Fokus konsolidasi berikutnya?")
    print("1. Perkuat Daha sebagai pusat Majapahit")
    print("2. Awasi Wengker dan Janggala yang mulai mandiri")
    print("3. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_purwa_daha()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_purwa_pengawasan()


def scene_purwa_daha():
    sep()
    slowprint("Kamu memperkuat Daha sebagai pusat politik dan budaya.", 0.08)
    tmp = current_gamestate
    tmp['stabilisasi'] += 10
    tmp['ekonomi'] += 5
    scene_purwa_final()


def scene_purwa_pengawasan():
    sep()
    slowprint("Kamu mengirim pejabat istana untuk mengawasi daerah yang mulai otonom.", 0.08)
    tmp = current_gamestate
    tmp['loyalitas'] += 8
    tmp['stabilisasi'] -= 3   # sebagian daerah tersinggung
    scene_purwa_final()


# ============================================
#       CABANG 2: ekonomi & DESA
# ============================================

def scene_purwa_ekonomi():
    sep()
    slowprint("Kamu meningkatkan pengelolaan desa dan produksi pertanian.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 12
    tmp['moral'] += 5

    sep()
    print("Program lanjutan?")
    print("1. Infrastruktur irigasi")
    print("2. Pemberdayaan pedagang lokal")
    print("3. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_purwa_irigasi()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_purwa_pedagang()


def scene_purwa_irigasi():
    sep()
    slowprint("Irigasi diperluas hingga desa-desa yang sempat terlantar.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 10
    tmp['stabilisasi'] += 5
    scene_purwa_final()


def scene_purwa_pedagang():
    sep()
    slowprint("Kamu memperkuat komunitas pedagang untuk meningkatkan pemasukan negara.", 0.08)
    tmp = current_gamestate
    tmp['ekonomi'] += 8
    tmp['diplomasi'] += 5
    scene_purwa_final()


# ============================================
#       CABANG 3: diplomasi
# ============================================

def scene_purwa_diplomasi():
    sep()
    slowprint("Kamu memperbaiki hubungan Majapahit dengan wilayah seberang dan pesisir.", 0.08)
    tmp = current_gamestate
    tmp['diplomasi'] += 12
    tmp['stabilisasi'] += 5

    sep()
    print("Pendekatan diplomatik lanjutan?")
    print("1. Dekati kerajaan-kerajaan kecil")
    print("2. Mengirim armada hadiah ke luar Jawa")
    print("3. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_purwa_daerah_kecil()
    elif pilihan == "3":
        back_to_main_menu()
    else:
        scene_purwa_armada()


def scene_purwa_daerah_kecil():
    sep()
    slowprint("Kerajaan kecil mulai kembali menghormati Majapahit, meski tidak sepenuhnya tunduk.", 0.08)
    tmp = current_gamestate
    tmp['diplomasi'] += 8
    scene_purwa_final()


def scene_purwa_armada():
    sep()
    slowprint("Kamu mengirim armada hadiah sebagai simbol kekuasaan Majapahit.", 0.08)
    tmp = current_gamestate
    tmp['diplomasi'] += 5
    tmp['militer'] += 3
    scene_purwa_final()
    ending()


# ============================================
#                 AKHIR ARC
# ============================================


def scene_purwa_final():
    sep()
    slowprint("1466 M — Masa pemerintahan Purwawisesa berakhir.", 0.08)
    slowprint("Di bawahmu, Majapahit stabil, tetapi kekuatan pusat semakin lemah.", 0.08)
    slowprint("Bhre semakin otonom, menjadi bibit perpecahan generasi berikutnya.", 0.08)
    sep()
    slowprint("ARC PURWAWISESA SELESAI.", 0.08)

def scene_rajasawardhana_final():
    sep()
    slowprint("Masa pemerintahanmu berakhir pada 1453.", 0.08)
    slowprint("Walau singkat, era Rajasawardhana ditandai dengan konflik suksesi yang makin membesar.", 0.08)
    slowprint("Majapahit mulai memasuki masa perpecahan politik yang lebih dalam.", 0.08)
    sep()
    slowprint("ARC RAJASAWARDHANA SELESAI.", 0.08)


# ============================================================
#                     ARC BHRE PANDANSALAS
# ============================================================

def scene_pandansalas_opening():
    clear_screen()
    sep()
    slowprint("1466 M — Istana Majapahit masih dipenuhi bayang-bayang Perang Paregreg.", 0.08)
    slowprint("Kerajaan terpecah. Dua pusat kekuasaan — Barat & Timur — belum sepenuhnya pulih.", 0.08)
    slowprint("Di tengah kekacauan itu, seorang tokoh kuat tampil: Dyah Suraprabhawa,", 0.08)
    slowprint("penguasa Pandansalas, cicit Hayam Wuruk, pewaris sah garis kekuasaan Majapahit.", 0.08)
    sep()
    slowprint("Ia naik sebagai raja menurut Pararaton — namun tidak semua bangsawan menerimanya.", 0.08)
    slowprint("Beberapa menginginkan Bhre Kertabhumi sebagai raja. Majapahit kembali terbelah.", 0.08)
    sep()
    tampilkan_status()
    scene_pandansalas_awal()

# ============================================================
#                     PENGUATAN AWAL
# ============================================================

def scene_pandansalas_awal():
    slowprint("Langkah strategis apa yang kamu ambil di awal pemerintahan?", 0.08)
    print("1. Memperkuat legitimasi melalui istana & dewan Bhre")
    print("2. Mengamankan wilayah inti Majapahit (Wengker, Singasari, Tumapel)")
    print("3. Mengonsolidasi kekuatan ekonomi & memanggil saudagar pesisir")
    print("4. Kembali")
    
    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_pandansalas_legitimasi_awal()
    elif pilihan == "2":
        scene_pandansalas_wilayah_awal()
    elif pilihan == "3":
        scene_pandansalas_ekonomi_awal()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_pandansalas_awal()

def scene_pandansalas_legitimasi_awal():
    tampilkan_status()
    slowprint("Kamu mengundang seluruh Bhre ke istana. Kamu menegaskan garis keturunanmu.", 0.08)
    slowprint("Sebagian mendukungmu, namun kubu Kertabhumi tetap menolak.", 0.08)
    current_gamestate['diplomasi'] += 10
    current_gamestate['stabilisasi'] += 5
    scene_pandansalas_menu1()

def scene_pandansalas_wilayah_awal():
    tampilkan_status()
    slowprint("Kamu memperkuat daerah inti: Wengker, Janggala, dan Tumapel.", 0.08)
    slowprint("Ini meningkatkan kendalimu terhadap nadi Majapahit bagian barat.", 0.08)
    current_gamestate['militer'] += 8
    current_gamestate['stabilisasi'] += 6
    scene_pandansalas_menu1()

def scene_pandansalas_ekonomi_awal():
    tampilkan_status()
    slowprint("Para saudagar dari Tuban, Gresik, dan Canggu berkumpul mendukungmu.", 0.08)
    slowprint("Mereka menginginkan stabilitas & perlindungan barat dari ancaman Demak.", 0.08)
    current_gamestate['ekonomi'] += 12
    current_gamestate['diplomasi'] += 4
    scene_pandansalas_menu1()

# ============================================================
#        MENU KETEGANGAN — KUBU KERTABHUMI MENGUAT
# ============================================================

def scene_pandansalas_menu1():
    sep()
    tampilkan_status()
    slowprint("Di istana timur, Bhre Kertabhumi semakin populer. Para bangsawan muda mendukungnya.", 0.08)
    slowprint("Majapahit kembali terancam pecah menjadi dua pusat kekuasaan.", 0.08)
    sep()
    print("Apa responmu?")
    print("1. Mengirim utusan ke Kertabhumi untuk meredakan ketegangan")
    print("2. Memperkuat pertahanan barat dan pusat administrasi")
    print("3. Mengunjungi wilayah-wilayah agar rakyat mengakui kewenanganmu")
    print("4. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_pandansalas_ke_kertabhumi()
    elif pilihan == "2":
        scene_pandansalas_bangun_pertahanan()
    elif pilihan == "3":
        scene_pandansalas_kunjungan_wilayah()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_pandansalas_menu1()

def scene_pandansalas_ke_kertabhumi():
    tampilkan_status()
    slowprint("Kamu mengirim utusan dengan pesan damai.", 0.08)
    slowprint("Namun kubu Kertabhumi menolak tawaranmu — mereka yakin merekalah pewaris sah.", 0.08)
    current_gamestate['diplomasi'] -= 3
    current_gamestate['status_musuh_internal'] += 5
    scene_pandansalas_menu2()

def scene_pandansalas_bangun_pertahanan():
    tampilkan_status()
    slowprint("Benteng-benteng diperkuat, prajurit ditambah, dan pusat kota dijaga ketat.", 0.08)
    current_gamestate['militer'] += 10
    current_gamestate['stabilisasi'] += 5
    scene_pandansalas_menu2()

def scene_pandansalas_kunjungan_wilayah():
    tampilkan_status()
    slowprint("Kamu berkeliling Kadiri, Janggala, dan beberapa daerah pedalaman.", 0.08)
    slowprint("Dukungan rakyat meningkat, walau bangsawan timur tetap gelisah.", 0.08)
    current_gamestate['loyalitas'] += 10
    scene_pandansalas_menu2()

# ============================================================
#          PENENTUAN ARAH POLITIK BESAR (1471–1473)
# ============================================================

def scene_pandansalas_menu2():
    sep()
    tampilkan_status()
    slowprint("Ketegangan mencapai puncak di awal tahun 1470-an.", 0.08)
    slowprint("Kubu Kertabhumi melakukan konsolidasi di Daha.", 0.08)
    slowprint("Sementara itu, kamu harus menentukan arah Majapahit.", 0.08)
    sep()
    print("Apa strategi jangka panjangmu?")
    print("1. Mengunci kekuasaan Majapahit Barat — fokus birokrasi dan hukum")
    print("2. Menggalang dukungan para saudagar untuk menciptakan kekuatan ekonomi")
    print("3. Mengambil langkah kontroversial: menyatakan ‘raja tunggal Jawa’ dalam prasasti")
    print("4. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_pandansalas_birokrasi()
    elif pilihan == "2":
        scene_pandansalas_saudagar_2()
    elif pilihan == "3":
        scene_pandansalas_prasasti()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_pandansalas_menu2()

def scene_pandansalas_birokrasi():
    tampilkan_status()
    slowprint("Kamu memulihkan struktur pusat: pajak, undang-undang, dan jabatan tinggi kerajaan.", 0.08)
    current_gamestate['stabilisasi'] += 12
    current_gamestate['ekonomi'] += 5
    scene_pandansalas_krisis()

def scene_pandansalas_saudagar_2():
    tampilkan_status()
    slowprint("Dukungan kuat saudagar meningkatkan kekuatanmu melampaui para bangsawan.", 0.08)
    current_gamestate['ekonomi'] += 15
    current_gamestate['diplomasi'] += 5
    scene_pandansalas_krisis()

def scene_pandansalas_prasasti():
    tampilkan_status()
    slowprint("Kamu mengeluarkan sebuah prasasti penting yang menyatakan otoritasmu sebagai penguasa tunggal Jawa.", 0.08)
    slowprint("Keberanian politik ini memperkuat klaimmu — tetapi memprovokasi kubu Kertabhumi.", 0.08)
    current_gamestate['stabilisasi'] += 8
    current_gamestate['status_musuh_internal'] += 10
    scene_pandansalas_krisis()

# ============================================================
#               KRISIS AKHIR (1473–1474)
# ============================================================

def scene_pandansalas_krisis():
    sep()
    tampilkan_status()
    slowprint("1473 M — Kertabhumi semakin agresif. Pengaruhmu di istana mulai ditantang.", 0.08)
    slowprint("Para pejabat terpecah dua. Situasi Majapahit semakin rapuh.", 0.08)
    slowprint("Di tengah kegelisahan itu, kesehatanmu mulai menurun.", 0.08)
    sep()

    print("Apa tindakan terakhirmu sebagai penguasa Majapahit?")
    print("1. Memperkuat penerus agar stabilitas terjaga")
    print("2. Memusatkan kekuatan pada wilayah barat untuk bertahan")
    print("3. Menyerukan persatuan terakhir antara kedua kubu")
    print("4. Kembali")

    pilihan = ambil_input("> ")
    if pilihan == "1":
        scene_pandansalas_succession()
    elif pilihan == "2":
        scene_pandansalas_bertahan()
    elif pilihan == "3":
        scene_pandansalas_persatuan()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_pandansalas_krisis()

def scene_pandansalas_succession():
    tampilkan_status()
    slowprint("Kamu memilih penerus dengan hati-hati — namun perpecahan sudah terlanjur dalam.", 0.08)
    current_gamestate['stabilisasi'] += 10
    scene_pandansalas_final()

def scene_pandansalas_bertahan():
    tampilkan_status()
    slowprint("Kamu memperkuat Majapahit Barat hingga akhir hayatmu.", 0.08)
    current_gamestate['militer'] += 12
    scene_pandansalas_final()

def scene_pandansalas_persatuan():
    tampilkan_status()
    slowprint("Usahamu mempersatukan dua kubu gagal. Perbedaan terlalu besar.", 0.08)
    current_gamestate['diplomasi'] -= 5
    scene_pandansalas_final()

# ============================================================
#                       PENUTUP ARC
# ============================================================

def scene_pandansalas_final():
    clear_screen()
    sep()
    slowprint("1474 M — Dyah Suraprabhawa wafat.", 0.08)
    slowprint("Namanya tercatat dalam prasasti sebagai pemegang otoritas Jawa.", 0.08)
    slowprint("Walau masa pemerintahannya singkat, ia meninggalkan dampak besar bagi Majapahit.", 0.08)
    sep()
    slowprint("Setelah meninggalnya, perebutan kekuasaan kembali memuncak — hingga akhirnya runtuh.", 0.08)
    sep()
    slowprint("=== AKHIR ARC BHRE PANDANSALAS ===", 0.08)
    sep()
    ending()

# ============================================================
#                     BHRE KERTABHUMI ARC
#     (BRAWIJAYA V — Raja Majapahit Akhir Sebelum 1478)
# ============================================================

def scene_kertabhumi_opening():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1468 M — Situasi Majapahit genting.", 0.08)
    slowprint("Kamu adalah Bhre Kertabhumi, putra dari Wikramawardhana II.", 0.08)
    slowprint("Majapahit terbagi dua: Majapahit Barat dikuasai Girindrawardhana,", 0.08)
    slowprint("sementara kamu menguasai Majapahit Timur dan Trowulan.", 0.08)
    sep()
    slowprint("Para adipati pesisir semakin kuat… dan sebagian besar telah memeluk Islam.", 0.08)
    slowprint("Sementara kerajaan semakin lemah akibat perang saudara berulang.", 0.08)
    sep()

    scene_kertabhumi_start_choice()


def scene_kertabhumi_start_choice():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("Langkah awalmu sebagai penguasa Trowulan?")
    print("1. Rekonsiliasi dengan Girindrawardhana")
    print("2. Perkuat ekonomi melalui pelabuhan-pelabuhan")
    print("3. Dekati para Wali dan adipati Islam")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertabhumi_rekon()
    elif pilihan == "2":
        scene_kertabhumi_pesisir_trade()
    elif pilihan == "3":
        scene_kertabhumi_diplomasi_wali()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        print("Pilihan tidak valid.")
        scene_kertabhumi_start_choice()


def scene_kertabhumi_rekon():
    current_gamestate["stabilisasi"] += 10
    current_gamestate["loyalitas"] -= 5  # bangsawan Timur tidak suka
    tampilkan_status()

    slowprint("Kamu mencoba berdamai dengan Girindrawardhana.", 0.08)
    slowprint("Namun ia menolak dan menyatakan kamu pemberontak.", 0.08)
    sep()

    scene_kertabhumi_early_crisis()


def scene_kertabhumi_pesisir_trade():
    current_gamestate["ekonomi"] += 15
    current_gamestate["diplomasi"] += 5
    tampilkan_status()

    slowprint("Kamu memperkuat hubungan dengan Tuban, Gresik, dan Surabaya.", 0.08)
    slowprint("ekonomi tumbuh... tetapi mereka tidak sepenuhnya loyal.", 0.08)
    sep()

    scene_kertabhumi_early_crisis()


def scene_kertabhumi_diplomasi_wali():
    current_gamestate["diplomasi"] += 15
    current_gamestate["stabilisasi"] += 5
    tampilkan_status()

    slowprint("Kamu bertemu beberapa Wali demi menurunkan ketegangan politik.", 0.08)
    slowprint("Sebagian mendukungmu... sebagian lagi meragukan Majapahit yang melemah.", 0.08)
    sep()

    scene_kertabhumi_early_crisis()


# ============================================================
#                 KRISIS AWAL (1470–1474)
# ============================================================

def scene_kertabhumi_early_crisis():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1470–1474 M — Situasi semakin memburuk.", 0.08)
    slowprint("Banyak adipati pesisir bersiap memisahkan diri.", 0.08)
    sep()

    print("Apa langkahmu dalam menghadapi krisis ini?")
    print("1. Perkuat militer pusat Trowulan")
    print("2. Kirim misi diplomatik ke pesisir")
    print("3. Perketat kontrol pajak dan administrasi")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertabhumi_militer()
    elif pilihan == "2":
        scene_kertabhumi_diplomasi_pesisir()
    elif pilihan == "3":
        scene_kertabhumi_pajak()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_kertabhumi_early_crisis()


def scene_kertabhumi_militer():
    current_gamestate["militer"] += 15
    current_gamestate["ekonomi"] -= 5
    tampilkan_status()

    slowprint("militer diperkuat, namun kas kerajaan menipis.", 0.08)
    sep()

    scene_kertabhumi_preattack()


def scene_kertabhumi_diplomasi_pesisir():
    current_gamestate["diplomasi"] += 10
    current_gamestate["stabilisasi"] += 5
    tampilkan_status()

    slowprint("Sebagian pesisir luluh… namun Demak tetap waspada.", 0.08)
    sep()

    scene_kertabhumi_preattack()


def scene_kertabhumi_pajak():
    current_gamestate["ekonomi"] += 10
    current_gamestate["loyalitas"] -= 10
    tampilkan_status()

    slowprint("Pendapatan bertambah, tetapi banyak pejabat daerah menggerutu.", 0.08)
    sep()

    scene_kertabhumi_preattack()


# ============================================================
#               DEMAK MENINGKATKAN ANCAMAN (1475–1477)
# ============================================================

def scene_kertabhumi_preattack():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1475–1477 M — Demak semakin kuat di bawah Raden Patah.", 0.08)
    slowprint("Sebagian sejarawan menyebut ia putramu… sebagian menolak.", 0.08)
    slowprint("Yang pasti: Demak kini rival terbesar Majapahit.", 0.08)
    sep()

    print("Tanggapamu terhadap kebangkitan Demak?")
    print("1. Buat aliansi dagang")
    print("2. Perkuat pertahanan Trowulan")
    print("3. Serang lebih dulu (agresif)")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertabhumi_aliansi()
    elif pilihan == "2":
        scene_kertabhumi_fortify()
    elif pilihan == "3":
        scene_kertabhumi_agresif()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_kertabhumi_preattack()


def scene_kertabhumi_aliansi():
    current_gamestate["diplomasi"] += 10
    current_gamestate["ekonomi"] += 5
    tampilkan_status()

    slowprint("Upaya aliansi gagal. Demak sudah memutuskan jalur sendiri.", 0.08)
    sep()

    scene_kertabhumi_demak_attack()


def scene_kertabhumi_fortify():
    current_gamestate["militer"] += 10
    current_gamestate["stabilisasi"] += 5
    tampilkan_status()

    slowprint("Trowulan diperkuat… tapi ancaman pesisir makin besar.", 0.08)
    sep()

    scene_kertabhumi_demak_attack()


def scene_kertabhumi_agresif():
    current_gamestate["militer"] -= 10
    current_gamestate["stabilisasi"] -= 10
    tampilkan_status()

    slowprint("Serangan mendadak gagal. Demak makin bersatu melawanmu.", 0.08)
    sep()

    scene_kertabhumi_demak_attack()


# ============================================================
#             KEJATUHAN MAJAPAHIT (1478)
# ============================================================

def scene_kertabhumi_demak_attack():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1478 M — Pasukan gabungan Demak, Tuban, Gresik, Jepara,", 0.08)
    slowprint("dan wilayah pesisir lainnya menyerang Trowulan.", 0.08)
    sep()

    print("Pertahanan terakhir Majapahit. Strategimu?")
    print("1. Bertahan mati-matian di Trowulan")
    print("2. Mundur ke Daha untuk menyelamatkan garis keturunan")
    print("3. Negosiasi terakhir demi menghentikan serangan")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_kertabhumi_last_stand()
    elif pilihan == "2":
        scene_kertabhumi_retreat()
    elif pilihan == "3":
        scene_kertabhumi_negotiate_final()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_kertabhumi_demak_attack()


def scene_kertabhumi_last_stand():
    current_gamestate["militer"] += 5
    tampilkan_status()

    slowprint("Kamu memilih bertahan hingga akhir.", 0.08)
    slowprint("Namun Trowulan jatuh… dan kamu gugur sebagai raja Majapahit terakhir di pusat.", 0.08)
    sep()

    scene_kertabhumi_ending(True)


def scene_kertabhumi_retreat():
    current_gamestate["stabilisasi"] -= 10
    tampilkan_status()

    slowprint("Kamu mundur ke Daha, menyelamatkan dinasti agar tidak punah.", 0.08)
    slowprint("Namun Trowulan tetap jatuh ke tangan Demak.", 0.08)
    sep()

    scene_kertabhumi_ending(False)


def scene_kertabhumi_negotiate_final():
    current_gamestate["diplomasi"] -= 10
    tampilkan_status()

    slowprint("Demak menolak negosiasi. Perang tetap berlanjut.", 0.08)
    sep()

    scene_kertabhumi_last_stand()


# ============================================================
#                       PENUTUP ARC
# ============================================================

def scene_kertabhumi_ending(gugur_di_trowulan):
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    if gugur_di_trowulan:
        slowprint("Bhre Kertabhumi gugur saat pertahanan Trowulan runtuh.", 0.08)
    else:
        slowprint("Bhre Kertabhumi selamat di Daha, tetapi kehilangan ibu kota besarnya.", 0.08)

    slowprint("1478 M — Keruntuhan Majapahit pusat.", 0.08)
    slowprint("Majapahit masih berlanjut di Daha di bawah putramu,", 0.08)
    slowprint("tetapi era kejayaan resmi berakhir.", 0.08)
    sep()

    print(color("=== AKHIR ARC BHRE KERTABHUMI ===", KUNING))
    ending()

# ============================================================
#                     GIRINDRAWARDHANA ARC
#     (BRAWIJAYA VI — Penguasa Majapahit Setelah 1478)
# ============================================================

def scene_girindrawardhana_opening():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1478 M — Perang saudara mencapai puncaknya.", 0.08)
    slowprint("Kamu adalah Girindrawardhana Dyah Ranawijaya, penguasa Daha.", 0.08)
    slowprint("Pasukanmu baru saja mengalahkan Bhre Kertabhumi di Trowulan.", 0.08)
    sep()
    slowprint("Kamu mengklaim gelar Brawijaya VI, penerus tunggal Majapahit.", 0.08)
    slowprint("Namun musuh baru telah lahir: Demak di bawah Raden Patah.", 0.08)
    sep()

    scene_girin_start_choice()


def scene_girin_start_choice():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("Langkah pertama Girindrawardhana setelah merebut tahta?")
    print("1. Konsolidasi kekuasaan di Daha")
    print("2. Pulihkan birokrasi Majapahit")
    print("3. Rebut kembali dukungan pesisir")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_girin_konsolidasi()
    elif pilihan == "2":
        scene_girin_birokrasi()
    elif pilihan == "3":
        scene_girin_pesisir()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_girin_start_choice()


def scene_girin_konsolidasi():
    current_gamestate["stabilisasi"] += 15
    current_gamestate["loyalitas"] += 10
    tampilkan_status()

    slowprint("Daha diperkuat sebagai pusat baru Majapahit.", 0.08)
    slowprint("Para bangsawan mengakui kekuasaanmu.", 0.08)
    sep()

    scene_girin_early_reign()


def scene_girin_birokrasi():
    current_gamestate["stabilisasi"] += 10
    current_gamestate["ekonomi"] += 5
    tampilkan_status()

    slowprint("Kamu menata ulang pajak, ketentuan adat, dan jabatan pejabat istana.", 0.08)
    slowprint("Majapahit kembali berfungsi, walau tidak sekuat dulu.", 0.08)
    sep()

    scene_girin_early_reign()


def scene_girin_pesisir():
    current_gamestate["diplomasi"] += 10
    current_gamestate["stabilisasi"] -= 5   # Loyalis Timur membencimu
    tampilkan_status()

    slowprint("Kamu mencoba mengajak pesisir kembali bergabung.", 0.08)
    slowprint("Namun sebagian besar wilayah telah dipengaruhi Demak.", 0.08)
    sep()

    scene_girin_early_reign()


# ============================================================
#                   MASA AWAL PEMERINTAHAN
# ============================================================

def scene_girin_early_reign():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1479–1483 M — Majapahit di bawah Girindrawardhana stabil, tetapi kecil.", 0.08)
    slowprint("Daha berkembang, sementara Trowulan ditinggalkan terbengkalai.", 0.08)
    sep()

    print("Pusat kekuasaanmu sudah aman. Fokus apa selanjutnya?")
    print("1. Bangun militer untuk menghadapi Demak")
    print("2. Pulihkan hubungan dengan Bali, Blambangan, Sunda")
    print("3. Bangun ekonomi Daha agar menjadi kota dagang besar")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_girin_militer()
    elif pilihan == "2":
        scene_girin_diplomasi()
    elif pilihan == "3":
        scene_girin_ekonomi()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_girin_early_reign()


def scene_girin_militer():
    current_gamestate["militer"] += 15
    current_gamestate["ekonomi"] -= 5
    tampilkan_status()

    slowprint("Pasukan Daha diperkuat, persenjataan diperbarui.", 0.08)
    slowprint("Demak mulai berhitung ulang... tetapi tidak takut.", 0.08)
    sep()

    scene_girin_pre_conflict()


def scene_girin_diplomasi():
    current_gamestate["diplomasi"] += 15
    tampilkan_status()

    slowprint("Hubungan dengan Bali membaik, Blambangan mendukungmu.", 0.08)
    slowprint("Sunda menghormati legitimasi Majapahit namun tetap netral.", 0.08)
    sep()

    scene_girin_pre_conflict()


def scene_girin_ekonomi():
    current_gamestate["ekonomi"] += 15
    current_gamestate["loyalitas"] += 5
    tampilkan_status()

    slowprint("Daha menjadi pusat dagang sungai yang ramai.", 0.08)
    slowprint("Tetapi tanpa pesisir, ruang gerak ekonomimu terbatas.", 0.08)
    sep()

    scene_girin_pre_conflict()


# ============================================================
#          DEMAK MENANTANG KEKUASAAN MAJAPAHIT BARU
# ============================================================

def scene_girin_pre_conflict():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1485–1490 M — Demak berkembang menjadi negara Islam kuat.", 0.08)
    slowprint("Raden Patah menolak mengakui gelar Brawijaya VI padamu.", 0.08)
    slowprint("Ia menganggap dirinya pewaris sah Kertabhumi.", 0.08)
    sep()

    print("Bagaimana responmu terhadap klaim Demak?")
    print("1. Tantang Demak secara terbuka")
    print("2. Cari sekutu untuk mengimbangi Demak")
    print("3. Fokus memperkuat Daha dan menghindari konflik langsung")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_girin_tantang()
    elif pilihan == "2":
        scene_girin_sekutu()
    elif pilihan == "3":
        scene_girin_defensif()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_girin_pre_conflict()


def scene_girin_tantang():
    current_gamestate["stabilisasi"] -= 10
    tampilkan_status()

    slowprint("Kamu menolak klaim Demak dan menyatakan dirimu pewaris tunggal Majapahit.", 0.08)
    slowprint("Ketegangan meningkat drastis.", 0.08)
    sep()

    scene_girin_toward_war()


def scene_girin_sekutu():
    current_gamestate["diplomasi"] += 10
    slowprint("Bali dan Blambangan bersedia membantumu jika perang terjadi.", 0.08)
    sep()

    scene_girin_toward_war()


def scene_girin_defensif():
    current_gamestate["militer"] += 5
    current_gamestate["stabilisasi"] += 5
    tampilkan_status()

    slowprint("Kamu memperkuat benteng dan membangun garnisun sungai.", 0.08)
    sep()

    scene_girin_toward_war()


# ============================================================
#                   MENUJU KONFLIK TERBUKA
# ============================================================

def scene_girin_toward_war():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1490–1497 M — Serangan-serangan kecil dari pesisir terjadi.", 0.08)
    slowprint("Daha bertahan… tetapi tekanan terus meningkat.", 0.08)
    sep()

    print("Bagaimana kamu mengelola keadaan menjelang perang?")
    print("1. Serangan balik ke wilayah pesisir")
    print("2. diplomasi terakhir dengan Demak")
    print("3. Siapkan Daha untuk perang panjang")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_girin_serang_pesisir()
    elif pilihan == "2":
        scene_girin_diplomasi_terakhir()
    elif pilihan == "3":
        scene_girin_benteng()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_girin_toward_war()


def scene_girin_serang_pesisir():
    current_gamestate["militer"] += 10
    slowprint("Seranganmu sukses kecil, namun tidak menggoyahkan Demak.", 0.08)
    sep()

    scene_girin_major_war()


def scene_girin_diplomasi_terakhir():
    current_gamestate["diplomasi"] -= 10
    slowprint("Demak menolak berdamai. Perang tak terhindarkan.", 0.08)
    sep()

    scene_girin_major_war()


def scene_girin_benteng():
    current_gamestate["militer"] += 5
    current_gamestate["stabilisasi"] += 10
    slowprint("Daha diperkuat. Penduduk percaya padamu.", 0.08)
    sep()

    scene_girin_major_war()


# ============================================================
#                         PERANG BESAR
# ============================================================

def scene_girin_major_war():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1498–1500 M — Demak dan sekutunya menyerang Daha secara besar-besaran.", 0.08)
    slowprint("Pertempuran the Brantas meletus. Perang berlangsung lama dan berat.", 0.08)
    sep()

    print("Strategi perangmu?")
    print("1. Pertahanan total di Daha")
    print("2. Serangan balik melalui sungai Brantas")
    print("3. Mundur teratur ke Blambangan")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_girin_final_defense()
    elif pilihan == "2":
        scene_girin_counter()
    elif pilihan == "3":
        scene_girin_retreat()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_girin_major_war()


def scene_girin_final_defense():
    current_gamestate["militer"] += 5
    slowprint("Kamu bertahan mati-matian. Daha selamat… untuk sementara.", 0.08)
    sep()

    scene_girin_ending(False)


def scene_girin_counter():
    current_gamestate["militer"] += 10
    current_gamestate["ekonomi"] -= 10
    slowprint("Serangan balikmu berhasil memukul mundur Demak.", 0.08)
    slowprint("Namun sumber daya habis besar-besaran.", 0.08)
    sep()

    scene_girin_ending(False)


def scene_girin_retreat():
    current_gamestate["stabilisasi"] -= 15
    slowprint("Kamu mundur ke Blambangan. Daha jatuh ke tangan Demak.", 0.08)
    sep()

    scene_girin_ending(True)


# ============================================================
#                        AKHIR ARC
# ============================================================

def scene_girin_ending(jatuh):
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    if jatuh:
        slowprint("Daha jatuh. Majapahit di tangan Girindrawardhana berakhir.", 0.08)
    else:
        slowprint("Kamu mempertahankan Daha, tetapi Majapahit semakin melemah.", 0.08)

    slowprint("Sekitar 1500 M — Masa Girindrawardhana berakhir.", 0.08)
    slowprint("Setelahmu, Majapahit perlahan hilang dan digantikan kekuatan-kekuatan baru.", 0.08)
    sep()

    print(color("=== AKHIR ARC GIRINDRAWARDHANA ===", KUNING))
    ending()

# ============================================================
#                       PATIH UDARA ARC
#          (Penguasa Terakhir Majapahit — 1527 M)
# ============================================================

def scene_patih_opening():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1527 M — Majapahit sudah tinggal bayangan masa jayanya.", 0.08)
    slowprint("Kamu adalah Patih Udara, pemimpin terakhir di Daha.", 0.08)
    slowprint("Kekuasaanmu terancam Demak, yang dipimpin Raden Patah.", 0.08)
    slowprint("Wilayah pesisir hampir sepenuhnya dikuasai Demak, dan rakyat semakin gelisah.", 0.08)
    sep()

    scene_patih_initial_choice()


def scene_patih_initial_choice():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    print("Langkah pertama Patih Udara untuk menyelamatkan Majapahit?")
    print("1. Konsolidasi Daha dan istana")
    print("2. Persiapkan pasukan untuk perang besar")
    print("3. Negosiasi damai dengan Demak")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_patih_konsolidasi()
    elif pilihan == "2":
        scene_patih_militer()
    elif pilihan == "3":
        scene_patih_diplomasi()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_patih_initial_choice()


def scene_patih_konsolidasi():
    current_gamestate["stabilisasi"] += 10
    current_gamestate["loyalitas"] += 10
    tampilkan_status()

    slowprint("Kamu menguatkan istana Daha dan menenangkan bangsawan yang tersisa.", 0.08)
    slowprint("Rakyat masih setia, meski jumlah mereka menipis.", 0.08)
    sep()

    scene_patih_final_choice()


def scene_patih_militer():
    current_gamestate["militer"] += 15
    current_gamestate["ekonomi"] -= 5
    tampilkan_status()

    slowprint("Pasukan Majapahit dikerahkan ke sungai Brantas.", 0.08)
    slowprint("Namun jumlah musuh jauh lebih banyak.", 0.08)
    sep()

    scene_patih_final_choice()


def scene_patih_diplomasi():
    current_gamestate["diplomasi"] += 15
    current_gamestate["stabilisasi"] -= 5
    tampilkan_status()

    slowprint("Kamu mencoba mengirim utusan untuk berdamai dengan Demak.", 0.08)
    slowprint("Raden Patah menolak, menginginkan penggabungan wilayah secara penuh.", 0.08)
    sep()

    scene_patih_final_choice()


# ============================================================
#                    KONFLIK TERAKHIR
# ============================================================

def scene_patih_final_choice():
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    slowprint("1527 M — Demak melancarkan serangan terakhir ke Daha.", 0.08)
    sep()

    print("Bagaimana Patih Udara menghadapi serangan terakhir?")
    print("1. Pertahanan total di istana Daha")
    print("2. Serangan balik ke pesisir dan tambahkan garnisun")
    print("3. Evakuasi dan selamatkan keluarga kerajaan")
    print("4. Kembali")
    pilihan = ambil_input("> ")

    if pilihan == "1":
        scene_patih_final_defense()
    elif pilihan == "2":
        scene_patih_final_attack()
    elif pilihan == "3":
        scene_patih_final_evacuate()
    elif pilihan == "4":
        back_to_main_menu()
    else:
        scene_patih_final_choice()


def scene_patih_final_defense():
    current_gamestate["militer"] += 5
    current_gamestate["stabilisasi"] -= 10
    slowprint("Kamu bertahan mati-matian di Daha.", 0.08)
    slowprint("Namun Demak terlalu kuat, istana dikuasai, dan kerajaan runtuh.", 0.08)
    sep()

    scene_patih_ending(True)


def scene_patih_final_attack():
    current_gamestate["militer"] += 10
    current_gamestate["ekonomi"] -= 10
    slowprint("Serangan balik berhasil memukul mundur Demak sebentar.", 0.08)
    slowprint("Tetapi sumber daya habis, dan pasukan tidak cukup untuk mempertahankan kerajaan.", 0.08)
    sep()

    scene_patih_ending(True)


def scene_patih_final_evacuate():
    current_gamestate["stabilisasi"] -= 20
    current_gamestate["loyalitas"] -= 10
    slowprint("Kamu menyelamatkan keluarga kerajaan dan beberapa pejabat setia.", 0.08)
    slowprint("Daha ditinggalkan, Majapahit resmi runtuh.", 0.08)
    sep()

    scene_patih_ending(True)


# ============================================================
#                         AKHIR ARC
# ============================================================

def scene_patih_ending(runtuh):
    current_gamestate['lokasi'] = ''
    tampilkan_status()

    if runtuh:
        slowprint("1527 M — Majapahit runtuh setelah lebih dari 200 tahun kejayaan.", 0.08)
        slowprint("Patih Udara dikenang sebagai pemimpin terakhir yang setia pada tahta Majapahit.", 0.08)
    else:
        slowprint("Majapahit bertahan sejenak, namun tetap lemah dan kehilangan pengaruhnya.", 0.08)

    sep()
    print(color("=== AKHIR ARC PATIH UDARA ===", KUNING))
    ending()

# =======================================================
# =====================   MAIN   ========================
# =======================================================

def main() -> None:
    global current_gamestate, current_raja
    try:
        if os.name == 'nt':
            os.system('')  # enable ANSI di Windows
        opening_scene_global()
        main_menu()
    except KeyboardInterrupt:
        print("\n\nGame dihentikan oleh pengguna. Sampai jumpa!")
    except Exception as e:
        print(color(f"Terjadi kesalahan tak terduga: {e}", MERAH))
        try:
            with open("crash_state.json", "w", encoding="utf-8") as f:
                json.dump({
                    "raja": current_raja,
                    "state": current_gamestate
                }, f, ensure_ascii=False, indent=2)
            print(color("Game state disimpan ke crash_state.json untuk debugging.", KUNING))
        except Exception:
            pass

if __name__ == '__main__':
    main()
