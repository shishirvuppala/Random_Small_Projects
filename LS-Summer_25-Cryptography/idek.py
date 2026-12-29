def try_xor_segments(cipher):
    for key in range(256):
        dec = ''.join(
            chr(ord(c) ^ key) if 32 <= ord(c) ^ key <= 126 else '.'
            for c in cipher
        )
        if all(c.isprintable() or c == '.' for c in dec):
            print(f"[Key {key:02x}] {dec}")

# One half at a time
s1 = "?al``hfd_c_b6aladf4aldgd`hhce"
s2 = "?`labaf_haf6`leddbf4`lbgfaegf"

print("Brute-forcing first string:")
try_xor_segments(s1)

print("\nBrute-forcing second string:")
try_xor_segments(s2)
