# layout.py
from fasthtml.common import *
from monsterui.all import *          # MonsterUI: Tailwind + FrankenUI + DaisyUI theme

PHONE_DISPLAY = "+255 657 809 454"
PHONE_TEL     = "tel:+255657809454"
WHATSAPP_URL  = "https://wa.me/255657809454"

# ---- brand palette taken from the screenshot ----
CSS = """
:root{--bg:#0a0913;--panel:#151024;--purple:#a020f0;--violet:#7c3aed;--magenta:#d400ff;}
html{scroll-behavior:smooth}
body{background:var(--bg);color:#fff;font-family:'Ubuntu',system-ui,sans-serif;}
.grid-bg{background-image:linear-gradient(rgba(160,32,240,.06) 1px,transparent 1px),
         linear-gradient(90deg,rgba(160,32,240,.06) 1px,transparent 1px);
         background-size:64px 64px;}
.line{border:1px solid rgba(160,32,240,.25);}
.card-dark{background:rgba(21,16,36,.72);border:1px solid rgba(160,32,240,.25);border-radius:1rem;}
.pill{border:1px solid var(--purple);border-radius:9999px;color:#fff;}
.pill:hover{background:rgba(160,32,240,.15);}
.grad-btn{background:linear-gradient(90deg,var(--violet),var(--magenta));border-radius:.75rem;color:#fff;}
.grad-btn:hover{filter:brightness(1.15);}
.grad-text{background:linear-gradient(90deg,var(--violet),var(--magenta));
           -webkit-background-clip:text;background-clip:text;color:transparent;}
.blob{background:var(--purple);border-radius:3rem;transform:rotate(10deg);
      box-shadow:0 0 90px rgba(160,32,240,.55);}
.bar{height:.5rem;border-radius:9999px;background:rgba(160,32,240,.15);}
.bar-fill{height:100%;border-radius:9999px;
          background:linear-gradient(90deg,var(--violet),var(--magenta));}
.nav-active{color:#fff;border-bottom:2px solid var(--purple);}
.nav-idle{color:#9ca3af;border-bottom:2px solid transparent;}
.nav-idle:hover{color:#fff;border-bottom:2px solid var(--purple);}
.inp{width:100%;background:rgba(0,0,0,.35);border:1px solid rgba(160,32,240,.25);
     border-radius:.75rem;padding:.75rem 1rem;color:#fff;outline:none;}
.inp:focus{border-color:var(--purple);}
"""

def head(title):
    return Head(
        Title(f"Design Hub | {title}"),
        Meta(charset="utf-8"),
        Meta(name="viewport", content="width=device-width, initial-scale=1"),
        *Theme.slate.headers(),                      # MonsterUI dark theme headers
        Script(src="https://cdn.tailwindcss.com"),   # Tailwind CDN for custom utilities
        Script(src="https://unpkg.com/htmx.org@1.9.12"),
        Link(rel="stylesheet",
             href="https://fonts.googleapis.com/css2?family=Ubuntu:wght@400;500;700&display=swap"),
        Style(CSS),
    )

PAGES = [("/", "Home"), ("/about", "About Me"),
         ("/portfolio", "Portfolio"), ("/contact", "Contact")]

def navbar(active):
    links = [A(label, href=href,
               cls=("nav-active " if href == active else "nav-idle ") + "px-4 py-2 text-sm",
               hx_get=href, hx_target="#content", hx_swap="innerHTML", hx_push_url="true")
             for href, label in PAGES]
    return Div(
        A(Span(""), Span("Design Hub", cls="font-bold text-lg"),
          href="/", cls="flex items-center gap-2",
          hx_get="/", hx_target="#content", hx_swap="innerHTML", hx_push_url="true"),
        Nav(*links, cls="hidden md:flex items-center gap-2"),
        A("Hire Me", href="/hire", cls="grad-btn px-6 py-2.5 font-medium",
          hx_get="/hire", hx_target="#content", hx_swap="innerHTML", hx_push_url="true"),
        cls="max-w-6xl mx-auto mt-6 px-6 py-4 rounded-2xl line bg-black/30 "
            "flex items-center justify-between gap-4",
    )

def footer():
    return Footer(
        P("© 2026 Design Hub — Graphics • UI/UX • Web • Data", cls="text-gray-400 text-sm"),
        A(PHONE_DISPLAY, href=PHONE_TEL, cls="grad-text font-semibold"),
        cls="max-w-6xl mx-auto px-6 py-6 mt-16 line rounded-2xl "
            "flex flex-col md:flex-row items-center justify-between gap-2",
    )

def shell(req, title, active, *content):
    """Full page for normal visits, only #content fragment for HTMX requests."""
    frag = Div(*content, id="content", cls="max-w-6xl mx-auto px-6")
    if req.headers.get("HX-Request"):
        return frag
    return Html(
        head(title),
        Body(Div(cls="grid-bg min-h-screen pb-10")(
            navbar(active), Main(frag, cls="pt-4"), footer())),
        cls="dark",
    )

def section_title(kicker, title):
    return Div(P(kicker, cls="grad-text uppercase tracking-widest text-sm font-semibold"),
               H2(title, cls="text-4xl font-bold mt-2"), cls="mb-10")