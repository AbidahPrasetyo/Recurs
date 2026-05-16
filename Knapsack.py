def knapsack_exact_weight(weights, target, n, current_subset):
    # Base Case 1: Target terpenuhi
    if target == 0:
        return True, current_subset
    
    # Base Case 2: Barang habis diperiksa atau target melebihi kapasitas
    if n == 0 or target < 0:
        return False, []
    
    # Rekursi Cabang 1: Masukkan barang indeks terakhir ke dalam knapsack
    found, subset = knapsack_exact_weight(
        weights, 
        target - weights[n-1], 
        n - 1, 
        current_subset + [weights[n-1]]
    )
    # Jika cabang 1 berhasil menemukan target persis, tidak perlu cek cabang ke 2
    if found:
        return True, subset
        
    # Rekursi Cabang 2: Jangan masukkan barang ke dalam knapsack (target berat tetap)
    return knapsack_exact_weight(weights, target, n - 1, current_subset)

def solve_knapsack():
    # Meminta input target berat dari pengguna
    try:
        target_weight = int(input("Masukkan target berat yang ingin dicapai (contoh: 30): "))
    except ValueError:
        print("Error: Input harus berupa angka bulat (integer). Program dihentikan.")
        return

    # Daftar barang yang tersedia
    items = [2, 5, 6, 9, 12, 14, 20]
    
    print(f"\nDaftar berat barang yang tersedia: {items}")
    print(f"Mencari kombinasi untuk target: {target_weight} pon...\n")
    
    # Fungsi dimulai dengan panjang keseluruhan array items
    found, subset = knapsack_exact_weight(items, target_weight, len(items), [])
    
    if found:
        print(f"Pencarian selesai. Target berat sebesar {target_weight} pon berhasil dicapai!")
        print(f"Kombinasi barang yang dimasukkan: {subset}")
    else:
        print(f"Tidak ada kombinasi yang beratnya sama persis dengan {target_weight} pon.")

# Jalankan program:
solve_knapsack()