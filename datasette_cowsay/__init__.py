from __future__ import annotations

import html
from typing import Any

from datasette import Response, hookimpl


@hookimpl
def register_routes() -> list[tuple[str, Any]]:
    return [
        (r"^/-/cowsay$", cowsay_view),
    ]


def _cowsay_text(text: str) -> str:
    import cowsay

    cowsay_fn = getattr(cowsay, "cowsay", None)
    if callable(cowsay_fn):
        return cowsay_fn(text)

    get_output_string = getattr(cowsay, "get_output_string", None)
    if callable(get_output_string):
        return get_output_string("cow", text)

    return text


async def cowsay_view(request):
    text = request.args.get("text") or "hello"
    if len(text) > 500:
        text = text[:500]

    try:
        output = _cowsay_text(text)
    except ModuleNotFoundError:
        output = "Python dependency missing: cowsay\n\nInstall with: pip install cowsay"

    return Response.html(f"<pre>{html.escape(output)}</pre>")
