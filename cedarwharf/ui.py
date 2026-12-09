"""Shared chrome, gallery, and quote form for the multi-page site."""

import reflex as rx
from reflex.components.react_router import link as route_link

from cedarwharf.copy import (
    BUDGETS,
    BUSINESS,
    FACTS,
    FORM_NOTE,
    FOOTER_NOTE,
    GALLERY,
    HERO,
    NEIGHBORHOODS,
    PROJECT_TYPES,
    PROJECTS,
    REASONS,
    REVIEWS,
    SERVICES,
    TIMELINES,
)
from cedarwharf.keys import bind_keys, bind_scroll
from cedarwharf.mode import STATIC

if STATIC:
    from cedarwharf.browser import (
        CLIENT_VARS,
        caption,
        close_lightbox,
        close_menu,
        count_label,
        gallery_index,
        gallery_next,
        gallery_prev,
        lightbox_open,
        menu_open,
        open_lightbox,
        quote_error,
        quote_submitted,
        quote_thanks,
        reset_quote,
        show_photo,
        submit_quote,
        toggle_menu,
    )
else:
    from cedarwharf.state import SiteState

    CLIENT_VARS = ()
    menu_open = SiteState.menu_open
    toggle_menu = SiteState.toggle_menu
    close_menu = SiteState.close_menu
    gallery_index = SiteState.gallery_index
    gallery_prev = SiteState.gallery_prev
    gallery_next = SiteState.gallery_next
    lightbox_open = SiteState.lightbox_open
    open_lightbox = SiteState.open_lightbox
    close_lightbox = SiteState.close_lightbox
    quote_submitted = SiteState.submitted
    quote_error = SiteState.error
    quote_thanks = SiteState.thanks
    reset_quote = SiteState.reset_quote
    submit_quote = SiteState.submit_quote
    show_photo = SiteState.show_photo
    caption = SiteState.gallery_caption
    count_label = SiteState.gallery_count


_menu = menu_open if not STATIC else menu_open.value
_lightbox = lightbox_open if not STATIC else lightbox_open.value
_submitted = quote_submitted if not STATIC else quote_submitted.value
_error = quote_error if not STATIC else quote_error.value
_thanks = quote_thanks if not STATIC else quote_thanks.value
_index = gallery_index if not STATIC else gallery_index.value

NAV = (
    ("Home", "/"),
    ("Services", "/services"),
    ("Projects", "/projects"),
    ("About", "/about"),
)


def _slug(title: str) -> str:
    slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in title)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")


def _click(handler):
    return handler if not STATIC else handler()


def _photo(photo: dict) -> str:
    return rx.asset(photo["file"])


def _chevron(points_left: bool) -> rx.Component:
    path = "M14 6 L8 12 L14 18" if points_left else "M10 6 L16 12 L10 18"
    return rx.el.svg(
        rx.el.path(
            d=path,
            fill="none",
            stroke="currentColor",
            stroke_width="2.4",
            stroke_linecap="square",
            stroke_linejoin="miter",
        ),
        view_box="0 0 24 24",
        width="22",
        height="22",
        aria_hidden="true",
        class_name="chevron",
    )


def _link(*children, href: str, class_name: str, current: str | None = None) -> rx.Component:
    """Client-side route link. ``current`` is this page's path, used for the active style."""
    route = href.split("#", 1)[0] or "/"
    name = f"{class_name} is-active" if current == route else class_name
    extra = {"aria_current": "page"} if current == route else {}
    return route_link(
        *children,
        href=href,
        class_name=name,
        on_click=_click(close_menu),
        **extra,
    )


def _field(label: str, name: str, **props) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.input(name=name, class_name="field", required=True, **props),
        class_name="field-label",
    )


def _select(label: str, name: str, placeholder: str, options: list[str]) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.select(
            rx.el.option(placeholder, value=""),
            *[rx.el.option(option, value=option) for option in options],
            name=name,
            class_name="field field-select",
            required=True,
            default_value="",
        ),
        class_name="field-label",
    )


