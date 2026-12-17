# check_setup.py  (run inside the activated course environment)
# Week 1 setup check for "Understanding, Building, and Teaching AI on Apple Silicon".
# Usage:
#   source ~/mlx-course/bin/activate
#   python check_setup.py
import platform, sys

print("1. Python:", sys.version.split()[0])        # expect 3.10 or higher
print("2. Machine:", platform.machine())           # expect arm64 (not x86_64)
print("3. macOS:", platform.mac_ver()[0])          # expect 14.0 or higher

import mlx.core as mx
print("4. MLX:", mx.__version__)
print("5. Device:", mx.default_device())           # expect Device(gpu, 0)
a = mx.array([1, 2, 3])
print("6. Array test:", (a * 2).sum().item())       # expect 12

from mlx_lm import load, generate
model, tokenizer = load("mlx-community/Qwen2.5-0.5B-Instruct-4bit")
messages = [{"role": "user", "content": "Define intelligence in one sentence."}]
prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True)
print("7. Model says:", generate(model, tokenizer, prompt=prompt, max_tokens=60))
