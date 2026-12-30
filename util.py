def bytes2bits(byts):
    return "".join(f"{byte:08b}" for byte in byts)
B64_ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'
def hex2b64(byt):
    res = ""
    byt_in_bin = bytes2bits(byt)
    num_bytes = len(byt_in_bin) // 8
    match num_bytes % 3:
        case 0:
            padding_bits = 0
        case 1:
            padding_bits = 4
        case 2:
            padding_bits = 2
    bin_split = [(byt_in_bin + '0' * padding_bits)[6*n:6*(n+1)] for n in range(0, (len(byt_in_bin) // 6 + (1 if padding_bits % 3 != 0 else 0)))]
    for dig in bin_split:
        res += B64_ALPHABET[int(dig, 2)]
    return res + ("=" * (padding_bits // 2))
assert hex2b64(bytes.fromhex("49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d")) == "SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t"
def fixed_xor(byt1, byt2):
    return bytes(a ^ b for a, b in zip(byt1, byt2))
assert fixed_xor(bytes.fromhex("1c0111001f010100061a024b53535009181c"), bytes.fromhex("686974207468652062756c6c277320657965")) == bytes.fromhex("746865206b696420646f6e277420706c6179")
