from PIL import Image

MAX_BIT_VALUE=8
MAX_COLOR_VALUE=256

def get_least_significant_bits(value, n):
    mask = (1 << n) - 1
    return value & mask

def get_most_significant_bits(value, n):
    value=value>>MAX_BIT_VALUE - n
    return value

def remove_least_significant_bits(value, n):
    value=value>>n
    return value<<n

def make_image(data, resolution):
    image=Image.new("RGB", resolution)
    image.putdata(data)
    return image

def shift_bits_to_left(value, n):
    return value<<MAX_BIT_VALUE-n

def encode(image_to_hide, image_to_hide_in, n_bits):
    width, height=image_to_hide.size
    
    hide_image= image_to_hide.load()
    hide_in_image=image_to_hide_in.load()
    
    data=[]
    
    for y in range(height):
        for x in range(width):
            
            r_hide, g_hide, b_hide = hide_image[x, y]
            
            r_hide=get_most_significant_bits(r_hide, n_bits)
            g_hide=get_most_significant_bits(g_hide, n_bits)
            b_hide=get_most_significant_bits(b_hide, n_bits)
            
            r_hide_in, g_hide_in, b_hide_in = hide_in_image[x,y]
            
            r_hide_in=remove_least_significant_bits(r_hide_in, n_bits)
            g_hide_in=remove_least_significant_bits(g_hide_in, n_bits)
            b_hide_in=remove_least_significant_bits(b_hide_in, n_bits)
            
            data.append((r_hide+r_hide_in, g_hide+g_hide_in, b_hide+b_hide_in))
            
    return make_image(data, image_to_hide.size)

def decoder(image_to_decode, n_bits):
    width, height= image_to_decode.size
    encoded_image=image_to_decode.load()
    
    data=[]
    
    for y in range(height):
        for x in range(width):
            
            r, g, b = encoded_image[x, y]
            
            r=get_least_significant_bits(r, n_bits)
            g=get_least_significant_bits(g, n_bits)
            b=get_least_significant_bits(b, n_bits)
            
            r=shift_bits_to_left(r, n_bits)
            g=shift_bits_to_left(g, n_bits)
            b=shift_bits_to_left(b, n_bits)
            
            data.append((r, g, b))
        
    return make_image(data, image_to_decode.size)    
            
            

if __name__ == "__main__":
    image_hide_path="./originals/image_11.png"
    image_hide_in_path="./originals/image_12.png"
    encoded_image_path="./modified/encoded_11.png"
    decoded_image_path="./decoded/decoded_11.png"
    
    n_bits=2
    
    image_to_hide= Image.open(image_hide_path).convert("RGB")
    image_hide_in=Image.open(image_hide_in_path).convert("RGB")
    
    encode(image_to_hide, image_hide_in, n_bits).save(encoded_image_path)
    
    image_to_decode = Image.open(encoded_image_path)
    decoder(image_to_decode, n_bits).save(decoded_image_path)