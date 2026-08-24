# about_me.py
from fasthtml.common import *
from layout import shell, section_title

ABOUT_IMG = "https://images.unsplash.com/photo-1552664730-d307ca884978?w=800&q=80&auto=format&fit=crop"
HERO_IMG = "/public/my_image.png"

CODE_SKILLS = [("Python", 95), ("JavaScript", 90), ("R", 85), ("PHP", 80), ("Ruby", 75)]
TOOLS = [
    ("", "Adobe Photoshop", 98), ("", "Adobe Illustrator", 95), ("", "Figma", 96),
    ("", "Affinity Photo", 90),  ("", "Pixelmator Pro", 88),   ("", "Apple Motion", 85),
    ("", "Final Cut Pro", 90),   ("", "Adobe Premiere Pro", 92), ("", "After Effects", 88),
]

def bar(icon, name, pct):
    return Div(
        P(f"{icon} {name}", cls="text-sm text-gray-300 mb-2"),
        Div(Div(cls="bar-fill", style=f"width:{pct}%"), cls="bar"),
        cls="mb-5")

def story():
    return Div(
        Div(Div(cls="blob absolute w-40 h-64 -top-4 -left-4"),
            Img(src= HERO_IMG, cls="relative rounded-2xl w-full h-80 object-cover"),
            cls="relative flex-1"),
        Div(P("About Me", cls="grad-text uppercase tracking-widest text-sm font-semibold"),
            H2("Designers, developers & data nerds", cls="text-4xl font-bold mt-2"),
            P("Before we dove into design we worked across ad agencies and restaurants, "
              "where we met so many people. That helped us understand people's psychology — "
              "and that is what makes Design Hub a good design partner.", cls="text-gray-300 mt-6"),
            P("Today we help brands look beautiful, work smoothly and decide with data.",
              cls="text-gray-400 mt-4"),
            cls="flex-1"),
        cls="flex flex-col md:flex-row gap-12 items-center py-14")

def register(app):
    @app.get("/about")
    def about(req):
        return shell(req, "About Me", "/about",
            story(),
            Div(section_title("Languages", "Programming Skills"),
                Div(*[bar("⌨", n, p) for n, p in CODE_SKILLS], cls="grid md:grid-cols-2 gap-x-12"),
                cls="card-dark p-8 mb-10"),
            Div(section_title("Toolkit", "Software Proficiency"),
                Div(*[bar(i, n, p) for i, n, p in TOOLS], cls="grid md:grid-cols-2 gap-x-12")))