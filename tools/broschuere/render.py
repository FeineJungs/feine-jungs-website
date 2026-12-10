"""Erzeugt aus tools/broschuere/broschuere.html das PDF und die Seitenbilder für feinejungs.de/broschuere.

Ausgabe: public/broschuere/feine-jungs-broschuere.pdf und public/broschuere/seite-1…5.webp
Aufruf: python3 tools/broschuere/build.py && python3 tools/broschuere/render.py
Braucht Python-Playwright und Chrome (Pfad über CHROME, Standard /usr/bin/google-chrome) sowie Pillow.
"""
import asyncio, io, os
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "public/broschuere"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 900, "height": 1200}, device_scale_factor=2)
        await pg.goto((HERE / "broschuere.html").as_uri(), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        pages = await pg.query_selector_all(".page")
        for i, el in enumerate(pages, 1):
            png = await el.screenshot(type="png")
            Image.open(io.BytesIO(png)).convert("RGB").save(OUT / f"seite-{i}.webp", "WEBP", quality=86, method=6)
        await pg.emulate_media(media="print")
        await pg.pdf(path=str(OUT / "feine-jungs-broschuere.pdf"), prefer_css_page_size=True, print_background=True)
        await b.close()
        print(len(pages), "Seiten ->", OUT)


asyncio.run(main())
