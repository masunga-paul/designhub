from fasthtml.common import *
from monsterui.franken import *
from layout import MainLayout
from data_store import PORTFOLIO_ITEMS, SITE_CONFIG
from lucide_icons import icon_sparkles, icon_arrow_right

def ProjectsRoute(filter_cat: str = "All"):
    header = Div(
        Div(
            
            H1(SITE_CONFIG.get("projects_title", "Portfolio Showcase"), cls="text-4xl sm:text-5xl font-black text-white dark:text-slate-900 text-center mb-6 font-heading"),
            P(
                SITE_CONFIG.get("projects_subtitle", "Explore our delivered digital products."),
                cls="text-base text-slate-300 dark:text-slate-600 text-center max-w-3xl mx-auto leading-relaxed"
            ),

            cls="max-w-7xl mx-auto px-6 py-16 text-center"
        ),
        cls="bg-gradient-to-b from-slate-950 via-slate-900 to-sky-950 dark:from-sky-50/70 dark:via-slate-50 dark:to-white border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )

    # Category Filter Buttons
    categories = ["All", "Web", "Mobile", "UI/UX", "Graphics", "Data"]
    
    filter_buttons = []
    for cat in categories:
        is_active = (filter_cat.lower() == cat.lower())
        btn_cls = "bg-sky-600 text-white font-black shadow-md" if is_active else "bg-slate-900 dark:bg-white text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-slate-900 border border-slate-800 dark:border-slate-200"
        btn = A(
            cat if cat == "All" else f"{cat} Projects",
            href=f"/portfolio?cat={cat}",
            cls=f"px-5 py-2.5 rounded-full text-xs font-bold uppercase tracking-wider transition-all font-heading {btn_cls}"
        )
        filter_buttons.append(btn)

    filter_bar = Div(
        Div(*filter_buttons, cls="flex flex-wrap justify-center gap-3"),
        cls="max-w-7xl mx-auto px-6 py-10"
    )

    # Filter Items
    if filter_cat.lower() == "all":
        items = PORTFOLIO_ITEMS
    else:
        items = [item for item in PORTFOLIO_ITEMS if item["discipline"].lower() == filter_cat.lower()]

    cards = []
    for item in items:
        card = Div(
            Div(
                Img(
                    src=item["src"],
                    alt=item["title"],
                    cls="w-full h-56 object-cover rounded-t-2xl group-hover:scale-105 transition-transform duration-300"
                ),
                Span(item["category"], cls="absolute top-4 left-4 bg-slate-950/90 backdrop-blur-md text-white text-[10px] font-black uppercase tracking-wider px-3.5 py-1 rounded-full shadow font-heading"),
                cls="relative overflow-hidden rounded-t-2xl"
            ),
            Div(
                P(f"Client: {item['client']}", cls="text-[11px] font-semibold text-slate-400 dark:text-slate-500 mb-1"),
                H3(item["title"], cls="text-lg font-extrabold text-white dark:text-slate-900 mb-2 group-hover:text-sky-400 dark:group-hover:text-sky-600 transition-colors font-heading"),
                P(item["desc"], cls="text-xs text-slate-300 dark:text-slate-600 mb-4 leading-relaxed"),
                Div(
                    Span(f"Stack: {item['tools']}", cls="text-[11px] font-bold text-sky-400 dark:text-sky-700 bg-sky-950/60 dark:bg-sky-50 px-2.5 py-1 rounded-md border border-sky-800 dark:border-sky-200 inline-block font-heading"),
                    cls="pt-4 border-t border-slate-800 dark:border-slate-200"
                ),
                cls="p-6"
            ),
            cls="bg-slate-900 dark:bg-white rounded-2xl shadow-sm hover:shadow-xl border border-slate-800 dark:border-slate-200 overflow-hidden transition-all group"
        )
        cards.append(card)

    grid = Div(
        Div(*cards if cards else [P("No projects found under this filter category.", cls="text-center text-sm text-slate-400 py-12 col-span-full")], cls="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"),
        cls="max-w-7xl mx-auto px-6 py-6 pb-20"
    )

    # CTA Section
    cta = Div(
        Div(
            Div(
                H2("Have a Similar Project Requirement?", cls="text-3xl font-black text-white mb-4 font-heading"),
                P("Contact our team in Mwenge, Dar es Salaam for custom scope estimations and technical proposals.", cls="text-sm text-sky-100 max-w-2xl mx-auto mb-8 leading-relaxed"),
                A(
                    Span("Request Project Quote"),
                    icon_arrow_right("w-4 h-4 ml-1"),
                    href="/contact",
                    cls="bg-white hover:bg-sky-50 text-slate-900 font-black text-xs uppercase tracking-wider px-8 py-4 rounded-full shadow-lg transition-all inline-flex items-center gap-2 font-heading"
                ),
                cls="text-center py-16 px-6"
            ),
            cls="max-w-6xl mx-auto rounded-3xl bg-gradient-to-r from-sky-600 via-blue-700 to-indigo-800 shadow-2xl overflow-hidden my-12"
        ),
        cls="px-6"
    )

    return MainLayout(
        Div(
            header,
            filter_bar,
            grid,
            cta,
            cls="w-full bg-slate-950 dark:bg-slate-50 transition-colors duration-200"
        ),
        title="Portfolio Showcase | Designhub - Dar es Salaam"
    )
