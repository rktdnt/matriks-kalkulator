from __future__ import annotations


def read_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if value <= 0:
                print("Masukkan angka bulat positif.")
                continue
            return value
        except ValueError:
            print("Input tidak valid. Masukkan angka bulat.")


def read_matrix(name: str) -> list[list[float]]:
    print(f"\nInput matrix {name}")
    rows = read_int("Jumlah baris: ")
    cols = read_int("Jumlah kolom: ")

    matrix: list[list[float]] = []
    print("Masukkan setiap baris dipisahkan spasi (contoh: 1 2 3)")
    for i in range(rows):
        while True:
            raw = input(f"Baris {i + 1}: ").strip().split()
            if len(raw) != cols:
                print(f"Jumlah elemen harus {cols}.")
                continue
            try:
                row = [float(x) for x in raw]
                matrix.append(row)
                break
            except ValueError:
                print("Ada elemen yang bukan angka. Coba lagi.")
    return matrix


def print_matrix(matrix: list[list[float]], title: str = "Hasil") -> None:
    print(f"\n{title}:")
    for row in matrix:
        print(" ".join(f"{x:g}" for x in row))


def can_add_or_subtract(a: list[list[float]], b: list[list[float]]) -> bool:
    return len(a) == len(b) and len(a[0]) == len(b[0])


def add_matrix(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def subtract_matrix(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def multiply_matrix(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    rows_a, cols_a = len(a), len(a[0])
    rows_b, cols_b = len(b), len(b[0])
    if cols_a != rows_b:
        raise ValueError("Jumlah kolom A harus sama dengan jumlah baris B.")

    result = [[0.0 for _ in range(cols_b)] for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(cols_b):
            total = 0.0
            for k in range(cols_a):
                total += a[i][k] * b[k][j]
            result[i][j] = total
    return result


def transpose_matrix(a: list[list[float]]) -> list[list[float]]:
    return [list(col) for col in zip(*a)]


def minor_matrix(a: list[list[float]], row: int, col: int) -> list[list[float]]:
    return [r[:col] + r[col + 1 :] for idx, r in enumerate(a) if idx != row]


def determinant(a: list[list[float]]) -> float:
    n = len(a)
    if n != len(a[0]):
        raise ValueError("Determinan hanya untuk matrix persegi.")

    if n == 1:
        return a[0][0]
    if n == 2:
        return a[0][0] * a[1][1] - a[0][1] * a[1][0]

    det = 0.0
    for c in range(n):
        sign = -1 if c % 2 else 1
        det += sign * a[0][c] * determinant(minor_matrix(a, 0, c))
    return det


def menu() -> None:
    print("\n=== Kalkulator Matrix Python ===")
    print("1. Penjumlahan matrix")
    print("2. Pengurangan matrix")
    print("3. Perkalian matrix")
    print("4. Transpose matrix")
    print("5. Determinan matrix")
    print("6. Keluar")


def main() -> None:
    while True:
        menu()
        choice = input("Pilih menu (1-6): ").strip()

        if choice == "1":
            a = read_matrix("A")
            b = read_matrix("B")
            if not can_add_or_subtract(a, b):
                print("Ukuran matrix A dan B harus sama.")
                continue
            print_matrix(add_matrix(a, b), "Hasil Penjumlahan")

        elif choice == "2":
            a = read_matrix("A")
            b = read_matrix("B")
            if not can_add_or_subtract(a, b):
                print("Ukuran matrix A dan B harus sama.")
                continue
            print_matrix(subtract_matrix(a, b), "Hasil Pengurangan")

        elif choice == "3":
            a = read_matrix("A")
            b = read_matrix("B")
            try:
                print_matrix(multiply_matrix(a, b), "Hasil Perkalian")
            except ValueError as err:
                print(err)

        elif choice == "4":
            a = read_matrix("A")
            print_matrix(transpose_matrix(a), "Hasil Transpose")

        elif choice == "5":
            a = read_matrix("A")
            try:
                print(f"\nDeterminan: {determinant(a):g}")
            except ValueError as err:
                print(err)

        elif choice == "6":
            print("Selesai. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid. Pilih 1 sampai 6.")


if __name__ == "__main__":
    main()
