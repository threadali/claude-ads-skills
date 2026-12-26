"""Read a saved landing page and set it beside the ad that sends people to it.

Standard library only. It reads one HTML file that you saved, opens nothing on the web and
sends nothing. It counts and quotes. It cannot judge whether the page is persuasive.

    python read_page.py page.html --ad "Electric Standing Desks From $349" --search "electric standing desk"
"""
import argparse
import re
import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template", "svg"}
VOID = {"input", "img", "br", "hr", "meta", "link", "source", "area", "base", "col", "embed", "track", "wbr"}
SMALL = {"a", "an", "and", "the", "for", "from", "in", "of", "on", "to", "with", "your", "our", "you", "at", "by", "or", "is"}
PRICE = re.compile(r"[$€£]\s?\d[\d,]*(?:\.\d{2})?")
PHONE = re.compile(r"(?<![\d$€£.,])\+?\(?\d{3,5}\)?[\s-]\d{3,4}(?:[\s-]\d{3,4})?(?![\d,.]\d)")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.text, self.main, self.heads = [], [], [], []
        self.title, self.viewport, self.tel = "", "", 0
        self.links, self.nav_links, self.buttons, self.forms = 0, 0, [], []
        self.current = None

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag not in VOID:
            self.stack.append(tag)
        if tag == "meta" and a.get("name", "").lower() == "viewport":
            self.viewport = a.get("content", "")
        if tag in ("h1", "h2"):
            self.current = [tag, ""]
            self.heads.append(self.current)
        if tag == "a":
            href = a.get("href", "").strip()
            self.links += 1
            self.nav_links += any(t in self.stack for t in ("nav", "header", "footer"))
            self.tel += href.lower().startswith("tel:")
            looks = re.search(r"\b(btn|button|cta)", a.get("class", "").lower()) or a.get("role") == "button"
            if looks:
                self.current = ["button", "", href or "no link"]
                self.buttons.append(self.current)
        if tag == "button":
            self.current = ["button", "", "form or script"]
            self.buttons.append(self.current)
        if tag == "form":
            self.forms.append([])
        if tag in ("input", "select", "textarea") and self.forms:
            kind = a.get("type", "text" if tag == "input" else tag).lower()
            if tag == "input" and kind == "submit":
                self.buttons.append(["button", a.get("value", "Submit"), "form or script"])
            elif kind not in ("hidden", "button", "image", "reset"):
                self.forms[-1].append((a.get("name") or a.get("id") or "unnamed", "required" in a, kind))

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass
        if tag in ("h1", "h2", "a", "button"):
            self.current = None

    def handle_data(self, data):
        if "title" in self.stack and "svg" not in self.stack:
            self.title += data
            return
        if any(t in SKIP for t in self.stack) or not data.strip():
            return
        words = " ".join(data.split())
        self.text.append(words)
        if not any(t in self.stack for t in ("nav", "header", "footer")):
            self.main.append(words)
        if self.current is not None:
            self.current[1] = (self.current[1] + " " + words).strip()


def words_of(text):
    """Lower case words with a plural s removed, so desks and desk count as one."""
    found = re.findall(r"[a-z0-9]+", (text or "").lower().replace("'", ""))
    return {w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in found if w not in SMALL}


def amounts(text):
    return [re.sub(r"\.00$", "", p.replace(" ", "")) for p in PRICE.findall(text or "")]


def main():
    parser = argparse.ArgumentParser(description="Read a saved landing page beside its ad.")
    parser.add_argument("file")
    parser.add_argument("--ad", default="", help="the ad headline or main promise")
    parser.add_argument("--search", default="", help="the search or theme behind the click")
    parser.add_argument("--first", type=int, default=60, help="how many words count as the top of the page (default 60)")
    args = parser.parse_args()

    with open(args.file, encoding="utf-8-sig", errors="replace") as handle:
        page = Page()
        page.feed(handle.read())
    main_text = " ".join(page.main)
    all_text = " ".join(page.text)
    count = len(main_text.split())
    if count < 40:
        print(f"WARNING. Only {count} words found in the page body. It is probably built by scripts, or this is a")
        print("consent or error page. Save it from a real browser after it loads and run this again.\n")
    h1 = [t for tag, t in page.heads if tag == "h1"]
    top = " ".join(main_text.split()[:args.first])

    print("## What the page says\n")
    print(f"- Title: {' '.join(page.title.split()) or 'none'}")
    print(f"- H1: {' / '.join(h1) or 'none'}")
    print(f"- First {args.first} words: {top}")
    print(f"- Words in the body: {count}")

    for label, text in (("ad", args.ad), ("search", args.search)):
        wanted = words_of(text)
        wanted = {w for w in wanted if not w.isdigit()}
        if not wanted:
            continue
        print(f"\n## Words of the {label} on the page\n")
        print("| Place | Found | Missing |")
        print("|---|---|---|")
        for place, body in (("H1", " ".join(h1)), ("Top of the page", top), ("Anywhere in the body", main_text)):
            here = words_of(body)
            print(f"| {place} | {', '.join(sorted(wanted & here)) or 'none'} | {', '.join(sorted(wanted - here)) or 'none'} |")

    print("\n## Things to look at\n")
    if args.ad and amounts(args.ad):
        seen = amounts(all_text)
        for price in amounts(args.ad):
            state = "is on the page" if price in seen else "is NOT on the page"
            print(f"- The ad price {price} {state}. Prices found: {', '.join(dict.fromkeys(seen)) or 'none'}")
    if len(h1) != 1:
        print(f"- {len(h1)} H1 headings. Find out which one a visitor sees first.")
    print(f"- {page.links} links, {page.nav_links} of them in the header, menu or footer.")
    for _, text, where in page.buttons:
        print(f"- Button \"{text or 'no text'}\" goes to {where}.")
    if not page.buttons:
        print("- No button found by tag or class. Look for the main action by eye.")
    for i, fields in enumerate(page.forms, 1):
        names = ", ".join(n + (" (required)" if r else "") for n, r, _ in fields)
        print(f"- Form {i} asks for {len(fields)} fields: {names or 'none'}")
    plain = PHONE.findall(main_text)
    if plain and not page.tel:
        print(f"- A phone number is written ({plain[0].strip()}) and no link lets a phone call it.")
    elif page.tel:
        print(f"- {page.tel} phone link(s) can be tapped.")
    zoom = page.viewport.replace(" ", "").lower()
    if not page.viewport:
        print("- No viewport tag, so a phone may show the page shrunk.")
    elif "user-scalable=no" in zoom or re.search(r"maximum-scale=1(\.0*)?(,|$)", zoom):
        print("- The viewport tag stops people zooming in.")
    print("\nThis read the saved file only. Speed, layout, pop ups, whether the form sends and whether the")
    print("page persuades were not checked.")


if __name__ == "__main__":
    main()
