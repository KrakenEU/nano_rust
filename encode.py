#!/usr/bin/env python3
import sys

KEY = 0xAA  # Must match the key used in Rust

def encode_file(input_path, output_path):
    with open(input_path, 'rb') as f:
        data = f.read()
    encoded = bytes([b ^ KEY for b in data])
    with open(output_path, 'wb') as f:
        f.write(encoded)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python encode.py <input.o> <output.enc>")
        sys.exit(1)
    encode_file(sys.argv[1], sys.argv[2])