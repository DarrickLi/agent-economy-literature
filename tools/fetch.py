"""Save the linked papers locally. Run from any path with Python 3.9+."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import os
import re
import shutil
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "local-pdfs"


def is_pdf(path):
    if not path.is_file() or path.stat().st_size < 1024:
        return False
    with path.open("rb") as stream:
        start = stream.read(1024)
        stream.seek(max(0, path.stat().st_size - 4096))
        return b"%PDF-" in start and b"%%EOF" in stream.read()


def card_id(path):
    match = re.match(r"^([ABCD][0-9]{2})(?:-|$)", path.stem)
    return match[1] if match else path.stem


def fetch(card):
    name = card_id(card)
    dest = OUT / (name + ".pdf")
    if dest.exists():
        if is_pdf(dest):
            return True, name + "  已有文件"
        return False, name + "  已有同名文件，内容异常，未覆盖"
    source = ROOT / "pdf" / dest.name
    link = re.search(r"\[在线全文\]\((https://[^)\s]+)\)", card.read_text(encoding="utf-8"))
    if not source.exists() and not link:
        return False, name + "  请在卡片中打开出版页"
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=OUT, suffix=".part", delete=False) as f:
            tmp = Path(f.name)
            if source.exists():
                with source.open("rb") as src:
                    shutil.copyfileobj(src, f)
            else:
                request = urllib.request.Request(link[1], headers={"User-Agent": "Agent-Economy-Literature/1.0"})
                with urllib.request.urlopen(request, timeout=60) as response:
                    shutil.copyfileobj(response, f)
        if not is_pdf(tmp):
            raise ValueError("返回内容不是完整 PDF")
        os.link(tmp, dest)
        return True, name + "  已保存"
    except (OSError, ValueError) as error:
        return False, f"{name}  {error}，请从卡片中的原文链接访问"
    finally:
        if tmp and tmp.exists():
            tmp.unlink()


def main():
    parser = argparse.ArgumentParser(description="下载到 local-pdfs/。省略编号时下载全部，已有文件会保留。")
    parser.add_argument("ids", nargs="*", help="如 A01 B02")
    args = parser.parse_args()
    cards = {card_id(p): p for p in ROOT.glob("0[1-4]-*/[ABCD][0-9][0-9]*.md")}
    selected = sorted({x.upper() for x in args.ids} or cards)
    missing = set(selected).difference(cards)
    if missing:
        parser.error("未知编号 " + ", ".join(sorted(missing)))
    OUT.mkdir(exist_ok=True)
    failed = 0
    with ThreadPoolExecutor(max_workers=4) as workers:
        for ok, message in workers.map(fetch, [cards[k] for k in selected]):
            print(message, flush=True)
            failed += int(not ok)
    print(f"共 {len(selected)} 篇，已就绪 {len(selected) - failed} 篇，未下载 {failed} 篇")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
