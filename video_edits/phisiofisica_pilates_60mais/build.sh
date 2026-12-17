# take mapping: text -> clips (source in/out)
set -e
P="-an -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30"
VF="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
i=0; : > list.txt
for spec in "IMG_0738 1.0 4.2" "IMG_0730 6.0 2.5" "IMG_0731 14.0 2.5" "IMG_0732 0.0 3.5" "IMG_0750 3.0 3.0" "IMG_0735 3.2 3.6" "IMG_0752 0.5 2.5" "IMG_0737 4.0 5.0" "IMG_0760 5.5 3.0" "IMG_0762 2.5 4.0"; do
  set -- $spec; ffmpeg -v error -y -ss $2 -i $1.mov -t $3 -vf "$VF" $P c$i.mp4 & echo "file c$i.mp4" >> list.txt; i=$((i+1)); done; wait
ffmpeg -v error -y -f concat -i list.txt -c copy cat.mp4
