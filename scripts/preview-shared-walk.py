"""Export the classic runtime walk for documentation."""
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
im=Image.open(ROOT/'assets/characters/classic/shared-walk/walk.webp')
frames=[]
for n in range(im.n_frames):
 im.seek(n);frames.append(im.convert('RGBA').copy())
frames[0].save(ROOT/'docs/images/walk-shared.webp',save_all=True,append_images=frames[1:],duration=20,loop=0,lossless=True)
for n,label in [(0,'a'),(36,'b')]:frames[n].save(ROOT/f'docs/images/walk-shared-phase-{label}.png')
