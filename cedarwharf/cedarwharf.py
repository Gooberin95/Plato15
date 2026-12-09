"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.mode import STATIC
from cedarwharf.pages import (
    about_page,
    home_page,
    projects_page,
    quote_page,
    services_page,
)


def _asset_css() -> str:
    photo = rx.asset("background.webp")
    oswald_400 = rx.asset("fonts/oswald-400.woff2")
    oswald_500 = rx.asset("fonts/oswald-500.woff2")
    oswald_600 = rx.asset("fonts/oswald-600.woff2")
    oswald_700 = rx.asset("fonts/oswald-700.woff2")
    bebas = rx.asset("fonts/bebas-neue-400.woff2")
    return f"""
:root {{
  --site-photo: url("{photo}");
}}
@font-face {{
  font-family: "Oswald";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("{oswald_400}") format("woff2");
}}
@font-face {{
  font-family: "Oswald";
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url("{oswald_500}") format("woff2");
}}
@font-face {{
  font-family: "Oswald";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{oswald_600}") format("woff2");
}}
@font-face {{
  font-family: "Oswald";
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url("{oswald_700}") format("woff2");
}}
@font-face {{
  font-family: "Bebas Neue";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("{bebas}") format("woff2");
}}
"""


_icon = rx.asset("favicon.svg")

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    enable_state=not STATIC,
    head_components=[
        rx.el.link(rel="icon", href=_icon, type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#1E2329"),
        rx.el.meta(name="robots", content="noindex"),
        rx.el.style(_asset_css()),
    ],
)

app.add_page(
    home_page,
    route="/",
    title="Cedarwharf Construction — Seattle general contractor",
    description=(
        "Preview site for Cedarwharf Construction, a fictional Seattle general "
        "contractor. Remodels, additions, decks, and small commercial work."
    ),
)
app.add_page(
    services_page,
    route="/services",
    title="Services — Cedarwharf Construction",
    description=(
        "Whole-home remodels, additions, kitchens, decks, small commercial work, "
        "and structural repairs from Cedarwharf Construction."
    ),
)
app.add_page(
    projects_page,
    route="/projects",
    title="Previous work — Cedarwharf Construction",
    description=(
        "Sample projects and previous-work photos for Cedarwharf Construction, "
        "a fictional Seattle general contractor."
    ),
)
app.add_page(
    about_page,
    route="/about",
    title="About — Cedarwharf Construction",
    description=(
        "Why a Cedarwharf job has one superintendent, written allowances, "
        "and a plan for the block."
    ),
)
app.add_page(
    quote_page,
    route="/quote",
    title="Request a quote — Cedarwharf Construction",
    description=(
        "Request a quote from Cedarwharf Construction. This preview form stays "
        "on the page and does not email or save anything."
    ),
)
