set -e
P="-an -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30"
VF="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
i=0; : > list.txt
for spec in "IMG_0702 0.3 3.0" "IMG_0710 0.2 2.4" "IMG_0713 3.0 2.2" "IMG_0712 2.5 2.5" "IMG_0709 0.5 2.0" "IMG_0716 9.0 3.5" "IMG_0711 0.2 2.2"; do
  set -- $spec; ffmpeg -v error -y -ss $2 -i $1.mov -t $3 -vf "$VF" $P c$i.mp4 & echo "file c$i.mp4" >> list.txt; i=$((i+1)); done; wait
ffmpeg -v error -y -f concat -i list.txt -c copy cat.mp4
