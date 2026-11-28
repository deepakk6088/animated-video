# Gaussian Elimination – Manim Animation (3×3 system)

## Project overview
A silent, 5-minute (300 s), 1920×1080, 30 fps explainer video on Gaussian
elimination, generated entirely by **one file (`main.py`)** containing **one Scene
class (`GaussianElimination`)**. Sections are methods of that class
(`show_opening`, `show_motivation`, `show_notation`, `show_geometry`,
`show_row_operations`, `show_worked_example`, `show_interpretation`,
`show_summary`, `show_credits`). Timing is controlled by the `TIMING` dictionary;
each section pads itself to its target length, so the total is 300 s.

## Technologies
Python 3.9+, Manim Community Edition ≥ 0.18, NumPy, FFmpeg, Cairo/Pango (installed
with Manim). No LaTeX is needed – all text and matrices are built from `Text`.
`GaussianElimination` extends `ThreeDScene` (required for Section 4); it behaves as
a normal 2D scene everywhere else.

## Install
```bash
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt     # or: pip install "manim>=0.18" numpy
manim --version                     # check
```
System packages if pip build fails:
* Ubuntu/Debian: `sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config python3-dev`
* macOS: `brew install ffmpeg cairo pango pkg-config`
* Windows: `winget install Gyan.FFmpeg` (then reopen the terminal)

## Render
Quick low-quality preview (to check layout, ~1–2 min):
```bash
manim -r 854,480 --fps 15 main.py GaussianElimination
```
Final render, 1080p, 30 fps (one command, whole video):
```bash
manim -r 1920,1080 --fps 30 main.py GaussianElimination
```
(Do not use `-qh`; it forces 60 fps.)

## Output location
```
media/videos/main/1080p30/GaussianElimination.mp4
```
Check the length (should be ≈ 300 s) with:
```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 media/videos/main/1080p30/GaussianElimination.mp4
```
If a section overruns its budget, the console prints `[timing] section ... overran`.

## Adding your narration later
The MP4 has no audio track. Record yourself reading `NARRATION.md` (one paragraph
per section, timed to the table), then merge without re-encoding the video:
```bash
ffmpeg -i media/videos/main/1080p30/GaussianElimination.mp4 -i narration.wav \
       -c:v copy -c:a aac -shortest final_video.mp4
```
(or drop both files into any video editor and align by the section times).
