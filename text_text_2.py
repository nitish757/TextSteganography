def to_binary(text):
    return ''.join(format(ord(ch), '08b') for ch in text)

def from_binary(binary_str):
    chars = [binary_str[i:i+8] for i in range(0, len(binary_str), 8)]
    return ''.join(chr(int(b, 2)) for b in chars)

def encoder(carrier_path, secret_message, output_path):
    
    delimiter = "<END>"
    
    with open(carrier_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    binary_message = to_binary(secret_message + delimiter)

    encoded_lines = []
    for i, line in enumerate(lines):
        if i < len(binary_message):
            bit = binary_message[i]
            if bit == '0':
                line = line.rstrip('\n') + " \n"
            else:
                line = line.rstrip('\n') + "  \n"
        encoded_lines.append(line)

    with open(output_path, "w", encoding="utf-8") as f:
        f.writelines(encoded_lines)

    print("Secret message hidden successfully!")

def decoder(stego_path):
    
    delimiter = "<END>"
    
    with open(stego_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    bits = ""
    for line in lines:
        if line.endswith("  \n"):
            bits += '1'
        elif line.endswith(" \n"):
            bits += '0'

    message = from_binary(bits)

    if delimiter in message:
        message = message.split(delimiter)[0]

    return message


if __name__ == "__main__":
    carrier = "./originals/carrier.txt"
    output = "./modified/stego_text2.txt"
    secret = "This is a Secret Message from Nitish"

    encoder(carrier, secret, output)

    revealed = decoder(output)
    print("Hidden message extracted:", revealed)
