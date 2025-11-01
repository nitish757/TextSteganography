from PIL import Image

def encoder(image_path, secret_message, output_path):
    
    image = Image.open(image_path).convert("RGB")
    
    delimiter = "<-END->"
    message_with_delimiter = secret_message + delimiter
    msg_bytes = message_with_delimiter.encode('utf-8')
    binary_message = ''.join(format(byte, '08b') for byte in msg_bytes)
    
    # binary_message = ''.join(format(ord(char), '08b') for char in message_with_delimiter)

    pixels = image.load()
    width, height = image.size
    
    if len(binary_message) > width * height * 3:
        raise ValueError("Message too large for this image (capacity {}).".format(width * height * 3))
        
    data_index = 0
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]

            if data_index < len(binary_message):
                current_bit = binary_message[data_index]
                if current_bit == '0':
                    r = r & 0b11111110 
                else:
                    r = r | 0b00000001
                data_index += 1

            if data_index < len(binary_message):
                current_bit = binary_message[data_index]
                if current_bit == '0':
                    g = g & 0b11111110
                else:
                    g = g | 0b00000001
                data_index += 1

            if data_index < len(binary_message):
                current_bit = binary_message[data_index]
                if current_bit == '0':
                    b = b & 0b11111110
                else:
                    b = b | 0b00000001
                data_index += 1

            pixels[x, y] = (r, g, b)

        if data_index >= len(binary_message):
            break
            
    image.save(output_path)
    return

def decoder(image_path):
    
    image = Image.open(image_path).convert("RGB")
    
    pixels = image.load()
    width, height = image.size
    
    binary_message = ""
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            
            binary_message += str(r & 1)
            binary_message += str(g & 1)
            binary_message += str(b & 1)

    secret_message = ""
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i+8]
        
        if len(byte) == 8:
            char = chr(int(byte, 2))
            secret_message += char
            
            if secret_message.endswith("<-END->"):
                return secret_message[:-7] 

    return "Error: Could not find a hidden message."

if __name__ == "__main__":
    
    cover_image_file = "originals/bell-pepper.png"
    output_image_file = "modified/encoded-bell-pepper.png"
    my_secret_message = "Hi Nitish! This is the Text to Image Testing."

    # encoder(cover_image_file, my_secret_message, output_image_file)
    
    revealed_text = decoder(output_image_file)
    
    print(revealed_text)