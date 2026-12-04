#!/usr/bin/env python3
"""Original programmatically drawn SPARK publisher artwork."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent
S=4
def glyph():
    im=Image.new("RGBA",(256*S,256*S))
    d=ImageDraw.Draw(im)
    def rounded(coords,r,fill):
        d.rounded_rectangle(tuple(round(v*S) for v in coords),radius=r*S,fill=fill)
    for x in (53,128,203):
        rounded((x-8,28,x+8,228),8,"#B4CCD4")
    for x,y in ((53,85),(128,168),(203,110)):
        rounded((x-26,y-20,x+26,y+20),10,"#5AD8C4")
    return im
g=glyph()
g.resize((256,256),Image.Resampling.LANCZOS).save(root/"icon.png")
tile=Image.new("RGBA",(600*S,200*S),"#111D27")
tile.alpha_composite(g.resize((170*S,170*S),Image.Resampling.LANCZOS),(15*S,15*S))
layer=Image.new("RGBA",tile.size)
d=ImageDraw.Draw(layer)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
for label,y,size,color in [("Engineering",76,44,"#E5F2F5"),("& Dealer Menus",124,40,"#5AD8C4")]:
    f=ImageFont.truetype(font,size*S)
    while d.textlength(label,font=f)>385*S:
        size-=1
        f=ImageFont.truetype(font,size*S)
    d.text((200*S,y*S),label,font=f,anchor="lm",fill=color)
bounds=layer.getbbox()
block=layer.crop(bounds)
tile.alpha_composite(block,(bounds[0],(tile.height-block.height)//2))
tile.resize((600,200),Image.Resampling.LANCZOS).convert("RGB").save(root/"tile.png")
