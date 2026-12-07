import os

THESIS_PARTS = [
    "Bitcoin reclaims $50,000 tomorrow",
    "as the quantum-encryption panic that crashed it to $40,800 unwinds",
    "and buyers chase the breakout through the $48,767 double ceiling.",
]

TARGET = "$50,000"
INVALIDATION_LEVEL = "$45,850"

INVALIDATION = "The call is dead on a daily close below $45,850."


def build_call():
    thesis = " ".join(THESIS_PARTS)
    return thesis + " " + INVALIDATION


def check_call(text):
    assert text.count(".") == 2, "call must be exactly two sentences"
    assert TARGET in text and INVALIDATION_LEVEL in text, "target and invalidation must be present"
    assert 100 < len(text) < 1000, "call must be a short program output"
    return text


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    call = check_call(build_call())
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(call + "\n")


if __name__ == "__main__":
    main()
