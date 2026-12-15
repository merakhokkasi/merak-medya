# Merak Hokkasi kapak uretici.  Kullanim:
#   python3 cover.py kare.png cikti.jpg "SATIR 1" "SATIR 2" "alt yazi"
# kare.png: videodan 1080x1920 kare (ffmpeg -ss T -i video.mp4 -frames:v 1 kare.png)
# merak_profil.png ayni klasorde olmali (https://merakhokkasi-medya.netlify.app/merak_profil.png)
import cairocffi as cairo, sys, os
from PIL import Image
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
CREAM, AMBER = hexc('#f6ead0'), hexc('#ffbf47')
HERE = os.path.dirname(os.path.abspath(__file__))
def make(frame, out, l1, l2, sub):
    im = Image.open(frame).convert('RGBA').resize((1080,1920)); im.save('/tmp/_f.png')
    s = cairo.ImageSurface.create_from_png('/tmp/_f.png'); c = cairo.Context(s); W, H = 1080, 1920
    g = cairo.LinearGradient(0, 980, 0, 1700); g.add_color_stop_rgba(0, .03,.10,.12, 0); g.add_color_stop_rgba(.25, .03,.10,.12, .96); g.add_color_stop_rgba(1, .03,.10,.12, .97)
    c.set_source(g); c.rectangle(0, 980, W, 720); c.fill()
    g2 = cairo.LinearGradient(0, 240, 0, 420); g2.add_color_stop_rgba(0, .03,.10,.12, .75); g2.add_color_stop_rgba(1, .03,.10,.12, 0)
    c.set_source(g2); c.rectangle(0, 240, W, 180); c.fill()
    logo = cairo.ImageSurface.create_from_png(os.path.join(HERE, 'merak_profil.png'))
    c.save(); c.translate(W/2-250, 262); c.scale(92/1080, 92/1080); c.arc(540,540,540,0,6.2832); c.clip(); c.set_source_surface(logo,0,0); c.paint(); c.restore()
    c.select_font_face('Lora', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(54); c.set_source_rgb(*CREAM); c.move_to(W/2-140, 326); c.show_text('Merak Hokkası')
    y = 1290
    for t, col in ((l1, CREAM), (l2, AMBER)):
        size = 104
        c.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        while c.text_extents(t)[4] > 960: size -= 4; c.set_font_size(size)
        w = c.text_extents(t)[4]; c.move_to(W/2-w/2, y); c.text_path(t)
        c.set_source_rgba(0,0,0,.55); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); y += size*1.12
    c.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(44); c.set_source_rgba(1,1,1,.85)
    w = c.text_extents(sub)[4]; c.move_to(W/2-w/2, y+20); c.show_text(sub)
    s.write_to_png('/tmp/_o.png'); Image.open('/tmp/_o.png').convert('RGB').save(out, quality=92)
if __name__ == '__main__':
    make(*sys.argv[1:6])
