# Packt alle Fundbilder r_*.webp (256x256) in src/assets/r_sheet.webp; Einzelbilder landen in tools/rare_src/.
# Ausgabe: JS-Zeile für RPOS (id → [x,y]) zum Einsetzen in game.html
import glob,os,json,shutil
from PIL import Image
A="src/assets";SRC="tools/rare_src"
for f in glob.glob(A+"/r_*.webp"):
  if not f.endswith("r_sheet.webp"):shutil.move(f,SRC+"/"+os.path.basename(f))
ids=sorted(os.path.basename(f)[:-5] for f in glob.glob(SRC+"/r_*.webp"))
C=8;R=(len(ids)+C-1)//C;sh=Image.new("RGBA",(256*C,256*R));pos={}
for k,i in enumerate(ids):
  im=Image.open(f"{SRC}/{i}.webp").convert("RGBA")
  if im.size!=(256,256):im.thumbnail((256,256))
  x,y=(k%C)*256,(k//C)*256;sh.paste(im,(x,y));pos[i]=[x,y]
sh.save(A+"/r_sheet.webp",quality=88,method=6)
print(len(ids),os.path.getsize(A+"/r_sheet.webp")//1024,"KB")
print("const RPOS="+json.dumps(pos,separators=(",",":"))+";")
