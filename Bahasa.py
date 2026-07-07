"""
=====================================================================
 PROGRAM: Pencarian Kata Kamus Bahasa Bugis - Indonesia
          Menggunakan Algoritma Genetika (Genetic Algorithm)
 Tugas   : Implementasi Algoritma Evolusioner
=====================================================================

Komponen GA yang diimplementasikan:
1. Kromosom      : String acak sepanjang kata target
2. Fitness       : (jumlah karakter cocok pada posisi sama) / panjang kata
3. Seleksi       : Roulette Wheel Selection
4. Crossover     : Single-Point Crossover (dengan probabilitas Pc)
5. Mutasi        : Random Character Mutation (dengan probabilitas Pm)
=====================================================================
"""

import random
import string

# =====================================================================
# 1. DATASET KAMUS BAHASA BUGIS -> INDONESIA
# =====================================================================
KAMUS = {
    "aga": "apa",
    "kareba": "kabar",
    "macca": "pintar",
    "magello": "bagus/cantik",
    "pada": "sama",
    "maega": "banyak",
    "melau": "minta",
    "nasaba": "sebab",
    "sulesana": "bijaksana",
    "sipatokkong": "saling mendukung",
}

# =====================================================================
# 2. PARAMETER ALGORITMA GENETIKA
# =====================================================================
GENES = string.ascii_lowercase      # Himpunan gen yang mungkin muncul (a-z)
POPULATION_SIZE = 20                # Ukuran populasi (N) untuk menjalankan program (menu 3-9)
PC = 0.7                            # Crossover Rate (Pc)
PM = 0.1                            # Mutation Rate (Pm)
MAX_GENERATION = 300                # Batas maksimum generasi
# Catatan: Pada BAB Perhitungan Manual (laporan), digunakan N=4 agar
# perhitungan mudah ditelusuri dan disalin ke laporan. Nilai N=20 di sini
# dipakai supaya program benar-benar dapat menemukan solusi saat dijalankan.

# =====================================================================
# 3. STATE / MEMORI GLOBAL PROGRAM
#    (dipakai supaya menu 4-9 bisa saling menampilkan hasil tahap
#     sebelumnya secara berurutan dan mudah di-screenshot)
# =====================================================================
state = {
    "target_word": None,       # Kata Bugis yang menjadi target pencarian
    "population": [],          # Populasi individu saat ini (generasi berjalan)
    "fitness": [],             # Nilai fitness populasi saat ini
    "mating_pool": [],         # Hasil seleksi roulette (calon induk)
    "children": [],            # Hasil crossover (sebelum mutasi)
    "mutated": [],             # Hasil mutasi (calon generasi baru)
    "generation": 0,           # Nomor generasi saat ini
}


# =====================================================================
# FUNGSI-FUNGSI INTI ALGORITMA GENETIKA
# =====================================================================

def generate_individual(length):
    """Membuat satu kromosom (string) acak sepanjang `length`."""
    return "".join(random.choice(GENES) for _ in range(length))


def generate_population(size, length):
    """Membuat populasi awal berisi `size` individu acak."""
    return [generate_individual(length) for _ in range(size)]


def calculate_fitness(individual, target):
    """
    Fitness = (jumlah karakter yang cocok pada posisi yang sama) / panjang string
    Nilai fitness berkisar 0 (tidak ada yang cocok) s.d. 1 (identik / solusi ditemukan)
    """
    matches = sum(1 for a, b in zip(individual, target) if a == b)
    return matches / len(target)


def hitung_semua_fitness(population, target):
    return [calculate_fitness(ind, target) for ind in population]


def roulette_wheel_selection(population, fitness_values, verbose=True):
    """
    Roulette Wheel Selection:
    1. Hitung total fitness
    2. Hitung probabilitas tiap individu = fitness_i / total_fitness
    3. Hitung probabilitas kumulatif
    4. Undi bilangan acak r dalam [0,1]
    5. Individu terpilih adalah individu pertama yang nilai kumulatifnya >= r
    """
    total_fitness = sum(fitness_values)
    n = len(population)

    # Antisipasi jika seluruh fitness = 0 (probabilitas dibuat merata)
    if total_fitness == 0:
        probs = [1 / n] * n
    else:
        probs = [f / total_fitness for f in fitness_values]

    cumulative = []
    kum = 0
    for p in probs:
        kum += p
        cumulative.append(kum)

    if verbose:
        print("\n--- PROSES SELEKSI ROULETTE WHEEL ---")
        print(f"{'Individu':<15}{'Fitness':<10}{'Probabilitas':<15}{'Kumulatif':<12}")
        for i in range(n):
            print(f"{population[i]:<15}{fitness_values[i]:<10.4f}{probs[i]:<15.4f}{cumulative[i]:<12.4f}")

    mating_pool = []
    log_pemilihan = []
    for _ in range(n):
        r = random.random()
        terpilih = population[0]
        for i in range(n):
            if r <= cumulative[i]:
                terpilih = population[i]
                break
        mating_pool.append(terpilih)
        log_pemilihan.append((r, terpilih))

    if verbose:
        print("\nHasil undian bilangan acak (r) dan induk yang terpilih:")
        for i, (r, ind) in enumerate(log_pemilihan, start=1):
            print(f"  Undian ke-{i}: r = {r:.4f}  ->  Terpilih = '{ind}'")
        print(f"\nMating Pool (calon induk): {mating_pool}")

    return mating_pool


