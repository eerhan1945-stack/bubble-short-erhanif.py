# Kelas Student
class Student:
    def __init__(self, name, score, age):
        self.name = name
        self.score = score
        self.age = age

    def __repr__(self):
        return f"Student(Name: {self.name}, Score: {self.score}, Age: {self.age})"


# Fungsi Bubble Sort untuk objek
def bubble_sort_objects(arr, key_attribute, order="ascending"):
    """
    Mengurutkan list objek menggunakan Bubble Sort.

    Parameter:
    arr            : list objek
    key_attribute  : atribut yang dijadikan dasar sorting
    order          : ascending / descending
    """

    n = len(arr)

    print(f"\n--- Bubble Sort berdasarkan '{key_attribute}' ({order}) ---")
    print("Data awal:")
    print(arr)
    print("-" * 60)

    # Loop utama
    for i in range(n - 1):

        swapped = False

        print(f"\nPass {i + 1}")

        # Loop perbandingan
        for j in range(n - i - 1):

            # Ambil nilai atribut
            val1 = getattr(arr[j], key_attribute)
            val2 = getattr(arr[j + 1], key_attribute)

            print(f"Membandingkan {val1} dan {val2}")

            should_swap = False

            # Ascending
            if order == "ascending":
                if val1 > val2:
                    should_swap = True

            # Descending
            elif order == "descending":
                if val1 < val2:
                    should_swap = True

            else:
                print("Order tidak valid!")
                return

            # Tukar data
            if should_swap:
                print("-> Tukar")
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
            else:
                print("-> Tidak Tukar")

        print("Hasil sementara:")
        print(arr)

        # Jika tidak ada pertukaran
        if not swapped:
            print("\nData sudah terurut.")
            break

    print("\n--- Sorting Selesai ---")
    print(arr)


# =========================
# Contoh Penggunaan
# =========================

students = [
    Student("Budi", 85, 18),
    Student("Andi", 70, 19),
    Student("Citra", 92, 18),
    Student("Dewi", 70, 20),
    Student("Eko", 88, 17)
]

# Sorting berdasarkan score descending
bubble_sort_objects(students, key_attribute="score", order="descending")

print("\n" + "=" * 70)

# Sorting berdasarkan nama ascending
bubble_sort_objects(students, key_attribute="name", order="ascending")

print("\n" + "=" * 70)

# Sorting berdasarkan umur ascending
bubble_sort_objects(students, key_attribute="age", order="ascending")