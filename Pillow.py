from PIL import Image, ImageDraw

img = Image.open("C:\Python\Pilow in Python\image\snow.png").convert("RGBA")

width, height = img.size

overlay = Image.new("RGBA", (width, height), (0,0,0,0))

draw = ImageDraw.Draw(overlay)

block_size = 60
alpha_value = 50

for y in range(0, height, block_size):
    for x in range(0, width, block_size):
        if (x // block_size + y // block_size) % 2 == 0:
            color = (255,0,0,alpha_value)
        else:
            color = (255,255,255,alpha_value)
            
        draw.rectangle(
            [(x,y), (x + block_size - 1, y + block_size - 1)],
            fill=color
        )    

result = Image.alpha_composite(img, overlay)
       
result.save("out.png")

result.show()

def text_to_rgb_chunk(text: str):
    
    data = text.encode("utf-8")
    length = len(data)
    header = length.to_bytes(4, "big")
    stream = header + data
    chunk = []
    for i in range(0, len(stream), 3):
        R = stream[i]
        G = stream[i+1] if i+1 < len(stream) else 0 
        B = stream[i+2] if i+2 < len(stream) else 0
        chunk.append((R,G,B))
    return chunk

msg = "Houdini"
pixels = text_to_rgb_chunk(msg)
print(len(pixels), pixels[:6])