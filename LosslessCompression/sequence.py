import random
import string
import collections
import math
import matplotlib.pyplot as plt

# ===== ТВОЇ ДАНІ =====
surname = "Гурєва"
student_number = 3
group_number = "536"

N_sequence = 100

# ===== 1 =====
list1 = ['1'] * student_number
list0 = ['0'] * (N_sequence - student_number)
seq1_list = list1 + list0
random.shuffle(seq1_list)
original_sequence_1 = ''.join(seq1_list)

# ===== 2 =====
surname_list = list(surname)
list0 = ['0'] * (N_sequence - len(surname_list))
original_sequence_2 = ''.join(surname_list + list0)

# ===== 3 =====
list_mix = surname_list + list0
random.shuffle(list_mix)
original_sequence_3 = ''.join(list_mix)

# ===== 4 =====
letters = list(surname) + list(group_number)
n_letters = len(letters)
n_repeats = N_sequence // n_letters
remainder = N_sequence % n_letters
seq4_list = letters * n_repeats + letters[:remainder]
original_sequence_4 = ''.join(seq4_list)

# ===== 5 =====
elements = list(surname[:2]) + list(group_number)
seq5_list = [random.choice(elements) for _ in range(N_sequence)]
original_sequence_5 = ''.join(seq5_list)

# ===== 6 =====
letters = list(surname[:2])
digits = list(group_number)

n_letters = int(0.7 * N_sequence)
n_digits = int(0.3 * N_sequence)

seq6_list = []
for _ in range(n_letters):
    seq6_list.append(random.choice(letters))
for _ in range(n_digits):
    seq6_list.append(random.choice(digits))

random.shuffle(seq6_list)
original_sequence_6 = ''.join(seq6_list)

# ===== 7 =====
elements = string.ascii_lowercase + string.digits
seq7_list = [random.choice(elements) for _ in range(N_sequence)]
original_sequence_7 = ''.join(seq7_list)

# ===== 8 =====
original_sequence_8 = '1' * N_sequence

# ===== ВСІ ПОСЛІДОВНОСТІ =====
original_sequences = [
    original_sequence_1,
    original_sequence_2,
    original_sequence_3,
    original_sequence_4,
    original_sequence_5,
    original_sequence_6,
    original_sequence_7,
    original_sequence_8
]

# ===== ЗБЕРЕЖЕННЯ =====
with open("sequence.txt", "w", encoding="utf-8") as f:
    for seq in original_sequences:
        f.write(seq + "\n")

results = []

with open("results_sequence.txt", "w", encoding="utf-8") as file:
    for i, sequence in enumerate(original_sequences):

        counts = collections.Counter(sequence)
        probability = {symbol: count / N_sequence for symbol, count in counts.items()}

        mean_probability = sum(probability.values()) / len(probability)

        equal = all(abs(prob - mean_probability) < 0.05 * mean_probability for prob in probability.values())

        uniformity = "рівна" if equal else "нерівна"

        entropy = -sum(p * math.log2(p) for p in probability.values())

        alphabet_size = len(set(sequence))

        if alphabet_size > 1:
            source_excess = 1 - entropy / math.log2(alphabet_size)
        else:
            source_excess = 1

        probability_str = ', '.join([f"{symbol}={prob:.4f}" for symbol, prob in probability.items()])

        file.write(f"\nПослідовність {i+1}\n")
        file.write(f"{sequence}\n")
        file.write(f"Алфавіт: {alphabet_size}\n")
        file.write(f"Ймовірності: {probability_str}\n")
        file.write(f"Ентропія: {entropy:.4f}\n")
        file.write(f"Надмірність: {source_excess:.4f}\n")
        file.write(f"Тип: {uniformity}\n")

        results.append([
            alphabet_size,
            round(entropy, 2),
            round(source_excess, 2),
            uniformity
        ])

# ===== ТАБЛИЦЯ =====
fig, ax = plt.subplots(figsize=(10, 5))

headers = ['Розмір алфавіту', 'Ентропія', 'Надмірність', 'Ймовірність']
rows = [f'Послідовність {i+1}' for i in range(8)]

ax.axis('off')

table = ax.table(
    cellText=results,
    colLabels=headers,
    rowLabels=rows,
    loc='center',
    cellLoc='center'
)

table.set_fontsize(12)
table.scale(1, 2)

plt.savefig("characteristics.png")
plt.show()