def single_point_crossover(mating_pool, pc, verbose=True):
    """
    Single-Point Crossover:
    - Pasangan induk diambil 2 demi 2 dari mating pool
    - Dengan probabilitas Pc, tentukan 1 titik potong acak (1 s.d panjang-1)
    - Tukar potongan gen setelah titik potong antar kedua induk
    - Jika tidak crossover (r >= Pc), anak = salinan induk
    """
    children = []
    if verbose:
        print("\n--- PROSES CROSSOVER (SINGLE-POINT) ---")
        print(f"Crossover Rate (Pc) = {pc}")

    for i in range(0, len(mating_pool) - 1, 2):
        p1 = mating_pool[i]
        p2 = mating_pool[i + 1]
        r = random.random()

        if verbose:
            print(f"\nPasangan Induk {i//2 + 1}: '{p1}' & '{p2}'  (r = {r:.4f})")

        if r < pc:
            length = len(p1)
            cut = random.randint(1, length - 1)
            c1 = p1[:cut] + p2[cut:]
            c2 = p2[:cut] + p1[cut:]
            if verbose:
                print(f"  -> Crossover TERJADI pada titik potong indeks ke-{cut}")
                print(f"     Induk1 : {p1[:cut]} | {p1[cut:]}")
                print(f"     Induk2 : {p2[:cut]} | {p2[cut:]}")
                print(f"     Anak1  = '{p1[:cut]}' + '{p2[cut:]}' = '{c1}'")
                print(f"     Anak2  = '{p2[:cut]}' + '{p1[cut:]}' = '{c2}'")
        else:
            c1, c2 = p1, p2
            if verbose:
                print("  -> Crossover TIDAK terjadi (r >= Pc), anak = salinan induk")

        children.append(c1)
        children.append(c2)

    # Jika ukuran populasi ganjil, individu terakhir langsung diteruskan
    if len(mating_pool) % 2 == 1:
        children.append(mating_pool[-1])

    if verbose:
        print(f"\nHasil akhir Children (sebelum mutasi): {children}")

    return children


def mutation(children, pm, verbose=True):
    """
    Random Character Mutation:
    Setiap gen (karakter) pada tiap anak memiliki peluang Pm untuk
    diganti dengan karakter acak lain dari himpunan GENES.
    """
    mutated_population = []
    if verbose:
        print("\n--- PROSES MUTASI ---")
        print(f"Mutation Rate (Pm) = {pm}")

    for idx, child in enumerate(children, start=1):
        genes = list(child)
        mutasi_terjadi = []
        for i in range(len(genes)):
            r = random.random()
            if r < pm:
                gen_lama = genes[i]
                gen_baru = random.choice(GENES)
                genes[i] = gen_baru
                mutasi_terjadi.append((i, gen_lama, gen_baru, r))

        hasil = "".join(genes)
        mutated_population.append(hasil)

        if verbose:
            print(f"\nAnak ke-{idx}: '{child}'")
            if mutasi_terjadi:
                for (i, lama, baru, r) in mutasi_terjadi:
                    print(f"  Mutasi pada indeks {i}: r={r:.4f} < Pm -> '{lama}' diganti menjadi '{baru}'")
                print(f"  Hasil setelah mutasi : '{hasil}'")
            else:
                print("  Tidak ada gen yang bermutasi (semua r >= Pm)")
                print(f"  Hasil setelah mutasi : '{hasil}' (tetap sama)")

    if verbose:
        print(f"\nPopulasi baru (calon Generasi berikutnya): {mutated_population}")

    return mutated_population


def cetak_tabel_populasi(population, fitness_values, target, judul="POPULASI"):
    print(f"\n--- {judul} ---")
    print(f"Target : '{target}'")
    print(f"{'No':<5}{'Kromosom':<15}{'Fitness':<10}{'Keterangan':<20}")
    for i, (ind, fit) in enumerate(zip(population, fitness_values), start=1):
        ket = "TARGET DITEMUKAN!" if ind == target else ""
        print(f"{i:<5}{ind:<15}{fit:<10.4f}{ket:<20}")


