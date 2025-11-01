ZERO_WIDTH_SPACE = "\u200B"
ZERO_WIDTH_NONJOINER = "\u200C" 
DELIMITER = "<-END->"

def to_binary(text):
    binary_result = ''.join(format(ord(ch), '08b') for ch in text)
    return binary_result

def from_binary(binary_str):
    chars = [binary_str[i:i+8] for i in range(0, len(binary_str), 8)]
    text_result = ''.join(chr(int(b, 2)) for b in chars)
    return text_result


def encoder(carrier_text_path, secret_message, output_path):
    with open(carrier_text_path, "r", encoding="utf-8") as f:
        carrier_text = f.read()

    message_with_delimiter = secret_message + DELIMITER
    binary_message = to_binary(message_with_delimiter)

    encoded_bits = ""
    for bit in binary_message:
        if bit == '0':
            encoded_bits += ZERO_WIDTH_SPACE
        else:
            encoded_bits += ZERO_WIDTH_NONJOINER

    stego_text = carrier_text + encoded_bits

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(stego_text)

    print("Secret message hidden successfully in:", output_path)
    return


def decoder(stego_text_path):
    with open(stego_text_path, "r", encoding="utf-8") as f:
        stego_text = f.read()

    hidden_chars = ""
    for ch in stego_text:
        if ch == ZERO_WIDTH_SPACE or ch == ZERO_WIDTH_NONJOINER:
            hidden_chars += ch

    binary_str = ""
    for ch in hidden_chars:
        if ch == ZERO_WIDTH_SPACE:
            binary_str += '0'
        elif ch == ZERO_WIDTH_NONJOINER:
            binary_str += '1'

    secret_message = from_binary(binary_str)

    if DELIMITER in secret_message:
        secret_message = secret_message.split(DELIMITER)[0]

    return secret_message


if __name__ == "__main__":
    
    carrier_text_file = "originals/carrier.txt"
    output_text_file = "modified/stego_text.txt"
    my_secret_message = "The password is 12345"

    encoder(carrier_text_file, my_secret_message, output_text_file)

    revealed_text = decoder(output_text_file)

    print("Secret message extracted:", revealed_text)
