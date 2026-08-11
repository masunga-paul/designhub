# portfolio.py
from fasthtml.common import *
from layout import shell, section_title

U = "https://images.unsplash.com/{}?w=800&q=80&auto=format&fit=crop"
CATS = [("all", "All"), ("graphic", "Graphic Design"), ("uiux", "UI/UX"),
        ("web", "Web Dev"), ("data", "Data Analysis")]

PROJECTS = [
    ("Nova Brand Identity", "graphic", U.format("photo-1561070791-2526d30994b5"), "Full identity system for a fintech startup."),
    ("Pulse Social Kit",    "graphic", U.format("photo-1626785774573-4b799315345d"), "30-day social media design system."),
    ("Safari Booking App",  "uiux",    U.format("photo-1581291518857-4e27b48ff24e"), "End-to-end UX for a travel booking app."),
    ("MediCare Dashboard",  "uiux",    U.format("photo-1559028012-481c04fa702d"), "Health analytics dashboard design."),
    ("Zanzibar E-commerce", "web",     U.format("photo-1547658719-da2b51169166"), "Storefront built with FastHTML + Tailwind."),
    ("DevBlog Platform",    "web",     U.format("photo-1498050108023-c5249f4df085"), "Developer blog with a Python backend."),
    ("Retail Insights BI",  "data",    U.format("photo-1551288049-bebda4e38f71"), "Sales dashboards built in R."),
    ("Churn Prediction",    "data",    U.format("photo-1460925895917-afdab827c52f"), "Python ML churn analysis for a telco."),
]

def filters(cat):
    btns = []
    for k, label in CATS:
        cls = "grad-btn px-5 py-2 text-sm" if k == cat else "pill px-5 py-2 text-sm"
        btns.append(Button(label, cls=cls,
                           hx_get=f"/portfolio?cat={k}", hx_target="#work-grid", hx_swap="innerHTML"))
    return Div(*btns, cls="flex flex-wrap gap-3 mb-10")

def work_grid(cat="all"):
    items = [p for p in PROJECTS if cat in ("all", p[1])]
    cards = [Div(
                Img(src=img, cls="h-48 w-full object-cover rounded-t-2xl"),
                Div(P(cat.upper(), cls="grad-text text-xs font-bold tracking-widest"),
                    H3(t, cls="font-bold text-lg mt-1"),
                    P(d, cls="text-gray-400 text-sm mt-2"), cls="p-5"),
                cls="card-dark overflow-hidden hover:-translate-y-1 transition")
             for t, cat_, img, d in items for cat in [cat_]]
    return Div(*cards, id="work-grid", cls="grid md:grid-cols-2 lg:grid-cols-3 gap-6")

def register(app):
    @app.get("/portfolio")
    def portfolio_page(req, cat: str = "all"):
        grid = work_grid(cat)
        if req.headers.get("HX-Request"):      # filter buttons only swap the grid
            return grid
        return shell(req, "Portfolio", "/portfolio",
                     section_title("Our work", "Portfolio"), filters(cat), grid)