from StringWordsHW import *

if __name__ == '__main__':
    while True:
        data = combine_texts()
        context = int(input("How large of a window (context size) ").strip() or "3")
        temp = float(input("What temperature  ").strip() or "0.5")
        length = int(input("How many words to generate? ").strip() or "300")

        rule = makerule(data, context)
        stats = countrules(rule)
        string = makestring(stats, length, temp)
        print("\n--- Generated Text ---\n")
        print(string)
        print("\n----------------------\n")

        again = input("Generate again? (y/n): ").strip().lower()
        if again != 'y':
            break