def header(current: str) -> rx.Component:
    return rx.el.header(
        rx.el.div(class_name="hazard-bar", aria_hidden="true"),
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.el.span("Call", class_name="util-kicker"),
                    rx.el.span(BUSINESS["phone_display"], class_name="util-phone-num"),
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="util-phone",
                ),
                _link("Get a Quote", href="/quote", class_name="util-cta", current=current),
                class_name="wrap util-row",
            ),
            class_name="util",
        ),
        rx.el.div(
            rx.el.div(
                _link(
                    rx.el.span(BUSINESS["mark"], class_name="logo-mark", aria_hidden="true"),
                    rx.el.span(
                        rx.el.span(BUSINESS["short"], class_name="logo-name"),
                        rx.el.span(BUSINESS["trade"], class_name="logo-trade"),
                        class_name="logo-words",
                    ),
                    href="/",
                    class_name="logo",
                ),
                rx.el.nav(
                    *[
                        _link(label, href=href, class_name="nav-link", current=current)
                        for label, href in NAV
                    ],
                    id="site-nav",
                    class_name=rx.cond(_menu, "nav-links is-open", "nav-links"),
                    aria_label="Primary",
                ),
                rx.el.button(
                    rx.el.span(class_name="burger-line"),
                    rx.el.span(class_name="burger-line"),
                    rx.el.span(class_name="burger-line"),
                    type="button",
                    class_name=rx.cond(_menu, "nav-toggle is-open", "nav-toggle"),
                    aria_label=rx.cond(_menu, "Close menu", "Open menu"),
                    aria_expanded=_menu,
                    aria_controls="site-nav",
                    on_click=_click(toggle_menu),
                ),
                class_name="wrap nav-row",
            ),
            rx.cond(
                _menu,
                rx.el.button(
                    type="button",
                    class_name="nav-backdrop",
                    aria_label="Close menu",
                    on_click=_click(close_menu),
                ),
            ),
            class_name="nav",
        ),
        class_name="site-header",
    )


def footer(current: str) -> rx.Component:
    return rx.el.footer(
        rx.el.div(class_name="hazard-bar", aria_hidden="true"),
        rx.el.div(
            rx.el.p(BUSINESS["name"], class_name="footer-name"),
            rx.el.p(
                "General contracting for Seattle houses and small commercial jobs.",
                class_name="footer-tag",
            ),
            rx.el.div(
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                ),
                rx.el.span(f"{BUSINESS['street']}, {BUSINESS['city_line']}"),
                rx.el.span(BUSINESS["hours"]),
                class_name="footer-contact",
            ),
            rx.el.nav(
                *[
                    _link(label, href=href, class_name="footer-link", current=current)
                    for label, href in NAV
                ],
                _link("Get a Quote", href="/quote", class_name="footer-link", current=current),
                class_name="footer-nav",
                aria_label="Footer",
            ),
            rx.el.p(FOOTER_NOTE, class_name="footer-note"),
            class_name="wrap footer-inner",
        ),
        class_name="site-footer",
    )


def shell(current: str, *children) -> rx.Component:
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip"),
        rx.el.div(
            rx.el.div(class_name="site-bg-photo"),
            rx.el.div(class_name="site-bg-shade"),
            class_name="site-bg",
            aria_hidden="true",
        ),
        rx.el.div(
            *CLIENT_VARS,
            bind_keys(),
            bind_scroll(),
            header(current),
            rx.el.main(*children, id="main", class_name="main", tab_index=-1),
            footer(current),
            class_name="page",
        ),
        class_name="shell",
    )


