import argparse
import time
import random
import statistics
import matplotlib.pyplot as plt


# --- פונקציות המיון שלנו ---

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr


def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        temp = arr[i]
        arr[i] = arr[min_index]
        arr[min_index] = temp
    return arr


def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = []
    middle = []
    right = []

    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)

    return quick_sort(left) + middle + quick_sort(right)


# --- פונקציה חדשה: יצירת מערך כמעט ממוין (לחלק ג' של המשימה) ---

def create_nearly_sorted_array(size, noise_percentage):
    # קודם כל נייצר מערך מסודר מ-1 ועד הגודל שביקשנו
    arr = list(range(1, size + 1))

    # נחשב כמה זוגות של מספרים אנחנו צריכים להחליף (לפי אחוז הרעש)
    num_swaps = int(size * (noise_percentage / 100.0))

    # נבצע את ההחלפות האקראיות
    for _ in range(num_swaps):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        # החלפה פשוטה
        temp = arr[i]
        arr[i] = arr[j]
        arr[j] = temp

    return arr


# --- ניהול הניסוי (התוכנית הראשית) ---

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-a', nargs='+', type=int, help="Algorithm IDs (1-5)")
    parser.add_argument('-s', nargs='+', type=int, help="Array sizes")
    parser.add_argument('-e', type=int, default=0, help="Experiment type")
    parser.add_argument('-r', type=int, default=1, help="Number of repetitions")

    args = parser.parse_args()

    algorithms = args.a if args.a else [1, 2, 5]
    sizes = args.s if args.s else [100, 500, 1000]
    repetitions = args.r if args.r > 1 else 3

    algo_names = {1: "Bubble Sort", 2: "Selection Sort", 5: "Quick Sort"}
    algo_funcs = {1: bubble_sort, 2: selection_sort, 5: quick_sort}

    results_avg = {1: [], 2: [], 5: []}

    print(f"מתחילים בניסוי מסוג: {args.e} (0=אקראי, 1=5% רעש, 2=20% רעש)")
    print("נא להמתין בזמן שהמחשב מודד זמנים...")

    for size in sizes:
        print(f"\n--- בודק מערך בגודל: {size} ---")

        for algo_id in algorithms:
            if algo_id not in algo_funcs:
                continue

            times_for_this_size = []

            for _ in range(repetitions):
                # כאן אנחנו בודקים איזה מערך לייצר לפי סוג הניסוי!
                if args.e == 1:
                    arr = create_nearly_sorted_array(size, 5)  # 5% רעש
                elif args.e == 2:
                    arr = create_nearly_sorted_array(size, 20)  # 20% רעש
                else:
                    arr = []
                    for _ in range(size):
                        arr.append(random.randint(1, 10000))  # אקראי לגמרי

                start_time = time.time()
                algo_funcs[algo_id](arr)
                end_time = time.time()

                times_for_this_size.append(end_time - start_time)

            avg_time = sum(times_for_this_size) / len(times_for_this_size)
            results_avg[algo_id].append(avg_time)
            std_dev = statistics.stdev(times_for_this_size) if len(times_for_this_size) > 1 else 0

            print(f"אלגוריתם {algo_names[algo_id]}: ממוצע = {avg_time:.4f} שניות (סטיית תקן: {std_dev:.4f})")

    # ציור הגרף
    for algo_id in algorithms:
        if algo_id in results_avg and len(results_avg[algo_id]) > 0:
            plt.plot(sizes, results_avg[algo_id], label=algo_names[algo_id], marker='o')

    plt.xlabel('Array size (n)')
    plt.ylabel('Runtime (seconds)')
    plt.grid(True)
    plt.legend()

    # בחירת שם הקובץ והכותרת לפי סוג הניסוי
    if args.e == 0:
        plt.title('Runtime Comparison (Random Arrays)')
        plt.savefig('result1.png')
        print("\nהגרף נשמר בהצלחה תחת result1.png!")
    elif args.e == 1:
        plt.title('Runtime Comparison (5% Noise)')
        plt.savefig('result2.png')
        print("\nהגרף נשמר בהצלחה תחת result2.png!")
    elif args.e == 2:
        plt.title('Runtime Comparison (20% Noise)')
        plt.savefig('result2.png')
        print("\nהגרף נשמר בהצלחה תחת result2.png!")

    plt.show()


if __name__ == "__main__":
    main()