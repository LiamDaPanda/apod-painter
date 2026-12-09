# APOD Painter

Turns NASA's Astronomy Picture of the Day into a flow-field painting sized
for your screen. Pick any date since 1995, or hit **Surprise me**.

![APOD Painter app](app.png)

## Try it (Windows, about 1 minute)
1. Download **APOD Painter.exe** from the [latest release](https://github.com/LiamDaPanda/apod-painter/releases/latest).
2. Double-click it. If Windows says "Windows protected your PC", click
   **More info → Run anyway** (the app isn't code-signed).
3. Click **Paint**, then **Set as wallpaper**.

No sign-up or API key needed.

## Run from source (any OS)
    pip install -r requirements.txt
    python app.py

Or from the command line: `python wallpaper.py 2024-07-04`

"Set as wallpaper" is Windows-only. On Mac or Linux, use **Save** instead.

## How it works
1. Downloads the APOD for the chosen date from NASA's APOD API.
2. Shrinks the photo to a small map of colour and brightness.
3. Drops 15,000 particles at random spots. Each one takes the photo's colour
   where it lands, then walks along lines of equal brightness, so strokes
   curve around stars and nebulas instead of crossing them.
4. The date is the random seed, so the same date always paints the same picture.

## Results
Each result's seed is its date.

| Seed (date) | Wallpaper |
|---|---|
| 2024-07-04 | ![](examples/2024-07-04.png) |
| 2021-02-18 | ![](examples/2021-02-18.png) |
| 2022-07-12 | ![](examples/2022-07-12.png) |
| 2023-12-25 | ![](examples/2023-12-25.png) |
| 2026-12-08 | ![](examples/2026-12-08.png) |

## Credits
- Photos: [NASA Astronomy Picture of the Day](https://science.nasa.gov/apod/),
  and the photographers credited on each day's page.
- Started from the Hack Club Crescent wallpaper guide's Python template.