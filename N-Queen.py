def print_board(board, n):
    for row in range(n):
        row_str = ""
        for col in range(n):
            if board[col] == row:
                row_str += "Q "
            else:
                row_str += ". "
        print(row_str)
    print("\n")

def is_safe(board, row, col):
    # Cek apakah ratu aman dari serangan ratu di kolom-kolom sebelumnya
    for i in range(col):
        # board[i] == row mengecek serangan dalam baris yang sama
        # abs(...) mengecek serangan dari arah diagonal
        if board[i] == row or abs(board[i] - row) == abs(i - col):
            return False
    return True

def solve_n_queens_util(board, col, n):
    # Base Case: Jika semua kolom sudah terisi ratu
    if col >= n:
        return True

    # Recursive Case: Coba tempatkan ratu di setiap baris pada kolom ini
    for row in range(n):
        if is_safe(board, row, col):
            board[col] = row  # Menempatkan ratu di posisi (row, col)
            
            # Panggil rekursi untuk maju ke kolom berikutnya
            if solve_n_queens_util(board, col + 1, n):
                return True
            
            # Backtrack: jika jalur ini tidak mengarah ke solusi, hapus ratu
            board[col] = -1

    return False

def n_queens():
    n = int(input("Masukkan ukuran papan (n): ")) # Meminta pengguna memasukkan ukuran papan
    board = [-1] * n
    
    if solve_n_queens_util(board, 0, n):
        print(f"Solusi untuk masalah {n}-Queens ditemukan:")
        print_board(board, n)
    else:
        print("Solusi tidak ditemukan.")

# Jalankan program:
n_queens()