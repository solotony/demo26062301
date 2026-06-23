import argparse
import sys
import time

import requests

REQUEST_COUNT = 10
TIMEOUT = 30
CHUNK_SIZE = 8192
DEFAULT_URL = (
    "https://www.kernel.org/pub/linux/kernel/v7.x/linux-7.0.1.tar.gz"
)


def _print_progress(downloaded: int, total_size: int, elapsed: float) -> None:
    speed_mb_s = downloaded / elapsed / (1024 * 1024) if elapsed > 0 else 0.0
    if total_size:
        percent = downloaded / total_size * 100
        line = (
            f"  {percent:5.1f}% | {downloaded}/{total_size} bytes"
            f" | {speed_mb_s:.2f} MB/s"
        )
    else:
        line = f"  {downloaded} bytes | {speed_mb_s:.2f} MB/s"
    print(f"\r{line}", end="", flush=True)


def download_once(url: str, *, verbose: bool = False) -> tuple[float, int]:
    start = time.perf_counter()

    if not verbose:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        content = response.content
        elapsed = time.perf_counter() - start
        return elapsed, len(content)

    with requests.get(url, timeout=TIMEOUT, stream=True) as response:
        response.raise_for_status()
        total_size = int(response.headers.get("Content-Length", 0))
        downloaded = 0

        for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
            if not chunk:
                continue
            downloaded += len(chunk)
            elapsed = time.perf_counter() - start
            _print_progress(downloaded, total_size, elapsed)

        print()
        elapsed = time.perf_counter() - start
        return elapsed, downloaded


def main() -> None:
    parser = argparse.ArgumentParser(description="HTTP download speed test")
    parser.add_argument(
        "url",
        nargs="?",
        default=DEFAULT_URL,
        help="URL to download (default: %(default)s)",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="show download progress and current speed",
    )
    args = parser.parse_args()

    durations: list[float] = []
    sizes: list[int] = []

    for i in range(1, REQUEST_COUNT + 1):
        if args.verbose:
            print(f"Request {i}:")
        try:
            elapsed, size = download_once(args.url, verbose=args.verbose)
        except requests.RequestException as exc:
            print(f"Request {i} failed: {exc}", file=sys.stderr)
            sys.exit(1)

        print(f"Request {i}: {elapsed:.3f} sec, {size} bytes")
        durations.append(elapsed)
        sizes.append(size)

    total_time = sum(durations)
    total_bytes = sum(sizes)
    avg_time = total_time / REQUEST_COUNT
    speed_mb_s = total_bytes / total_time / (1024 * 1024)

    print()
    print(f"Average request time: {avg_time:.3f} sec")
    print(f"Total downloaded: {total_bytes} bytes")
    print(f"Average speed: {speed_mb_s:.2f} MB/s")


if __name__ == "__main__":
    main()
