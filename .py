# check_frequency.py
# Simple frequency checker for values in a dictionary (one file)

def build_frequency_dict(items):
    """Build a frequency dictionary from a list of items."""
    freq = {}
    for v in items:
        freq[v] = freq.get(v, 0) + 1
    return freq

def check_value_frequency(value, freq_dict):
    """Return frequency of value if present, else 0."""
    return freq_dict.get(value, 0)

def main():
    # Example: a small dictionary (could be any test dictionary)
    data = ["apple", "banana", "apple", "orange", "banana", "apple", "grape"]
    freq = build_frequency_dict(data)

    print("Value frequency checker (single file)")
    value = input("Enter a value to check frequency: ").strip()
    count = check_value_frequency(value, freq)

    if count:
        print(f"'{value}' occurs {count} time(s) in the dataset.")
    else:
        print(f"'{value}' does not appear in the dataset.")

    print("\nFull frequencies:")
    for k, v in freq.items():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()
