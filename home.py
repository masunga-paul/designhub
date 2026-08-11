# home.py
from fasthtml.common import *
from layout import shell, section_title



HERO_IMG = "/public/my_image.png"
INTRO_IMG = "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=900&q=80&auto=format&fit=crop"

SERVICES = [
    ("", "Graphic Design",  "Logos, brand identity, print and social creatives that make you unforgettable."),
    ("", "UI/UX Design",    "Wireframes, prototypes and pixel-perfect Figma interfaces users love."),
    ("", "Web Development", "Fast, responsive websites and web apps built on modern stacks."),
    ("", "Data Analysis",   "Clean data, sharp insights and dashboards in Python & R."),
]
LANGS = ["Python", "R", "Ruby", "PHP", "JavaScript"]

def hero():
    return Div(
        Div(
            P("This is Design Hub", cls="text-lg text-gray-200"),
            H1("UI/UX & Graphic", Br(), "Design Agency", cls="text-5xl md:text-6xl font-bold mt-3"),
            P("We are a creative agency specialised in Graphic Design, UI/UX Design, "
              "Web Development and Data Analysis.", cls="text-gray-300 mt-6 max-w-md"),
            P("We hear the noise of the human mind — and that makes us good designers.",
              cls="text-gray-400 mt-4 max-w-md"),
            Div(
                A("▶  Watch Intro", href="#", cls="pill px-6 py-3",
                  hx_get="/intro", hx_target="#intro-slot", hx_swap="innerHTML"),
                A("◆  View Portfolio", href="/portfolio", cls="pill px-6 py-3",
                  hx_get="/portfolio", hx_target="#content", hx_swap="innerHTML", hx_push_url="true"),
                cls="flex gap-4 mt-10"),
            Div(id="intro-slot", cls="mt-6"),
            cls="flex-1"),
        Div(
            Div(cls="blob absolute w-64 h-96 top-6 left-1/4"),
            Img(src= HERO_IMG, alt="Design Hub lead designer",
                cls="relative rounded-2xl w-72 md:w-96 object-cover h-[28rem] "
                    "shadow-2xl shadow-purple-900/50"),
            cls="relative flex-1 flex justify-center py-10"),
        cls="flex flex-col md:flex-row items-center gap-10 py-14",
    )

def services():
    cards = [Div(P(i, cls="text-4xl"), H3(t, cls="font-bold text-xl mt-4"),
                 P(d, cls="text-gray-400 mt-2 text-sm"),
                 cls="card-dark p-6 hover:-translate-y-1 transition")
             for i, t, d in SERVICES]
    return Div(
        section_title("What we do", "My Service"),
        Div(*cards, cls="grid md:grid-cols-2 lg:grid-cols-4 gap-6"),
        id="services", cls="py-14",
    )

def langs():
    return Div(
        P("We code in:", cls="text-gray-400"),
        Div(*[Span(l, cls="pill px-4 py-1.5 text-sm") for l in LANGS],
            cls="flex flex-wrap gap-3 mt-4"),
        cls="card-dark px-8 py-6 flex flex-col md:flex-row md:items-center gap-4 justify-between",
    )

def register(app):
    @app.get("/")
    def index(req):
        return shell(req, "Home", "/", hero(),
                     Div(A("My Service", href="#services", cls="pill px-8 py-3"),
                         cls="flex justify-center pb-6"),
                     services(), langs())

    @app.get("/intro")
    def intro():   # HTMX fragment only
        return Div(
            Img(src=INTRO_IMG, cls="rounded-xl w-full md:w-72 h-44 object-cover"),
            Div(H3("Inside Design Hub", cls="font-bold text-xl"),
                P("How we blend psychology, design and code to build products "
                  "people remember.", cls="text-gray-400 mt-2")),
            cls="card-dark p-5 flex flex-col md:flex-row gap-5 items-center")