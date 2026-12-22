import sys
from PIL import Image
BG=(255,251,243)
def stack(top,bottom,out,align,gap=24):
    a,b=Image.open(top).convert('RGB'),Image.open(bottom).convert('RGB')
    W=max(a.width,b.width); im=Image.new('RGB',(W,a.height+gap+b.height),a.getpixel((2,2)))
    xa={'left':0,'right':W-a.width,'center':(W-a.width)//2}[align]
    im.paste(a,(xa,0)); im.paste(b,((W-b.width)//2,a.height+gap)); im.save(out)
stack('out/parts/matrix_key.png','out/parts/matrix_table.png','out/matrix.png','right')
stack('out/parts/matrix-plain_key.png','out/parts/matrix-plain_table.png','out/matrix-plain.png','right')
stack('out/parts/sunburst_wheel.png','out/parts/sunburst_key.png','out/sunburst.png','center',8)
