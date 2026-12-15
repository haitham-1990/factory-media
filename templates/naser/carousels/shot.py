import sys, asyncio, pathlib
from playwright.async_api import async_playwright

async def main(html, outdir):
    out = pathlib.Path(outdir); out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1200, "height": 1400})
        await pg.goto(pathlib.Path(html).resolve().as_uri())
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(600)
        for i, el in enumerate(await pg.query_selector_all("section.slide"), 1):
            await el.screenshot(path=str(out / f"slide-{i}.png"))
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2]))
