# tokenizer_probe.py  (Week 1 studio, Part A)
# Compare how many tokens the same sentence takes in different languages.
# Run inside the activated course environment, or paste into a Jupyter cell.
from mlx_lm import load

model, tokenizer = load("mlx-community/Qwen2.5-0.5B-Instruct-4bit")

sentences = {
    "English": "Every child deserves a good teacher.",
    "Spanish": "Todo niño merece un buen maestro.",
    # add 2 to 4 more: languages spoken by your pair, your families, or local K-12 classrooms
}

for lang, s in sentences.items():
    print(f"{lang:10} {len(tokenizer.encode(s)):3} tokens  {s}")
