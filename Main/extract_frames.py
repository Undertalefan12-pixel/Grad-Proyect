import os
from PIL import Image

gif_path = 'images/pepino_animation_walking.gif'
with Image.open(gif_path) as im:
    for i in range(im.n_frames):
        im.seek(i)
        im.save(f'images/pepino_walk_{i}.png')
print('Frames extracted')