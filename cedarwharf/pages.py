"""Home, services, projects, about, and quote pages."""

import reflex as rx

from cedarwharf.copy import HERO
from cedarwharf.ui import (
    area_list,
    contact_cards,
    fact_row,
    gallery,
    gallery_preview,
    hero,
    job_grid,
    lightbox,
    mast,
    quote_panel,
    reason_grid,
    review_list,
    service_rows,
    shell,
)

_SERVICES_LEDE = (
    "Most of the work is houses. Some of it is a tenant space or a shop office. "
    "If it needs a permit and a crew, ask."
)
_WORK_LEDE = (
    "Sample projects for this preview, so you can see how a finished job would read. "
    "Swap in your own."
)
_GALLERY_LEDE = (
    "Sample photos for this preview, standing in for finished jobs. "
    "Swap the files and captions in one list when the real pictures are ready."
)
_REVIEWS_LEDE = (
    "Sample comments for this preview. They are not quotes from real customers."
)
_AREA_LEDE = (
    "The shop in this preview sits in SODO. The crew works Seattle and neighborhoods "
    "a short drive away. Farther out, ask."
)
_QUOTE_LEDE = (
    "Share the neighborhood, the rough budget, and what you want done. "
    "A real site would put this in front of the estimator. This one stops on the page."
)


def home_page() -> rx.Component:
    return shell(
        "/",
        hero(),
        rx.el.div(gallery_preview(), class_name="page-stack"),
    )


def services_page() -> rx.Component:
    return shell(
        "/services",
        rx.el.div(
            mast("Services", "What we build", _SERVICES_LEDE),
            service_rows(),
            class_name="page-stack",
        ),
    )


def projects_page() -> rx.Component:
    return shell(
        "/projects",
        rx.el.div(
            mast("Projects", "Jobs in this tone", _WORK_LEDE),
            job_grid(),
            rx.el.section(
                rx.el.div(
                    rx.el.div(
                        rx.el.p("Gallery", class_name="kicker"),
                        rx.el.h2("Previous work", id="gallery-title"),
                    ),
                    class_name="section-head",
                ),
                rx.el.p(_GALLERY_LEDE, class_name="lede"),
                gallery(),
                class_name="slab gallery-slab",
                id="gallery",
                aria_labelledby="gallery-title",
            ),
            lightbox(),
            class_name="page-stack",
        ),
    )


def about_page() -> rx.Component:
    return shell(
        "/about",
        rx.el.div(
            mast("About", "Why crews hire a lead like this", HERO["sub"]),
            reason_grid(),
            fact_row(),
            rx.el.section(
                rx.el.p("Reviews", class_name="kicker"),
                rx.el.h2("How the work gets described"),
                rx.el.p(_REVIEWS_LEDE, class_name="lede"),
                review_list(),
                class_name="slab",
            ),
            rx.el.section(
                rx.el.p("Service area", class_name="kicker"),
                rx.el.h2("Seattle and close-in"),
                rx.el.p(_AREA_LEDE, class_name="lede"),
                area_list(),
                rx.el.p(
                    "Put your Washington contractor registration and insurance carrier here.",
                    class_name="fine",
                ),
                class_name="slab",
            ),
            class_name="page-stack",
        ),
    )


def quote_page() -> rx.Component:
    return shell(
        "/quote",
        rx.el.div(
            mast("Get a quote", "Tell us the job", _QUOTE_LEDE),
            quote_panel(),
            rx.el.p(
                "Call if the job is already moving. The form is for everything else.",
                class_name="lede contact-intro",
            ),
            contact_cards(),
            class_name="page-stack",
        ),
    )