# =====================================================================
# FUNGSI-FUNGSI MENU (opsi 1 - 10)
# =====================================================================

def menu_1_tampilkan_kamus():
    print("\n=========================================")
    print("        KAMUS BAHASA BUGIS - INDONESIA")
    print("=========================================")
    print(f"{'No':<5}{'Bahasa Bugis':<20}{'Bahasa Indonesia':<20}")
    print("-" * 45)
    for i, (bugis, indo) in enumerate(KAMUS.items(), start=1):
        print(f"{i:<5}{bugis:<20}{indo:<20}")
    print("-" * 45)


def menu_2_cari_kata():
    print("\n=========================================")
    print("       PILIH KATA TARGET (BAHASA BUGIS)")
    print("=========================================")
    daftar_kata = list(KAMUS.keys())
    for i, kata in enumerate(daftar_kata, start=1):
        print(f"{i}. {kata} ({KAMUS[kata]})")

    pilihan = input("\nMasukkan nomor atau ketik kata Bugis target: ").strip().lower()

    target = None
    if pilihan.isdigit() and 1 <= int(pilihan) <= len(daftar_kata):
        target = daftar_kata[int(pilihan) - 1]
    elif pilihan in KAMUS:
        target = pilihan
    else:
        print("Kata tidak ditemukan dalam kamus! Silakan coba lagi.")
        return

    # Reset seluruh state GA untuk target baru
    state["target_word"] = target
    state["population"] = generate_population(POPULATION_SIZE, len(target))
    state["fitness"] = hitung_semua_fitness(state["population"], target)
    state["mating_pool"] = []
    state["children"] = []
    state["mutated"] = []
    state["generation"] = 0

    print(f"\nKata target berhasil diatur -> '{target}' (artinya: {KAMUS[target]})")
    print(f"Panjang kromosom : {len(target)} karakter")
    print("Populasi awal (Generasi ke-0) telah dibangkitkan secara acak:")
    cetak_tabel_populasi(state["population"], state["fitness"], target, judul="POPULASI AWAL (GENERASI 0)")


def _pastikan_target_ada():
    if state["target_word"] is None:
        print("\n[!] Anda belum memilih kata target. Silakan pilih menu 2 terlebih dahulu.")
        return False
    return True


def menu_3_jalankan_ga():
    if not _pastikan_target_ada():
        return

    target = state["target_word"]
    population = state["population"]
    print("\n=========================================")
    print("     MENJALANKAN ALGORITMA GENETIKA (FULL)")
    print("=========================================")
    print(f"Target        : '{target}'  ({KAMUS[target]})")
    print(f"Ukuran Populasi : {POPULATION_SIZE} | Pc = {PC} | Pm = {PM} | Maks Generasi = {MAX_GENERATION}")

    fitness_values = hitung_semua_fitness(population, target)
    generasi = 0
    ditemukan = False

    while generasi < MAX_GENERATION:
        best_fit = max(fitness_values)
        best_ind = population[fitness_values.index(best_fit)]
        print(f"\nGenerasi {generasi:<4} | Fitness Terbaik = {best_fit:.4f} | Individu Terbaik = '{best_ind}'")

        if best_fit == 1.0:
            ditemukan = True
            break

        mating_pool = roulette_wheel_selection(population, fitness_values, verbose=False)
        children = single_point_crossover(mating_pool, PC, verbose=False)
        mutated = mutation(children, PM, verbose=False)

        population = mutated
        fitness_values = hitung_semua_fitness(population, target)
        generasi += 1

        # simpan state agar bisa dilihat lewat menu 4-9 setelah run
        state["population"] = population
        state["fitness"] = fitness_values
        state["mating_pool"] = mating_pool
        state["children"] = children
        state["mutated"] = mutated
        state["generation"] = generasi

    print("\n=========================================")
    if ditemukan:
        print(f"HASIL: Target '{target}' DITEMUKAN pada Generasi ke-{generasi}!")
    else:
        print(f"HASIL: Target belum ditemukan setelah {MAX_GENERATION} generasi.")
        best_fit = max(fitness_values)
        best_ind = population[fitness_values.index(best_fit)]
        print(f"Individu terbaik : '{best_ind}' dengan fitness {best_fit:.4f}")
    print("=========================================")


def menu_4_tampilkan_populasi():
    if not _pastikan_target_ada():
        return
    cetak_tabel_populasi(
        state["population"], state["fitness"], state["target_word"],
        judul=f"POPULASI SAAT INI (GENERASI {state['generation']})"
    )


