import reflex as rx

config = rx.Config(
    app_name="Introduction",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)