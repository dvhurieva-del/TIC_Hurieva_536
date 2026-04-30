import ast
import math
import collections

# =========================
# 1. ЗЧИТУВАННЯ ДАНИХ
# =========================

with open("sequence.txt", "r") as file:
    original_sequences = ast.literal_eval(file.read())

# очищення рядків
original_sequences = [seq.strip() for seq in original_sequences]

# файл результатів (очищаємо)
with open("results_rle_lzw.txt", "w") as file:
    file.write("RESULTS\n\n")


# =========================
# 2. RLE КОДУВАННЯ
# =========================

def encode_rle(sequence):
    count = 1
    result = []

    for i, item in enumerate(sequence):
        if i == 0:
            continue

        if item == sequence[i - 1]:
            count += 1
        else:
            result.append((sequence[i - 1], count))
            count = 1

    result.append((sequence[len(sequence) - 1], count))

    encoded = []
    for item in result:
        encoded.append(f"{item[1]}{item[0]}")

    return "".join(encoded), result


# =========================
# 3. RLE ДЕКОДУВАННЯ
# =========================

def decode_rle(encoded_pairs):
    result = []

    for item in encoded_pairs:
        result.append(item[0] * item[1])

    return "".join(result)


# =========================
# 4. LZW КОДУВАННЯ
# =========================

def encode_lzw(sequence):

    dictionary = {chr(i): i for i in range(65536)}

    current = ""
    result = []
    total_bits = 0

    with open("results_rle_lzw.txt", "a") as file:

        for c in sequence:
            new_str = current + c

            if new_str in dictionary:
                current = new_str
            else:
                code = dictionary[current]
                result.append(code)

                # визначення кількості біт
                if code < 65536:
                    bits = 16
                else:
                    bits = math.ceil(math.log2(len(dictionary)))

                total_bits += bits

                file.write(f"Code: {code}, Element: {current}, Bits: {bits}\n")

                dictionary[new_str] = len(dictionary)
                current = c

        # останній елемент
        if current:
            code = dictionary[current]
            result.append(code)

            if code < 65536:
                bits = 16
            else:
                bits = math.ceil(math.log2(len(dictionary)))

            total_bits += bits

            file.write(f"Code: {code}, Element: {current}, Bits: {bits}\n")

    return result, total_bits


# =========================
# 5. ОСНОВНИЙ ЦИКЛ
# =========================

N_sequence = 100
BITS_PER_SYMBOL = 16

for idx, sequence in enumerate(original_sequences):

    with open("results_rle_lzw.txt", "a") as file:
        file.write(f"\n=== SEQUENCE {idx + 1} ===\n")

    # --- статистика ---
    counts = collections.Counter(sequence)
    probability = {symbol: count / N_sequence for symbol, count in counts.items()}
    entropy = -sum(p * math.log2(p) for p in probability.values())

    original_bits = len(sequence) * BITS_PER_SYMBOL

    with open("results_rle_lzw.txt", "a") as file:
        file.write(f"Sequence: {sequence}\n")
        file.write(f"Entropy: {round(entropy, 4)}\n")
        file.write(f"Original size (bits): {original_bits}\n")

    # =================
    # RLE
    # =================

    encoded_rle, pairs = encode_rle(sequence)
    decoded_rle = decode_rle(pairs)

    encoded_bits_rle = len(encoded_rle) * 16

    compression_ratio_rle = round(original_bits / encoded_bits_rle, 2)

    if compression_ratio_rle < 1:
        compression_ratio_rle = "-"

    with open("results_rle_lzw.txt", "a") as file:
        file.write("\n--- RLE ---\n")
        file.write(f"Encoded: {encoded_rle}\n")
        file.write(f"Decoded: {decoded_rle}\n")
        file.write(f"Size (bits): {encoded_bits_rle}\n")
        file.write(f"Compression ratio: {compression_ratio_rle}\n")

    # =================
    # LZW
    # =================

    encoded_lzw, lzw_bits = encode_lzw(sequence)

    compression_ratio_lzw = round(original_bits / lzw_bits, 2)

    with open("results_rle_lzw.txt", "a") as file:
        file.write("\n--- LZW ---\n")
        file.write(f"Encoded (codes): {encoded_lzw}\n")
        file.write(f"Size (bits): {lzw_bits}\n")
        file.write(f"Compression ratio: {compression_ratio_lzw}\n")