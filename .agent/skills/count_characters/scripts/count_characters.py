"""標準入力から与えられた文章の文字数をカウントする。

Example:
uv run python .agent/skills/count_characters/scripts/count_characters.py $(cat article.md)
"""

import typer

app = typer.Typer()


@app.command()
def count(text: str):
    print(len(text))


if __name__ == "__main__":
    app()