def menu_5_hasil_fitness():
    if not _pastikan_target_ada():
        return
    target = state["target_word"]
    population = state["population"]
    print(f"\n--- PERHITUNGAN FITNESS (Generasi {state['generation']}) ---")
    print("Rumus: Fitness = (jumlah karakter cocok) / (panjang string)")
    print(f"Target: '{target}'\n")
    fitness_values = []
    for i, ind in enumerate(population, start=1):
        matches = [ '1' if a == b else '0' for a, b in zip(ind, target)]
        n_match = matches.count('1')
        fit = n_match / len(target)
        fitness_values.append(fit)
        print(f"Individu {i}: '{ind}'")
        print(f"  Perbandingan posisi : {' '.join(list(ind))}  vs  {' '.join(list(target))}")
        print(f"  Cocok/Tidak         : {' '.join(matches)}  (Total cocok = {n_match})")
        print(f"  Fitness = {n_match}/{len(target)} = {fit:.4f}\n")

    state["fitness"] = fitness_values


def menu_6_seleksi_roulette():
    if not _pastikan_target_ada():
        return
    if not state["fitness"]:
        print("[!] Hitung fitness terlebih dahulu lewat menu 5.")
        return
    mating_pool = roulette_wheel_selection(state["population"], state["fitness"], verbose=True)
    state["mating_pool"] = mating_pool


def menu_7_crossover():
    if not _pastikan_target_ada():
        return
    if not state["mating_pool"]:
        print("[!] Lakukan seleksi roulette terlebih dahulu lewat menu 6.")
        return
    children = single_point_crossover(state["mating_pool"], PC, verbose=True)
    state["children"] = children


def menu_8_mutasi():
    if not _pastikan_target_ada():
        return
    if not state["children"]:
        print("[!] Lakukan crossover terlebih dahulu lewat menu 7.")
        return
    mutated = mutation(state["children"], PM, verbose=True)
    state["mutated"] = mutated


def menu_9_generasi_baru():
    if not _pastikan_target_ada():
        return
    if not state["mutated"]:
        print("[!] Lakukan mutasi terlebih dahulu lewat menu 8.")
        return

    target = state["target_word"]
    new_population = state["mutated"]
    new_fitness = hitung_semua_fitness(new_population, target)

    state["population"] = new_population
    state["fitness"] = new_fitness
    state["generation"] += 1
    state["mating_pool"] = []
    state["children"] = []
    state["mutated"] = []

    cetak_tabel_populasi(
        new_population, new_fitness, target,
        judul=f"GENERASI KE-{state['generation']} (HASIL EVALUASI AKHIR)"
    )

    if max(new_fitness) == 1.0:
        print(f"\n>>> Target '{target}' telah DITEMUKAN pada Generasi ke-{state['generation']}! <<<")


# =====================================================================
# PROGRAM UTAMA (MENU LOOP)
# =====================================================================

def tampilkan_menu():
    print("\n===================================================")
    print("      APLIKASI GA - KAMUS BAHASA DAERAH BUGIS")
    print("===================================================")
    if state["target_word"]:
        print(f"  Target aktif  : '{state['target_word']}' ({KAMUS[state['target_word']]})")
        print(f"  Generasi saat ini : {state['generation']}")
    print("---------------------------------------------------")
    print("1. Tampilkan Kamus")
    print("2. Cari Kata (Tentukan Target GA)")
    print("3. Jalankan Algoritma Genetika (Full)")
    print("4. Tampilkan Populasi")
    print("5. Hasil Fitness")
    print("6. Seleksi Roulette")
    print("7. Cross Over")
    print("8. Mutasi")
    print("9. Generasi Baru")
    print("10. Keluar")
    print("===================================================")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-10): ").strip()

        if pilihan == "1":
            menu_1_tampilkan_kamus()
        elif pilihan == "2":
            menu_2_cari_kata()
        elif pilihan == "3":
            menu_3_jalankan_ga()
        elif pilihan == "4":
            menu_4_tampilkan_populasi()
        elif pilihan == "5":
            menu_5_hasil_fitness()
        elif pilihan == "6":
            menu_6_seleksi_roulette()
        elif pilihan == "7":
            menu_7_crossover()
        elif pilihan == "8":
            menu_8_mutasi()
        elif pilihan == "9":
            menu_9_generasi_baru()
        elif pilihan == "10":
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("\n[!] Pilihan tidak valid. Masukkan angka 1-10.")

        input("\nTekan ENTER untuk kembali ke menu...")


if __name__ == "__main__":
    main()