from PIL import Image, ImageSequence

def is_white(pixel, threshold=240):
    return all(channel > threshold for channel in pixel[:3])

def paste_nonwhite(base, frame):
    frame = frame.convert("RGBA")
    pixels = frame.load()
    base_pixels = base.load()
    
    for y in range(frame.height):
        for x in range(frame.width):
            if not is_white(pixels[x, y]):
                base_pixels[x, y] = pixels[x, y]
    return base

# Load GIF
gif = Image.open("flag_2.gif")
canvas = Image.new("RGBA", gif.size, (255, 255, 255, 0))  # transparent base

# Paste each frame's non-white parts
for frame in ImageSequence.Iterator(gif):
    canvas = paste_nonwhite(canvas, frame)

canvas.save("flag_2_combined.png")

