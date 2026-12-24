# Sound and export

## Make the sound

Pick the simplest route that fits:

1. **Tone.js offline:** good for tunes and synth hits. `Tone.Offline(() => {...}, seconds)` returns a buffer, save it as WAV.
2. **Python with NumPy:** good for impacts, rolls, wind. Noise through moving filters, a few decaying sine partials for wood, glass, metal.
3. **Recordings the user owns, or CC0 ones:** the most real. Keep a list with links and licences.

Build a hit list first, from the same numbers the picture uses:

```json
[{"t": 1.20, "what": "ball on wood", "level": 0.9}, {"t": 1.52, "what": "small bounce", "level": 0.4}]
```

What makes code made sound less cheap

- every hit has two parts: a short click and a body
- repeats differ by 2 to 6% in pitch and 1 to 3 dB in level
- one shared short room so layers belong together
- low end on one layer only. Cut the rest below about 120 Hz
- leave silence before the biggest moment

## Check it without ears

```bash
ffmpeg -nostdin -hide_banner -i sound.wav -af ebur128=peak=true -f null -
ffmpeg -nostdin -y -i sound.wav -filter_complex "showwavespic=s=1600x300" -frames:v 1 wave.png
```

Look for: length equals the film, no flat clipped tops, a peak at every time in the hit list. Then ask the user to listen.
You did not hear it, so do not call it beautiful.

## Export for X and the web

- H.264, yuv420p, up to 60 fps, AAC 48 kHz, `+faststart`. X compresses again, so give it a clean file: CRF 14 to 18.
- Upload limits depend on the account and change. Check them with the user for long or big files.
- Fine grain and thin moving lines turn to mush after upload. Test with a rough encode:

```bash
ffmpeg -nostdin -y -i film.mp4 -c:v libx264 -preset fast -b:v 3M -maxrate 4M -bufsize 6M -an check-upload.mp4
```

- Loop for a page: no sound, 5 to 8 s, short keyframe distance, and a poster image.

```bash
ffmpeg -nostdin -y -i film.mp4 -an -vf scale=960:-2 -c:v libx264 -crf 27 -pix_fmt yuv420p -movflags +faststart loop.mp4
ffmpeg -nostdin -y -i film.mp4 -frames:v 1 poster.png
```

## Last look, always on the MP4

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,color_space -of default=nw=1 film.mp4
```

Open the first, middle and last frame of the MP4. Compare one with its PNG: if blacks or colours moved, the colour tags are wrong.
