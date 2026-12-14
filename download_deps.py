# -*- coding: utf-8 -*-
"""Download build dependencies per platform: JDK17 / build-tools 34 / platform-34 (android.jar)."""
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, "downloads")
os.makedirs(DEST, exist_ok=True)

IS_WIN = sys.platform == "win32"

if IS_WIN:
    FILES = [
        ("jdk.zip", "https://mirrors.tuna.tsinghua.edu.cn/Adoptium/17/jdk/x64/windows/OpenJDK17U-jdk_x64_windows_hotspot_17.0.20.1_1.zip"),
        ("build-tools.zip", "https://dl.google.com/android/repository/build-tools_r34-windows.zip"),
        ("platform-34.zip", "https://dl.google.com/android/repository/platform-34-ext7_r03.zip"),
    ]
else:
    FILES = [
        ("jdk.tar.gz", "https://mirrors.tuna.tsinghua.edu.cn/Adoptium/17/jdk/x64/linux/OpenJDK17U-jdk_x64_linux_hotspot_17.0.20.1_1.tar.gz"),
        ("build-tools.zip", "https://dl.google.com/android/repository/build-tools_r34-linux.zip"),
        ("platform-34.zip", "https://dl.google.com/android/repository/platform-34-ext7_r03.zip"),
    ]


def fetch(name, url):
    out = os.path.join(DEST, name)
    if os.path.exists(out + ".done"):
        print("skip", name, flush=True)
        return
    tmp = out + ".part"
    for attempt in range(3):
        try:
            t0 = time.time()
            with urllib.request.urlopen(url, timeout=60) as r, open(tmp, "wb") as f:
                total = 0
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    f.write(chunk)
                    total += len(chunk)
            size_mb = total / 1048576
            print(f"done {name}: {size_mb:.1f}MB in {time.time()-t0:.0f}s", flush=True)
            os.replace(tmp, out + ".done")
            return
        except Exception as e:
            print(f"retry {name} attempt {attempt+1}: {e}", flush=True)
            time.sleep(3)
    print(f"FAILED {name}", flush=True)
    sys.exit(1)


if __name__ == "__main__":
    for name, url in FILES:
        fetch(name, url)
    print("ALL DONE", flush=True)
