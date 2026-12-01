"""Yee Studios top bar, matching the header on the Yee Studios website.

Colors, logo and links mirror the website repo (src/app/globals.css, Logo.tsx and
config/site.ts). If they change there, update them here.
"""
from __future__ import annotations

from urllib.parse import quote

import streamlit as st

SITE_URL = "https://yee-platform.vercel.app"
NAV = [("Products", "/products"), ("About", "/about"), ("Contact", "/contact")]


def _svg(body: str, attrs: str) -> str:
    """An SVG as a CSS image: st.html strips inline <svg> tags."""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" {attrs}>{body}</svg>'
    return f'url("data:image/svg+xml,{quote(svg)}")'


_LOGO = _svg(
    '<rect width="32" height="32" rx="7" fill="#131316"/>'
    '<rect x="0.5" y="0.5" width="31" height="31" rx="6.5" fill="none" stroke="#2a2a31"/>'
    '<path d="M9 9 L16 17 L23 9 M16 17 L16 24" fill="none" stroke="#a8dcf5" '
    'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    'viewBox="0 0 32 32"')

_MENU_ICON = _svg(
    '<path stroke-linecap="round" d="M4 8h16M4 16h16"/>',
    'viewBox="0 0 24 24" fill="none" stroke="#9b9ba6" stroke-width="1.5"')

# Streamlit's whole app view is moved down by the bar's height, so its own header,
# sidebar and page content all start below the bar.
_CSS = """
<style>
[data-testid="stAppViewContainer"] { top: 4rem; overflow: clip; }
[data-testid="stAppViewContainer"] > :has(> [data-testid="stMain"]),
[data-testid="stMain"] { height: calc(100dvh - 4rem); min-height: 0; }
[data-testid="stElementContainer"]:has(.yee-bar) { position: absolute; }
.yee-bar {
  position: fixed; top: 0; left: 0; right: 0; height: 4rem; z-index: 1000000;
  box-sizing: border-box; padding: 0 1.5rem;
  display: flex; align-items: center; justify-content: space-between;
  background: #09090b; border-bottom: 1px solid #2a2a31;
  font-family: Geist, ui-sans-serif, system-ui, sans-serif;
}
.yee-bar a { text-decoration: none !important; }
.yee-bar a:focus-visible, .yee-bar summary:focus-visible {
  outline: 2px solid #a8dcf5; outline-offset: 3px; border-radius: 4px;
}
.yee-logo { display: flex; align-items: center; gap: 0.625rem; }
.yee-mark { width: 1.75rem; height: 1.75rem; background: LOGO_IMG center / contain no-repeat; }
.yee-word { font-size: 1.125rem; letter-spacing: 0.2em; white-space: nowrap; color: #f4f4f6; }
.yee-word b { font-weight: 600; }
.yee-word i { font-style: normal; font-weight: 300; color: #9b9ba6; }
.yee-links { display: flex; gap: 2rem; }
.yee-bar .yee-links a, .yee-bar .yee-menu a {
  color: #9b9ba6 !important; font-size: 0.875rem; transition: color 0.15s;
}
.yee-bar .yee-links a:hover, .yee-bar .yee-menu a:hover,
.yee-bar .yee-links a.on, .yee-bar .yee-menu a.on { color: #f4f4f6 !important; }
.yee-menu { display: none; }
.yee-menu summary {
  list-style: none; cursor: pointer; padding: 0.5rem; color: #9b9ba6; line-height: 0;
}
.yee-menu summary::-webkit-details-marker { display: none; }
.yee-burger { display: block; width: 1.5rem; height: 1.5rem; background: MENU_IMG center / contain no-repeat; }
.yee-menu > div {
  position: fixed; top: 4rem; left: 0; right: 0; padding: 1rem 1.5rem;
  background: #09090b; border-bottom: 1px solid #2a2a31;
}
.yee-bar .yee-menu a { display: block; padding: 0.75rem 0; font-size: 1.125rem; }
@media (max-width: 767px) {
  .yee-links { display: none; }
  .yee-menu { display: block; }
}
</style>
""".replace("LOGO_IMG", _LOGO).replace("MENU_IMG", _MENU_ICON)

def top_bar() -> None:
    """Draw the bar. Links open a new tab so the live board keeps running."""
    attrs = 'target="_blank" rel="noopener noreferrer"'
    links = "".join(
        f'<a href="{SITE_URL}{path}" {attrs}{" class=on" if path == "/products" else ""}>'
        f"{label}</a>" for label, path in NAV)
    st.html(
        f'{_CSS}<div class="yee-bar" role="banner">'
        f'<a class="yee-logo" href="{SITE_URL}/" {attrs} aria-label="Yee Studios home">'
        '<span class="yee-mark"></span><span class="yee-word"><b>YEE</b> <i>STUDIOS</i></span></a>'
        f'<nav class="yee-links" aria-label="Yee Studios">{links}</nav>'
        '<details class="yee-menu"><summary aria-label="Yee Studios menu">'
        '<span class="yee-burger"></span></summary>'
        f"<div>{links}</div></details></div>")
