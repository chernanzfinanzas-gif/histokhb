# en la carpeta de la película: une p0,p1 (y p2…) con son.wav
ls p[0-9].mp4 | sed "s/^/file /" > l.txt
ffmpeg -y -loglevel error -f concat -i l.txt -i son.wav -c:v copy -c:a aac -b:a 192k -shortest pelicula-1080.mp4
ffmpeg -y -loglevel error -i pelicula-1080.mp4 -vf scale=1280:-2 -c:v libx264 -crf 25 -preset slow -c:a aac -b:a 128k -movflags +faststart pelicula.mp4 2>/dev/null
ffprobe -v error -show_entries format=duration,size -of csv=p=0 pelicula.mp4
