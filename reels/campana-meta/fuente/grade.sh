# Limpieza (bloques de compresión + grano) y luz/color cálido
GRADE="deblock=filter=strong:block=8,nlmeans=s=2.5:p=5:r=11,hqdn3d=1.5:1.5:6:6,eq=gamma=1.12:contrast=1.10:saturation=1.12,colortemperature=temperature=5400:mix=0.6,curves=master='0/0 0.25/0.27 0.5/0.56 0.8/0.84 1/1',cas=strength=0.5"
for v in "$@"; do rm -rf frames_$v; mkdir -p frames_$v; ffmpeg -v error -i $v.mp4 -vf "$GRADE" -qmin 1 -q:v 1 frames_$v/f_%05d.jpg; done
