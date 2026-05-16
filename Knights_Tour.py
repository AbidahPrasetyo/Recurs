def is_valid_move(board, row, col, n):
    # Valid jika berada di dalam papan dan petak belum dikunjungi (bernilai -1)
    return 0 <= row < n and 0 <= col < n and board[row][col] == -1

def get_degree(board, row, col, n, row_moves, col_moves):
    # Menghitung jumlah langkah valid selanjutnya dari posisi (row, col)
    count = 0
    for i in range(8):
        next_row = row + row_moves[i]
        next_col = col + col_moves[i]
        if is_valid_move(board, next_row, next_col, n):
            count += 1
    return count

def print_knight_tour(board, n):
    for row in range(n):
        print(" ".join(str(cell).rjust(2, ' ') for cell in board[row]))

def solve_knight_tour_util(board, curr_row, curr_col, move_i, row_moves, col_moves, n):
    # Base Case: Semua kotak sudah dikunjungi
    # (Karena kita mulai dari 1, maka selesai ketika move_i mencapai n*n + 1)
    if move_i == (n * n) + 1:
        return True
        
    # Kumpulkan semua kemungkinan langkah valid beserta "derajat" kelanjutannya
    next_moves = []
    for i in range(8):
        next_row = curr_row + row_moves[i]
        next_col = curr_col + col_moves[i]
        
        if is_valid_move(board, next_row, next_col, n):
            # Cek ada berapa kemungkinan langkah dari petak tersebut (Warnsdorff's heuristic)
            degree = get_degree(board, next_row, next_col, n, row_moves, col_moves)
            next_moves.append((degree, next_row, next_col))
    
    # Urutkan berdasarkan derajat terkecil (pilih rute yang pilihan ke depannya paling sedikit)
    next_moves.sort(key=lambda x: x[0])
    
    # Coba langkah-langkah yang sudah diurutkan (Backtracking)
    for degree, next_row, next_col in next_moves:
        board[next_row][next_col] = move_i # Lakukan langkah
        
        # Rekursi ke langkah selanjutnya
        if solve_knight_tour_util(board, next_row, next_col, move_i + 1, row_moves, col_moves, n):
            return True
            
        # Batalkan langkah jika tidak berujung pada solusi penuh
        board[next_row][next_col] = -1
        
    return False

def knight_tour():
    n = int(input("Masukkan ukuran papan catur (misal 8): "))
    board = [[-1 for _ in range(n)] for _ in range(n)]
    
    start_row = int(input(f"Masukkan baris awal kuda (0-{n-1}): "))
    start_col = int(input(f"Masukkan kolom awal kuda (0-{n-1}): "))
    
    # 8 Kemungkinan arah gerak kuda (kombinasi baris dan kolom)
    row_moves = [2, 1, -1, -2, -2, -1, 1, 2]
    col_moves = [1, 2, 2, 1, -1, -2, -2, -1]
    
    # Inisialisasi awal diganti menjadi 1 agar lebih mudah dibaca
    board[start_row][start_col] = 1 
    
    # Pencarian dimulai dari langkah ke-2
    if solve_knight_tour_util(board, start_row, start_col, 2, row_moves, col_moves, n):
        print("\nDaftar langkah penyelesaian Tur Kuda:")
        print_knight_tour(board, n)
    else:
        print("\nTidak ada solusi penyelesaian dari posisi tersebut.")

# Jalankan program:
knight_tour()