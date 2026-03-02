from multiprocessing import Process, Queue
import numpy as np


def partial_matrix_add(start_row, end_row, A, B, q, pid):
    print(f"Process {pid} menghitung baris {start_row} sampai {end_row}")

    result_part = A[start_row:end_row] + B[start_row:end_row]

    # kirim hasil ke queue
    q.put((start_row, result_part))


if __name__ == "__main__":

    
    A = np.array([
        [1, 2],
        [3, 4],
        [5, 6],
        [7, 8]
    ])

    B = np.array([
        [10, 20],
        [30, 40],
        [50, 60],
        [70, 80]
    ])

    rows = A.shape[0]

   
    q = Queue()

    # Membagi pekerjaan menjadi 2 process (2 core)
    mid = rows // 2

    p1 = Process(target=partial_matrix_add,
                 args=(0, mid, A, B, q, 1))

    p2 = Process(target=partial_matrix_add,
                 args=(mid, rows, A, B, q, 2))

    
    p1.start()
    p2.start()

   
    p1.join()
    p2.join()

    # hasil
    result = np.zeros_like(A)

    for _ in range(2):
        start_row, part = q.get()
        result[start_row:start_row + len(part)] = part

    print("\nMatrix A:")
    print(A)

    print("\nMatrix B:")
    print(B)

    print("\nHasil Parallel Matrix Addition:")
    print(result)