from fasthtml.common import *
from monsterui.franken import *
from layout import MainLayout
from data_store import SITE_CONFIG, SERVICES_LIST, PORTFOLIO_ITEMS, TESTIMONIALS_LIST
from lucide_icons import (
    icon_map_pin, icon_globe, icon_smartphone, icon_layout, icon_palette,
    icon_bar_chart, icon_check_circle, icon_arrow_right, icon_sparkles,
    icon_star, icon_check, icon_sun, icon_moon
)

def homepage():
    # 1. Modern Gradient Hero Section (Base: Dark Mesh Gradient; dark: White Gradients)
    hero_section = Div(

        # Glowing accent circles background
        Div(
            cls="absolute top-1/4 left-10 w-96 h-96 bg-gradient-to-l from-sky-500/20 to-blue-500/20 dark:from-sky-200/30 dark:to-blue-200/30 rounded-full filter blur-3xl pointer-events-none"
        ),
        Div(
            cls="absolute bottom-10 right-10 w-96 h-96 bg-gradient-to-l from-sky-500/20 to-indigo-500/20 dark:from-blue-200/30 dark:to-sky-200/30 rounded-full filter blur-3xl pointer-events-none"
        ),
        
        Div(
            Div(
                # Left Column
                Div(
                    H1(

                        "Crafting ",
                        Span("Web Apps", cls="bg-gradient-to-r from-sky-400 via-blue-200 to-indigo-200 dark:from-sky-600 dark:via-blue-600 dark:to-indigo-900 bg-clip-text text-transparent underline decoration-sky-500/50 underline-offset-8"),
                        ", Mobile Systems & ",
                        Span("Data Intelligence", cls="bg-gradient-to-r from-sky-400 via-blue-300 to-indigo-300 dark:from-sky-600 dark:via-blue-600 dark:to-indigo-900 bg-clip-text text-transparent")
                        if SITE_CONFIG.get("hero_title") == "Crafting Web Apps, Mobile Systems & Data Intelligence"
                        else SITE_CONFIG.get("hero_title"),
                        cls="text-3xl sm:text-4xl lg:text-5xl font-black text-white dark:text-slate-900 leading-[1.15] mb-6 font-heading"
                    ),
                    P(
                        SITE_CONFIG.get("hero_subtitle", "Designhub is a full-spectrum digital studio based in Dar es Salaam. We empower African and global enterprises through high-performance Web Applications, Cross-Platform Mobile Apps, Human-Centered UI/UX Design, Corporate Graphics, and Projects Data Analytics."),
                        cls="text-base text-slate-300 dark:text-slate-700 leading-relaxed mb-8 max-w-2xl"
                    ),

                    # Discipline Badges
                    Div(
                        Span("Web Dev", cls="px-3 py-1.5 bg-slate-800/80 dark:bg-sky-100/80 text-sky-300 dark:text-sky-800 text-xs font-bold rounded-lg border border-slate-700 dark:border-sky-200 font-heading"),
                        Span("Mobile Apps", cls="px-3 py-1.5 bg-slate-800/80 dark:bg-sky-100/80 text-sky-300 dark:text-sky-800 text-xs font-bold rounded-lg border border-slate-700 dark:border-sky-200 font-heading"),
                        Span("UI/UX Design", cls="px-3 py-1.5 bg-slate-800/80 dark:bg-sky-100/80 text-sky-300 dark:text-sky-800 text-xs font-bold rounded-lg border border-slate-700 dark:border-sky-200 font-heading"),
                        Span("Graphics", cls="px-3 py-1.5 bg-slate-800/80 dark:bg-sky-100/80 text-sky-300 dark:text-sky-800 text-xs font-bold rounded-lg border border-slate-700 dark:border-sky-200 font-heading"),
                        Span("Data Analysis", cls="px-3 py-1.5 bg-slate-800/80 dark:bg-sky-100/80 text-sky-300 dark:text-sky-800 text-xs font-bold rounded-lg border border-slate-700 dark:border-sky-200 font-heading"),
                        cls="flex flex-wrap gap-2.5 mb-9"
                    ),
                    # Action Buttons & Dark Mode Toggle
                    Div(
                        A(
                            Span("Request a Quote"),
                            icon_arrow_right("w-4 h-4 ml-1"),
                            href="/contact",
                            cls="bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white px-7 py-3.5 rounded-full text-xs font-extrabold uppercase tracking-wider shadow-lg hover:shadow-sky-500/25 transition-all flex items-center justify-center gap-2 font-heading"
                        ),
                        A(
                            "View Portfolio",
                            href="/portfolio",
                            cls="bg-slate-800/80 dark:bg-white hover:bg-slate-800 dark:hover:bg-slate-100 text-white dark:text-slate-900 border border-slate-700 dark:border-slate-300 px-7 py-3.5 rounded-full text-xs font-extrabold uppercase tracking-wider backdrop-blur-md transition-all flex items-center justify-center font-heading"
                        ),
                        
                        cls="flex flex-col sm:flex-row flex-wrap gap-4 items-center"
                    ),
                    cls="w-full lg:w-1/2 flex flex-col justify-center"
                ),

                
                # Right Column: Showcase Frame
                Div(
                    Div(
                        Img(
                            src="photos/Man_coding_on_multiple_monitors_202608240913.jpeg",
                            alt="Designhub Studio Work",
                            cls="w-full h-[400px] sm:h-[460px] object-cover rounded-3xl shadow-2xl border-4 border-slate-800/80 dark:border-white"
                        ),
                        # Floating Badge 1
                        Div(
                            Div(
                                icon_check_circle("w-6 h-6 text-emerald-400 dark:text-emerald-600"),
                                cls="p-2 bg-emerald-950/80 dark:bg-emerald-100/80 rounded-xl border border-emerald-500/30 dark:border-emerald-300"
                            ),
                            Div(
                                P("30+ Delivered", cls="text-xs font-black text-white dark:text-slate-900 font-heading"),
                                P("Projects & Dashboards", cls="text-[10px] text-slate-300 dark:text-slate-600 font-medium"),
                            ),
                            cls="absolute -bottom-5 -left-4 sm:left-6 bg-slate-900/90 dark:bg-white/90 backdrop-blur-md p-4 rounded-2xl shadow-2xl border border-slate-700/80 dark:border-slate-200 flex items-center gap-3"
                        ),
                        # Floating Badge 2
                        Div(
                            Div(
                                icon_map_pin("w-6 h-6 text-sky-400 dark:text-sky-600"),
                                cls="p-2 bg-sky-950/80 dark:bg-sky-100/80 rounded-xl border border-sky-500/30 dark:border-sky-300"
                            ),
                            Div(
                                P("Dar es Salaam", cls="text-xs font-black text-white dark:text-slate-900 font-heading"),
                                P("Mwenge", cls="text-[10px] text-slate-300 dark:text-slate-600 font-medium"),
                            ),
                            cls="absolute -top-4 -right-2 sm:right-6 bg-slate-900/90 dark:bg-white/90 backdrop-blur-md p-3.5 rounded-2xl shadow-2xl border border-slate-700/80 dark:border-slate-200 flex items-center gap-3"
                        ),
                        cls="relative"
                    ),
                    cls="w-full lg:w-1/2 mt-10 lg:mt-0"
                ),
                cls="max-w-7xl mx-auto px-6 py-20 lg:py-28 flex flex-col lg:flex-row items-center justify-between gap-12 relative z-10"
            ),
            cls="w-full"
        ),
        cls="bg-gradient-to-br from-slate-950 via-slate-900 to-sky-950 dark:from-sky-50/80 dark:via-slate-50 dark:to-white w-full border-b border-slate-800 dark:border-slate-200 relative overflow-hidden transition-colors duration-200",
        style=" background-size: cover; background-position: center;"
    )


    # 2. 5 Core Disciplines Overview Grid
    service_cards = []
    for service in SERVICES_LIST:
        tools_html = [Span(tool, cls="px-2.5 py-1 bg-slate-800 dark:bg-slate-100 text-slate-200 dark:text-slate-800 text-[10px] font-bold rounded-md border border-slate-700 dark:border-slate-200 font-heading") for tool in service["tools"]]
        card = Div(
            Div(
                NotStr(service["icon_svg"]),
                Span(service["badge"], cls="text-[10px] font-extrabold uppercase tracking-wider text-sky-400 dark:text-sky-600 bg-sky-950/60 dark:bg-sky-50 px-2.5 py-1 rounded-full border border-sky-800 dark:border-sky-200 font-heading"),
                cls="flex justify-between items-start mb-5"
            ),
            H3(service["title"], cls="text-xl font-bold text-white dark:text-slate-900 mb-3 group-hover:text-sky-400 dark:group-hover:text-sky-600 transition-colors font-heading"),
            P(service["desc"], cls="text-xs text-slate-300 dark:text-slate-600 leading-relaxed mb-6 flex-grow"),
            Div(*tools_html, cls="flex flex-wrap gap-1.5 mb-6 pt-3 border-t border-slate-800 dark:border-slate-200"),
            A(
                Span("Learn More"),
                icon_arrow_right("w-3.5 h-3.5 ml-1"),
                href=f"/services#{service['title'].lower().replace(' ', '-')}",
                cls="text-xs font-extrabold text-sky-400 dark:text-sky-600 hover:text-sky-300 dark:hover:text-sky-700 flex items-center mt-auto font-heading"
            ),
            cls="bg-slate-900 dark:bg-white p-7 rounded-2xl shadow-sm hover:shadow-xl border border-slate-800 dark:border-slate-200 transition-all flex flex-col group h-full"
        )
        service_cards.append(card)

    services_section = Div(
        Div(
            Div(
                Span("OUR CORE EXPERTISE", cls="text-3xl font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-2 block text-center font-heading"),
                H2("5 Specialized Disciplines Under One Roof", cls="text-3xl font-black text-white dark:text-slate-900 text-center mb-4 font-heading"),
                P("Whether you need a complete web application, a seamless mobile app, responsive UI/UX prototypes, high-impact branding graphics, or deep data analytics dashboards, Designhub delivers precision.", cls="text-sm text-slate-300 dark:text-slate-600 text-center max-w-2xl mx-auto mb-14"),
            ),
            Div(*service_cards, cls="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"),
            cls="max-w-7xl mx-auto px-6 py-20"
        ),
        cls="bg-slate-950 dark:bg-slate-50/60 border-b border-slate-900 dark:border-slate-200 transition-colors duration-200"
    )

    # 3. Featured Portfolio Showcase
    portfolio_cards = []
    for item in PORTFOLIO_ITEMS[:6]:
        card = Div(
            Div(
                Img(
                    src=item["src"],
                    alt=item["title"],
                    cls="w-full h-52 object-cover rounded-t-2xl group-hover:scale-105 transition-transform duration-300"
                ),
                Span(item["category"], cls="absolute top-4 left-4 bg-slate-950/80 backdrop-blur-md text-white text-[10px] font-black uppercase tracking-wider px-3.5 py-1 rounded-full shadow font-heading"),
                cls="relative overflow-hidden rounded-t-2xl"
            ),
            Div(
                P(f"Client: {item['client']}", cls="text-[11px] font-semibold text-slate-400 dark:text-slate-500 mb-1"),
                H3(item["title"], cls="text-base font-extrabold text-white dark:text-slate-900 mb-2 group-hover:text-sky-400 dark:group-hover:text-sky-600 transition-colors line-clamp-1 font-heading"),
                P(item["desc"], cls="text-xs text-slate-300 dark:text-slate-600 line-clamp-2 mb-4 leading-relaxed"),
                Div(
                    Span(f"Stack: {item['tools']}", cls="text-[11px] font-bold text-sky-400 dark:text-sky-700 bg-sky-950/60 dark:bg-sky-50 px-2.5 py-1 rounded-md border border-sky-800 dark:border-sky-200 inline-block font-heading"),
                    cls="pt-3 border-t border-slate-800 dark:border-slate-200"
                ),
                cls="p-6"
            ),
            cls="bg-slate-900 dark:bg-white rounded-2xl shadow-sm hover:shadow-xl border border-slate-800 dark:border-slate-200 overflow-hidden transition-all group"
        )
        portfolio_cards.append(card)

    portfolio_section = Div(
        Div(
            Div(
                Div(
                    Span("PORTFOLIO SHOWCASE", cls="text-2xl font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-2 block font-heading"),
                    H2("Featured Projects & Case Studies", cls="text-3xl font-black text-white dark:text-slate-900 font-heading"),
                ),
                A(
                    Span("View Full Portfolio"),
                    icon_arrow_right("w-3.5 h-3.5 ml-1"),
                    href="/portfolio",
                    cls="bg-sky-600 hover:bg-sky-500 text-white text-xs font-extrabold uppercase tracking-wider px-6 py-3 rounded-full transition-colors self-start md:self-auto flex items-center font-heading shadow-md"
                ),
                cls="flex flex-col md:flex-row justify-between items-start md:items-end gap-4 mb-12"
            ),
            Div(*portfolio_cards, cls="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"),
            cls="max-w-7xl mx-auto px-6 py-20"
        ),
        cls="bg-slate-950 dark:bg-white border-b border-slate-900 dark:border-slate-200 transition-colors duration-200"
    )

    # 4. Key Metrics & Impact Counter
    stats_section = Div(
        Div(
            Div(
                Div(
                    H3(SITE_CONFIG["stat_1_num"], cls="text-4xl font-black text-sky-400 dark:text-sky-600 mb-2 font-heading"),
                    P(SITE_CONFIG["stat_1_label"], cls="text-xs font-extrabold uppercase tracking-wider text-slate-300 dark:text-slate-700 font-heading"),
                    cls="text-center p-6 border-b md:border-b-0 md:border-r border-slate-800 dark:border-slate-200"
                ),
                Div(
                    H3(SITE_CONFIG["stat_2_num"], cls="text-4xl font-black text-sky-400 dark:text-sky-600 mb-2 font-heading"),
                    P(SITE_CONFIG["stat_2_label"], cls="text-xs font-extrabold uppercase tracking-wider text-slate-300 dark:text-slate-700 font-heading"),
                    cls="text-center p-6 border-b md:border-b-0 md:border-r border-slate-800 dark:border-slate-200"
                ),
                Div(
                    H3(SITE_CONFIG["stat_3_num"], cls="text-4xl font-black text-sky-400 dark:text-sky-600 mb-2 font-heading"),
                    P(SITE_CONFIG["stat_3_label"], cls="text-xs font-extrabold uppercase tracking-wider text-slate-300 dark:text-slate-700 font-heading"),
                    cls="text-center p-6 border-b md:border-b-0 md:border-r border-slate-800 dark:border-slate-200"
                ),
                Div(
                    H3(SITE_CONFIG["stat_4_num"], cls="text-4xl font-black text-sky-400 dark:text-sky-600 mb-2 font-heading"),
                    P(SITE_CONFIG["stat_4_label"], cls="text-xs font-extrabold uppercase tracking-wider text-slate-300 dark:text-slate-700 font-heading"),
                    cls="text-center p-6"
                ),
                cls="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4"
            ),
            cls="max-w-7xl mx-auto px-6 py-14"
        ),
        cls="bg-slate-900 dark:bg-slate-100 text-white dark:text-slate-900 w-full border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )

    # 5. Client Testimonials
    testimonial_cards = []
    for item in TESTIMONIALS_LIST:
        stars = Div(*[icon_star("w-4 h-4 text-amber-400") for _ in range(5)], cls="flex gap-1 mb-4")
        card = Div(
            Div(
                stars,
                P(f'"{item["quote"]}"', cls="text-xs text-slate-300 dark:text-slate-700 italic leading-relaxed mb-6"),
                Div(
                    P(item["name"], cls="text-xs font-black text-white dark:text-slate-900 font-heading"),
                    P(f"{item['role']} • {item['company']}", cls="text-[11px] text-slate-400 dark:text-slate-500 font-medium"),
                    P(item["loc"], cls="text-[10px] text-sky-400 dark:text-sky-600 font-bold mt-0.5 font-heading"),
                    cls="border-t border-slate-800 dark:border-slate-200 pt-4"
                ),
                cls="bg-slate-900 dark:bg-white p-7 rounded-2xl shadow-sm border border-slate-800 dark:border-slate-200 flex flex-col justify-between h-full"
            )
        )
        testimonial_cards.append(card)

    testimonials_section = Div(
        Div(
            Div(
                Span("CLIENT FEEDBACK", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-2 block text-center font-heading"),
                H2("Trusted by Businesses in Tanzania & Beyond", cls="text-3xl font-black text-white dark:text-slate-900 text-center mb-4 font-heading"),
                P("Here is what our partners and clients say about working with Designhub.", cls="text-sm text-slate-300 dark:text-slate-600 text-center max-w-xl mx-auto mb-14"),
            ),
            Div(*testimonial_cards, cls="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6"),
            cls="max-w-7xl mx-auto px-6 py-20"
        ),
        cls="bg-slate-950 dark:bg-slate-50/60 border-b border-slate-900 dark:border-slate-200 transition-colors duration-200"
    )

    # 6. Call to Action Banner
    cta_banner = Div(
        Div(
            Div(
                H2("Ready to Transform Your Digital Product?", cls="text-3xl font-black text-white mb-4 font-heading"),
                P("Partner with Designhub in Dar es Salaam for high-impact Web Development, Mobile Apps, UI/UX Design, Graphics, and Data Intelligence.", cls="text-sm text-sky-100 max-w-2xl mx-auto mb-8 leading-relaxed"),
                A(
                    Span("Start a Project Inquiry"),
                    icon_arrow_right("w-4 h-4 ml-1"),
                    href="/contact",
                    cls="bg-white hover:bg-sky-50 text-slate-900 font-black text-xs uppercase tracking-wider px-8 py-4 rounded-full shadow-lg hover:shadow-xl transition-all inline-flex items-center gap-2 font-heading"
                ),
                cls="text-center py-16 px-6"
            ),
            cls="max-w-6xl mx-auto rounded-3xl bg-gradient-to-r from-sky-600 via-blue-700 to-indigo-800 shadow-2xl overflow-hidden my-12"
        ),
        cls="px-6"
    )

    return MainLayout(
        Div(
            hero_section,
            services_section,
            portfolio_section,
            stats_section,
            testimonials_section,
            cta_banner,
            cls="w-full bg-slate-950 dark:bg-slate-50 transition-colors duration-200"
        ),
        title="Designhub | Web, Mobile, UI/UX, Graphics & Data Studio - Dar es Salaam"
    )