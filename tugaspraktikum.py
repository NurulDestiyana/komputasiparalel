import multiprocessing
import time
import os

# --- Fungsi Pekerja ---

def worker_function_process(nomor):
    """Fungsi pekerja untuk multiprocessing.Process."""
    pid = os.getpid()
    print(f"[{pid}] [Process] Tugas {nomor} sedang bekerja...")
    time.sleep(1) # Simulasikan beban kerja 1 detik
    print(f"[{pid}] [Process] Tugas {nomor} selesai.")

def worker_function_pool(nomor):
    """Fungsi pekerja untuk multiprocessing.Pool."""
    pid = os.getpid()
    time.sleep(1) # Simulasikan beban kerja 1 detik
    return f"[{pid}] [Pool] Tugas {nomor} selesai setelah 1 detik."

# --- Fungsi Utama untuk Setiap Metode ---

def run_with_process():
    print("-------------------------------------------------------")
    print("--- 1. TUGAS: MENGGUNAKAN multiprocessing.Process ---")
    print("-------------------------------------------------------")

    jumlah_tugas = 4
    proses_list = []

    # Membuat dan memulai proses secara manual
    for i in range(jumlah_tugas):
        p = multiprocessing.Process(target=worker_function_process, args=(i+1,))
        proses_list.append(p)
        p.start()  # Memulai eksekusi proses

    # Menunggu semua proses selesai
    for p in proses_list:
        p.join()

    print("\nSemua proses selesai dieksekusi oleh multiprocessing.Process.")

def run_with_pool():
    print("\n-------------------------------------------------------")
    print("--- 2. UJI: MENGGUNAKAN multiprocessing.Pool ---")
    print("-------------------------------------------------------")

    data_tugas = list(range(1, 9))  # Misal 8 tugas total

    for jumlah_worker in [1, 2, 4, 8, multiprocessing.cpu_count(), multiprocessing.cpu_count() + 2]:
        print(f"\nMenjalankan dengan {jumlah_worker} worker...")

        start = time.time()
        with multiprocessing.Pool(processes=jumlah_worker) as pool:
            hasil = pool.map(worker_function_pool, data_tugas)
        end = time.time()

        print(f"Waktu eksekusi: {end - start:.2f} detik")
        print("Hasil sebagian:", hasil[:2], "...")


# --- Blok Kontrol Wajib untuk Windows ---
if __name__ == '__main__':
    # Pastikan Python menggunakan metode 'spawn' di Windows secara default.
    # Tidak perlu setting eksplisit, tapi ini adalah tempat yang tepat untuk menjalankannya.

    run_with_process()
    run_with_pool()