"""Check every Hugo article and its persistent identity in the generated RSS feed."""

from pathlib import Path
import tomllib
import xml.etree.ElementTree as ET

base = "https://proofs.rs/blog/"
items = ET.parse("public/rss.xml").findall("./channel/item")
articles = {item.findtext("link"): item for item in items}
assert len(articles) == len(items) > 0
guids = [item.findtext("guid") for item in items]
assert all(guids) and len(set(guids)) == len(guids)

for source in Path("content").rglob("*.md"):
    meta = tomllib.loads(source.read_text().split("+++", 2)[1])
    if meta.get("draft"):
        continue
    path = meta["slug"] + "/"
    item = articles[base + path]
    assert item.findtext("title") == meta["title"], source
    assert item.findtext("guid") == meta.get("rss_guid", base + path), source
    assert item.findtext("{http://purl.org/rss/1.0/modules/content/}encoded"), source
    assert (Path("public") / path / "index.html").is_file(), source