def mast(kicker: str, title: str, lede: str) -> rx.Component:
    return rx.el.header(
        rx.el.p(kicker, class_name="kicker"),
        rx.el.h1(title),
        rx.el.p(lede, class_name="lede"),
        class_name="mast",
    )


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(HERO["eyebrow"], class_name="kicker"),
            rx.el.h1(
                rx.el.span(HERO["title_lead"], class_name="h1-line"),
                rx.el.span(HERO["title_accent"], class_name="h1-line h1-accent"),
            ),
            rx.el.p(HERO["sub"], class_name="lede hero-sub"),
            rx.el.div(
                _link("Request a quote", href="/quote", class_name="btn btn-primary btn-xl"),
                rx.el.a(
                    f"Call {BUSINESS['phone_display']}",
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="btn btn-ghost btn-xl",
                ),
                class_name="hero-actions",
            ),
            class_name="wrap hero-copy",
        ),
        service_strip(),
        class_name="hero",
        aria_label="Introduction",
    )


def service_strip() -> rx.Component:
    return rx.el.nav(
        rx.el.div(class_name="hazard-bar", aria_hidden="true"),
        rx.el.div(
            *[
                _link(
                    rx.el.span(f"{index:02d}", class_name="strip-num"),
                    rx.el.span(item["title"], class_name="strip-title"),
                    href=f"/services#{_slug(item['title'])}",
                    class_name="strip-item",
                )
                for index, item in enumerate(SERVICES, start=1)
            ],
            class_name="wrap strip-row",
        ),
        class_name="service-strip",
        aria_label="Services",
    )


def gallery_preview() -> rx.Component:
    picks = (GALLERY[2], GALLERY[0], GALLERY[5])
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p("Gallery", class_name="kicker"),
                rx.el.h2("Previous work", id="preview-title"),
            ),
            _link("All projects", href="/projects", class_name="btn btn-primary"),
            class_name="section-head",
        ),
        rx.el.p(
            "Sample photos for this preview, standing in for finished jobs. Swap the files and captions in one list when the real pictures are ready.",
            class_name="lede",
        ),
        rx.el.div(
            *[
                _link(
                    rx.el.img(src=_photo(photo), alt=photo["alt"]),
                    rx.el.span(photo["caption"], class_name="preview-cap"),
                    href="/projects",
                    class_name="preview-tile" + (" preview-large" if index == 0 else ""),
                )
                for index, photo in enumerate(picks)
            ],
            class_name="preview-grid",
        ),
        class_name="slab",
        aria_labelledby="preview-title",
    )


def service_rows() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.article(
                rx.el.span(f"{index:02d}", class_name="svc-num"),
                rx.el.div(
                    rx.el.h2(item["title"]),
                    rx.el.p(item["body"]),
                ),
                id=_slug(item["title"]),
                class_name="svc-row",
            )
            for index, item in enumerate(SERVICES, start=1)
        ],
        class_name="slab svc-sheet",
    )


def job_grid() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.article(
                rx.el.p(f"{index:02d}  {item['where']}", class_name="job-where"),
                rx.el.h2(item["title"]),
                rx.el.p(item["body"]),
                class_name="job-card",
            )
            for index, item in enumerate(PROJECTS, start=1)
        ],
        class_name="job-grid",
    )


def reason_grid() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.article(
                rx.el.span(f"{index:02d}", class_name="svc-num"),
                rx.el.h2(item["title"]),
                rx.el.p(item["body"]),
                class_name="reason-card",
            )
            for index, item in enumerate(REASONS, start=1)
        ],
        class_name="reason-grid",
    )


def fact_row() -> rx.Component:
    return rx.el.ul(
        *[
            rx.el.li(
                rx.el.span(number, class_name="svc-num"),
                rx.el.span(title, class_name="fact-title"),
                rx.el.span(body, class_name="fact-body"),
            )
            for number, title, body in FACTS
        ],
        class_name="fact-row",
    )


