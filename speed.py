# Morse Code Converter
# Clean, structured, and fully featured

# ANSI colors (WSL-safe)
RED = "\033[31m"
GREEN = "\033[32m"
CYAN = "\033[36m"
YELLOW = "\033[33m"
RESET = "\033[0m"

symbols = {
    "a": ".-",    "b": "-...",  "c": "-.-.",  "d": "-..",
    "e": ".",     "f": "..-.",  "g": "--.",   "h": "....",
    "i": "..",    "j": ".---",  "k": "-.-",   "l": ".-..",
    "m": "--",    "n": "-.",    "o": "---",   "p": ".--.",
    "q": "--.-",  "r": ".-.",   "s": "...",   "t": "-",
    "u": "..-",   "v": "...-",  "w": ".--",   "x": "-..-",
    "y": "-.--",  "z": "--..",

    "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..",
    "9": "----.", "0": "-----",

    ".": ".-.-.-",  ",": "--..--", "?": "..--..",
    "!": "-.-.--",  "/": "-..-.",  ":": "---...",
}

reverse = {v: k for k, v in symbols.items()}


def banner():
    print(CYAN + "MORSE CODE TOOL" + RESET)
    print(CYAN + "----------------" + RESET)


def encode(text):
    output = []
    for ch in text:
        if ch in symbols:
            code = symbols[ch]
            print(f"{YELLOW}{ch}{RESET} -> {GREEN}{code}{RESET}")
            output.append(code)
        else:
            print(f"{RED}{ch}{RESET} -> {RED}(ignored){RESET}")
            output.append("/")
    return " ".join(output)


def decode(code):
    parts = code.split()
    output = []
    for p in parts:
        if p in reverse:
            print(f"{GREEN}{p}{RESET} -> {YELLOW}{reverse[p]}{RESET}")
            output.append(reverse[p])
        else:
            print(f"{RED}{p}{RESET} -> {RED}?{RESET}")
            output.append("?")
    return "".join(output)


def main():
    banner()
    mode = input("encode (e) or decode (d): ").lower()

    if mode not in ["e", "d"]:
        print("invalid mode")
        return

    text = input("type: ").lower().strip()
    if not text:
        print("empty input")
        return

    if mode == "e":
        result = encode(text)
    else:
        result = decode(text)

    print("\nResult:")
    print(GREEN + result + RESET)

    save = input("save to file? (y/n): ").lower()
    if save == "y":
        with open("morse_output.txt", "w") as f:
            f.write(result)
        print("saved to morse_output.txt")


if __name__ == "__main__":
    main()
