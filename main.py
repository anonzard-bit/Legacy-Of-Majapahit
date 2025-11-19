import time
import sys

def sep():
    print("=" * 45)

def slowprint(text, delay=0.15):
    for char in text:
        print(char, end="")
        sys.stdout.flush()
        time.sleep(delay)
    print()

def opening():
    sep()
    print("                 LEGACY OF MAJAPAHIT")
    print("        PENULISAN ULANG SEJARAH ADA DITANGANMU")
    sep()
    slowprint("Angin membawa kabar tentang sebuah negeri besar...")
    slowprint("Majapahit berdiri megah.")
    slowprint("Majapahit berdiri megah.")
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

def pilih_raja():
    sep()
    print("PILIH PERIODE RAJA:\n")

    raja_list = {
        "1": {
            "nama": "Raden Wijaya (1293–1309)",
            "desc": "Pendiri Majapahit.",
            "benefit": "DIP +10%, MIL +15%",
            "stats": "ECO 5 | MIL 6 | STB 5 | DIP 5 | MOR 6",
            "krisis": "Invasi Mongol.",
            "opening": "Dari hutan Tarik, kau memulai awal Majapahit.",
        },
    }

    for k, v in raja_list.items():
        print(f"{k}. {v['nama']} — {v['desc']}")

    sep()
    pilihan = input("Pilih raja: ")

    if pilihan in raja_list:
        r = raja_list[pilihan]
        sep()
        print(f"RAJA TERPILIH: {r['nama']}")
        sep()
        print(r["desc"])
        sep()
    else:
        print("Pilihan tidak valid!")

opening()
pilih_raja()
