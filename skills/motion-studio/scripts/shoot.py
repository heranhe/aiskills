#!/usr/bin/env python3
"""Take exact frames from a page that exposes window.studio.

  shoot.py index.html --stills 6 --out out/block     stills plus sheet.png
  shoot.py index.html --at 0,1.2,3 --out out/look    chosen moments
  shoot.py index.html --frames --out out/frames      every frame, continues where it stopped
  shoot.py index.html --probe out/probe.json         positions for motion.py
  shoot.py index.html --repeat 1.37 --loop           same t twice, first against last

Needs: Python 3.9+, playwright with a Chrome or Chromium, ffmpeg on PATH for the sheet and --loop.
"""
import argparse, functools, hashlib, http.server, json, math, os, re, subprocess, sys, tempfile, threading, time
from pathlib import Path


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".mjs": "text/javascript", ".wasm": "application/wasm"}

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def ffmpeg(*args):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def make_sheet(files, dst):
    cols = 3 if len(files) > 4 else 2 if len(files) > 1 else 1
    rows = math.ceil(len(files) / cols)
    inputs = [x for f in files for x in ("-i", f)]
    n = len(files)
    parts = [f"[{i}:v]scale=640:-2,setsar=1,pad=iw+8:ih+8:4:4:black[s{i}]" for i in range(n)]
    if n == 1:
        graph = parts[0].replace("[s0]", "[o]")
    else:
        w, h = "w0", "h0"
        pos = "|".join("%s_%s" % ("+".join([w] * (i % cols)) or "0", "+".join([h] * (i // cols)) or "0") for i in range(n))
        graph = ";".join(parts) + ";" + "".join(f"[s{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={pos}:fill=black[o]"
    r = ffmpeg(*inputs, "-filter_complex", graph, "-map", "[o]", "-frames:v", 1, dst)
    if r.returncode:
        print("sheet failed:", r.stderr[-400:])
    else:
        print(f"sheet  {dst}  ({cols} x {rows}, left to right)")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("page")
    a.add_argument("--root", help="folder to serve, default: the folder of the page")
    a.add_argument("--out", default="out/look")
    a.add_argument("--stills", type=int, help="this many moments spread over the film")
    a.add_argument("--at", help="seconds, comma separated")
    a.add_argument("--frames", action="store_true")
    a.add_argument("--range", help="seconds for --frames, like 2-3.5")
    a.add_argument("--probe", help="write positions to this json")
    a.add_argument("--repeat", type=float, help="draw this moment twice and compare")
    a.add_argument("--loop", action="store_true", help="compare the first and the last moment")
    a.add_argument("--scale", type=float, default=1, help="0.5 for a fast draft (the page must size its canvas with devicePixelRatio)")
    a.add_argument("--software", action="store_true", help="render without a GPU")
    a.add_argument("--port", type=int, default=0)
    a.add_argument("--timeout", type=int, default=120, help="seconds allowed for loading and for one frame")
    o = a.parse_args()

    from playwright.sync_api import sync_playwright

    page_file = Path(o.page).resolve()
    root = Path(o.root).resolve() if o.root else page_file.parent
    try:
        url = page_file.relative_to(root).as_posix()
    except ValueError:
        sys.exit("The page is not inside --root")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", o.port), functools.partial(Quiet, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}/{url}?shoot"
    flags = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] if o.software else ["--ignore-gpu-blocklist"]
    failed = False

    with sync_playwright() as p:
        browser = None
        for channel in ("chrome", None, "msedge"):
            try:
                browser = p.chromium.launch(channel=channel, args=flags) if channel else p.chromium.launch(args=flags)
                break
            except Exception as e:
                last = e
        if not browser:
            sys.exit(f"No browser found: {last}")
        page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=o.scale)
        page.set_default_timeout(o.timeout * 1000)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
        page.on("response", lambda r: errors.append(f"{r.status} {r.url}") if r.status >= 400 and "favicon" not in r.url else None)
        page.goto(base)
        try:
            page.wait_for_function("() => window.studio && window.studio.seek")
            page.evaluate("async () => { await window.studio.ready }")
        except Exception as e:
            print("\n".join(errors) or e)
            sys.exit("The page never exposed window.studio")
        s = page.evaluate("() => { const {width,height,fps,duration} = window.studio; return {width,height,fps,duration} }")
        page.set_viewport_size({"width": s["width"], "height": s["height"]})
        total = round(s["fps"] * s["duration"])
        print(f"film   {s['width']}x{s['height']} {s['fps']} fps {s['duration']} s, {total} frames")

        def shot(t, path=None):
            page.evaluate("""async (t) => {
                await window.studio.seek(t);
                await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
            }""", t)
            return page.screenshot(path=str(path) if path else None, type="png")

        out = Path(o.out)
        times = []
        if o.at:
            times = [float(x) for x in o.at.split(",")]
        elif o.stills:
            n, end = o.stills, s["duration"] - 1 / s["fps"]
            times = [end * i / max(1, n - 1) for i in range(n)]
        if times:
            out.mkdir(parents=True, exist_ok=True)
            files, t0 = [], time.time()
            for t in times:
                f = out / f"t_{t:06.2f}.png"
                shot(t, f)
                files.append(f)
            print(f"stills {', '.join(f'{t:.2f}' for t in times)}  ({(time.time() - t0) / len(times):.2f} s each)")
            make_sheet(files, out / "sheet.png")

        if o.repeat is not None:
            one = hashlib.md5(shot(o.repeat)).hexdigest()
            shot(s["duration"] * 0.9 if o.repeat < s["duration"] / 2 else 0)
            same = one == hashlib.md5(shot(o.repeat)).hexdigest()
            failed |= not same
            print("repeat", "PASS, identical" if same else "FAIL, the same t gives a different picture")

        if o.loop:
            with tempfile.TemporaryDirectory() as d:
                x, y = Path(d, "a.png"), Path(d, "b.png")
                shot(0, x)
                shot(s["duration"], y)
                m = re.search(r"All:([\d.]+)", ffmpeg("-i", x, "-i", y, "-lavfi", "ssim", "-f", "null", "-").stderr)
            v = float(m.group(1)) if m else 0
            failed |= v < 0.999
            print(f"loop   {'PASS' if v >= 0.999 else 'FAIL'}, SSIM {v:.4f}")

        if o.probe:
            data = page.evaluate("""(n) => {
                const s = window.studio;
                if (!s.probe) return null;
                const tracks = {};
                for (let i = 0; i <= n; i++)
                    for (const [k, v] of Object.entries(s.probe(i / s.fps))) (tracks[k] ||= []).push(Array.from(v));
                return {fps: s.fps, duration: s.duration, tracks, contacts: s.contacts || {}, hits: s.hits || []};
            }""", total)
            if not data:
                sys.exit("window.studio.probe is missing")
            Path(o.probe).parent.mkdir(parents=True, exist_ok=True)
            Path(o.probe).write_text(json.dumps(data), encoding="utf-8")
            print(f"probe  {o.probe}  ({', '.join(data['tracks'])})")

        if o.frames:
            out.mkdir(parents=True, exist_ok=True)
            first, last_f = 0, total
            if o.range:
                lo, hi = o.range.split("-")
                first, last_f = round(float(lo) * s["fps"]), round(float(hi) * s["fps"])
            t0, done = time.time(), 0
            for i in range(first, last_f):
                f = out / f"f_{i:05d}.png"
                if f.exists() and f.stat().st_size:
                    continue
                tmp = f.with_suffix(".tmp")
                tmp.write_bytes(shot(i / s["fps"]))
                os.replace(tmp, f)
                done += 1
                if done in (10, 100) or done % 300 == 0:
                    each = (time.time() - t0) / done
                    print(f"frame {i + 1}/{last_f}  {each:.2f} s each, about {each * (last_f - i - 1) / 60:.1f} min left", flush=True)
            print(f"frames {done} new in {out}")

        if errors:
            print("page errors:\n  " + "\n  ".join(dict.fromkeys(errors)))
        browser.close()
    srv.shutdown()
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
