B64_ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'
def hex2b64(hex):
    res = ""
    hex_in_bin = bin(int(hex, 16))[2:].zfill(len(hex) * 4)
    num_bytes = len(hex_in_bin) // 8
    match num_bytes % 3:
        case 0:
            padding_bits = 0
        case 1:
            padding_bits = 4
        case 2:
            padding_bits = 2
    bin_split = [(hex_in_bin + '0' * padding_bits)[6*n:6*(n+1)] for n in range(0, (len(hex_in_bin) // 6 + (1 if padding_bits % 3 != 0 else 0)))]
    for dig in bin_split:
        res += B64_ALPHABET[int(dig, 2)]
    return res + ("=" * (padding_bits // 2))
assert hex2b64("49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d") == "SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t"
def fixed_xor(hex1, hex2):
    return hex(int(hex1, 16) ^ int(hex2, 16))[2:]
assert fixed_xor("1c0111001f010100061a024b53535009181c", "686974207468652062756c6c277320657965") == "746865206b696420646f6e277420706c6179"
