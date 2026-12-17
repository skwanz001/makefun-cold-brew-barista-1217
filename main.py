import os

ENTRY = (
    "Add 120g coarse breadcrumb coffee (sift fines, bitter dust) "
    "+ 960g cold water (1:8) to jar. Stir 10s, cover, fridge 16h. "
    "Paper-filter, never squeeze. Dilute 1:1 with water on ice."
)


def main():
    # 1:8 concentrate, diluted 1:1; sifting fines removes bitter dust.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