def review_list() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.figure(
                rx.el.blockquote(rx.el.p(item["quote"])),
                rx.el.figcaption(
                    rx.el.span(item["name"], class_name="review-name"),
                    rx.el.span(item["where"], class_name="review-where"),
                ),
                class_name="review" + (" review-lead" if index == 0 else ""),
            )
            for index, item in enumerate(REVIEWS)
        ],
        class_name="review-list",
    )


def area_list() -> rx.Component:
    return rx.el.ul(
        *[rx.el.li(name) for name in NEIGHBORHOODS],
        class_name="area-list",
    )


def _slide_index():
    return _index


def _track() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.img(src=_photo(photo), alt=photo["alt"], class_name="gal-slide")
            for photo in GALLERY
        ],
        class_name="gal-track",
        style={"--slide": _slide_index()},
    )


def _lightbox_track() -> rx.Component:
    """Same filmstrip, but each photo is only as large as the picture.

    The dark margin beside a contained photo is the backdrop, so a click there
    closes the lightbox. A click on the picture itself does not.
    """
    return rx.el.div(
        *[
            rx.el.div(
                rx.el.img(
                    src=_photo(photo),
                    alt=photo["alt"],
                    class_name="lb-img",
                    on_click=rx.stop_propagation,
                ),
                class_name="lb-slide",
            )
            for photo in GALLERY
        ],
        class_name="gal-track",
        style={"--slide": _slide_index()},
    )


def _gallery_meta() -> rx.Component:
    label = caption if not STATIC else caption()
    count = count_label if not STATIC else count_label()
    return rx.el.div(
        rx.el.p(label, class_name="gal-caption"),
        rx.el.p(count, class_name="gal-count"),
        class_name="gal-meta",
    )


def gallery() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                _track(),
                rx.el.button(
                    type="button",
                    class_name="gal-open",
                    id="gallery-stage",
                    aria_label="Open larger photo",
                    on_click=_click(open_lightbox),
                ),
                class_name="gal-viewport",
            ),
            rx.el.button(
                _chevron(True),
                type="button",
                id="gallery-prev",
                class_name="gal-arrow gal-prev",
                aria_label="Previous photo",
                on_click=_click(gallery_prev),
            ),
            rx.el.button(
                _chevron(False),
                type="button",
                id="gallery-next",
                class_name="gal-arrow gal-next",
                aria_label="Next photo",
                on_click=_click(gallery_next),
            ),
            class_name="gal-frame",
        ),
        _gallery_meta(),
        rx.el.div(
            *[
                rx.el.button(
                    rx.el.img(src=_photo(photo), alt="", class_name="gal-thumb-img"),
                    type="button",
                    class_name=rx.cond(_index == index, "gal-thumb is-on", "gal-thumb"),
                    aria_label=photo["caption"],
                    aria_pressed=rx.cond(_index == index, "true", "false"),
                    on_click=show_photo(index),
                )
                for index, photo in enumerate(GALLERY)
            ],
            class_name="gal-thumbs",
            role="tablist",
            aria_label="Choose a photo",
        ),
        class_name="gallery",
    )


def lightbox() -> rx.Component:
    return rx.cond(
        _lightbox,
        rx.el.div(
            rx.el.button(
                type="button",
                class_name="lb-backdrop",
                aria_label="Close photo",
                on_click=_click(close_lightbox),
            ),
            rx.el.div(
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="lightbox-prev",
                    class_name="gal-arrow lb-prev",
                    aria_label="Previous photo",
                    on_click=_click(gallery_prev),
                ),
                rx.el.figure(
                    rx.el.div(
                        _lightbox_track(),
                        class_name="lb-viewport",
                        id="lightbox-stage",
                        on_click=_click(close_lightbox),
                    ),
                    rx.el.figcaption(
                        rx.el.span(caption if not STATIC else caption()),
                        rx.el.span(
                            count_label if not STATIC else count_label(),
                            class_name="gal-count",
                        ),
                        class_name="lb-cap",
                    ),
                    class_name="lb-figure",
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="lightbox-next",
                    class_name="gal-arrow lb-next",
                    aria_label="Next photo",
                    on_click=_click(gallery_next),
                ),
                rx.el.button(
                    "X",
                    type="button",
                    id="lightbox-close",
                    class_name="lb-x",
                    aria_label="Close",
                    on_click=_click(close_lightbox),
                ),
                class_name="lb-ui",
                role="dialog",
                aria_modal="true",
                aria_label="Photo",
            ),
            class_name="lightbox",
        ),
    )


