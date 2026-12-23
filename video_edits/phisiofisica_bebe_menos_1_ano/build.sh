set -e
P="-an -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30"
VF="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
i=0; : > list.txt
for spec in "c3398.mp4 0.5 5.0" "c3400.mp4 4.5 3.5" "c3398.mp4 9.0 3.0" "c3382.mov 0.2 5.0"; do
  set -- $spec; ffmpeg -v error -y -ss $2 -i $1 -t $3 -vf "$VF" $P c$i.mp4 & echo "file c$i.mp4" >> list.txt; i=$((i+1)); done; wait
ffmpeg -v error -y -f concat -i list.txt -c copy cat.mp4
