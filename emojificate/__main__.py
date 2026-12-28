import sys
import click

from .filter import TWITTER_CDN, emojificate
from .defaults import DEFAULT_CSS_CLASS, DEFAULT_FILETYPE


@click.command()
@click.argument("input_string")
@click.option(
    "--filetype", help="File type for image (PNG, SVG)", default=DEFAULT_FILETYPE
)
@click.option(
    "--css-class", help="CSS class to use for images", default=DEFAULT_CSS_CLASS
)
@click.option("--cdn", help="Twemoji CDN base URL", default=TWITTER_CDN)
def cli(input_string, filetype, css_class, cdn):
    """emojificate.py -- turns text with emoji into text with accessible emoji"""
    print(emojificate(input_string, filetype=filetype.lower(), css_class=css_class, cdn=cdn))


if __name__ == "__main__":
    cli()
