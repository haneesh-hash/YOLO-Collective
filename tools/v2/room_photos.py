"""Prepare the per-dome photo galleries for outdoors.html.

Reads the owner's folders in ~/Desktop/YOLOCollective/YOLO Outdoors - JISPA (HEIC or JPG),
keeps the photos listed in PICK in that order (near-duplicates left out), and writes
tools/v2/src/rooms/<dome>/NN.webp (1400 px) and NN-s.webp (560 px thumbnail).
gen.py copies them to <images>/rooms/. Run once after changing PICK or the photos:
    python3 tools/v2/room_photos.py
"""
import os,subprocess,tempfile,shutil
from PIL import Image,ImageOps
S=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.expanduser('~/Desktop/YOLOCollective/YOLO Outdoors - JISPA')
OUT=S+'/src/rooms'
# dome key -> (folder, photo numbers in display order)
PICK={
 'couples':('Couples_ Retreat Domes',['6391','6384','6340','3226','3221','3225','2867','2868','2871','6598','6587','6596','6618','3239','3241','6416','2859','6653','3223','2874']),
 'vista':('Riverside Vista Dome',['3688','3685','3684','3686','3683','3682','3680','3681','3693','3691','3692','2776','3689','3687','2974','3184','3180','3282']),
 'loft':('Riverside Dome Loft',['3699','3018','2903','3019','3698','3700','3701','3702','3695','3696','2906','3020','3074','3295','3285','3289','3290','3296','3283','3697']),
 'family':('Family & Friends Domes',['3017','6622','6655','6623','6656','2886','2884','2895','6268','6588','6368','6621','3237','3238','3230','3228','2889','3240','3242','6658','0305','0304','9951','2897','3233']),
 'cottage':('Friends and Family Cottage',['3507','3509','3510','3501','3502','3513','3522','3504']),
}
def find(folder,num):
    fs=sorted(f for f in os.listdir(folder) if f.split('.')[0].replace(' 2','')=='IMG_'+num or f.split('.')[0]=='DJI_'+num)
    jpg=[f for f in fs if f.lower().endswith(('.jpg','.jpeg'))]
    return os.path.join(folder,(jpg or fs)[0])
tmp=tempfile.mkdtemp()
for k,(d,nums) in PICK.items():
    o=f'{OUT}/{k}';shutil.rmtree(o,ignore_errors=True);os.makedirs(o)
    for i,n in enumerate(nums,1):
        f=find(f'{SRC}/{d}',n)
        if f.lower().endswith('.heic'):
            t=f'{tmp}/{k}{n}.jpg';subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','92',f,'--out',t],check=True,capture_output=True);f=t
        im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
        for w,suf,q in ((1400,'',72),(560,'-s',66)):
            c=im.copy();c.thumbnail((w,w));c.save(f'{o}/{i:02d}{suf}.webp','WEBP',quality=q,method=6)
    print(k,len(nums))
shutil.rmtree(tmp)
