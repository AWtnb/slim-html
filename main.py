import re
import sys
from pathlib import Path

import minify_html


def wrap_html(html: str, max_bytes: int = 998) -> str:
    """
    HTMLを指定バイト数以内で折り返す。
    折り返し位置は > の直後のみ。

    Args:
        html: 入力HTML文字列
        max_bytes: 1行の最大バイト数（デフォルト998）

    Returns:
        折り返し済みHTML文字列
    """
    tag_ends = [m.end() for m in re.finditer(r">", html)]

    lines = []
    pos = 0
    line_start = 0

    while pos < len(html):
        current_bytes = len(html[line_start : pos + 1].encode("utf-8"))

        if max_bytes < current_bytes:
            # 現在位置より前の最後の > を探す
            candidates = [i for i in tag_ends if line_start < i <= pos]

            if not candidates:
                # 折り返し位置が見つからない場合はそのまま進む（超過を許容）
                pos += 1
                continue

            break_pos = candidates[-1]
            lines.append(html[line_start:break_pos])
            line_start = break_pos
            pos = break_pos
            continue

        pos += 1

    lines.append(html[line_start:])
    return "\n".join(lines)


def minify_file(input_path: str) -> None:
    """
    HTMLファイルをミニファイして .min 付きのファイルに保存する。

    Args:
        input_path: 入力HTMLファイルのパス
    """
    p = Path(input_path)
    output_path = p.with_name(f"{p.stem}.min{p.suffix}")

    html = p.read_text(encoding="utf-8")
    minified = minify_html.minify(html, minify_js=True, minify_css=True)
    breaked = wrap_html(minified)
    output_path.write_text(breaked, encoding="utf-8")

    print(f"Minified: {input_path} → {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <input.html>", file=sys.stderr)
        sys.exit(1)

    minify_file(sys.argv[1])