def quote_form() -> rx.Component:
    return rx.el.form(
        rx.cond(
            _error != "",
            rx.el.p(_error, class_name="form-error", role="alert"),
        ),
        rx.el.div(
            _field("Name", "name", type="text", auto_complete="name", max_length=80),
            _field("Phone", "phone", type="tel", auto_complete="tel", max_length=30),
            _field("Email", "email", type="email", auto_complete="email", max_length=120),
            _select("Project type", "project_type", "Select a project type", PROJECT_TYPES),
            _field(
                "Address or neighborhood",
                "neighborhood",
                type="text",
                auto_complete="street-address",
                max_length=120,
            ),
            _select("Budget range", "budget", "Select a budget", BUDGETS),
            rx.el.div(
                _select("Timeline", "timeline", "Select a timeline", TIMELINES),
                class_name="span-2",
            ),
            rx.el.label(
                rx.el.span(
                    "Project description",
                    rx.el.span(" *", class_name="req"),
                    class_name="field-name",
                ),
                rx.el.textarea(
                    name="description",
                    class_name="field field-area",
                    required=True,
                    rows="5",
                    min_length=8,
                    max_length=2000,
                    placeholder="What needs to happen, and what is already decided?",
                ),
                class_name="field-label span-2",
            ),
            class_name="form-grid",
        ),
        rx.el.p(FORM_NOTE, class_name="form-note"),
        rx.el.button(
            "Request a quote",
            class_name="btn btn-primary btn-block",
            **(
                {"type": "submit"}
                if not STATIC
                else {"type": "button", "on_click": submit_quote()}
            ),
        ),
        id="quote-form",
        class_name="quote-form",
        no_validate=True,
        **({} if STATIC else {"on_submit": submit_quote}),
    )


def confirmation() -> rx.Component:
    return rx.el.div(
        rx.el.span(class_name="confirm-mark", aria_hidden="true"),
        rx.el.p("Request received", class_name="kicker"),
        rx.el.p(_thanks, class_name="confirm-copy", role="status"),
        rx.el.button(
            "Write another note",
            type="button",
            class_name="btn btn-ghost",
            on_click=_click(reset_quote),
        ),
        class_name="confirm",
    )


def quote_panel() -> rx.Component:
    return rx.el.div(
        rx.cond(_submitted, confirmation(), quote_form()),
        class_name="slab quote-slab",
    )


def contact_cards() -> rx.Component:
    cards = (
        ("Phone", rx.el.a(BUSINESS["phone_display"], href=f"tel:{BUSINESS['phone_tel']}")),
        (
            "Email",
            rx.el.a(
                BUSINESS["email"].split("@", 1)[0],
                "@",
                rx.el.wbr(),
                BUSINESS["email"].split("@", 1)[1],
                href=f"mailto:{BUSINESS['email']}",
            ),
        ),
        (
            "Shop",
            rx.el.span(
                BUSINESS["street"],
                rx.el.br(),
                BUSINESS["city_line"],
            ),
        ),
        ("Hours", rx.el.span(BUSINESS["hours"])),
    )
    return rx.el.div(
        *[
            rx.el.article(
                rx.el.p(label, class_name="card-label"),
                rx.el.div(value, class_name="card-value"),
                class_name="contact-card",
            )
            for label, value in cards
        ],
        class_name="contact-grid",
    )
