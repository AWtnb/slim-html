# README

- Htmlを圧縮する。
- RFC 5322に準拠し、1行998バイト以内になるように998バイトを超える前の最後の閉じタグで改行する。

[uv](https://docs.astral.sh/uv/) で実行：

```
uv run main.py [対象Htmlファイルのパス]
```