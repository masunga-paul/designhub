from fasthtml.common import *
from monsterui.franken import *
from layout import MainLayout
from data_store import SITE_CONFIG
from lucide_icons import icon_map_pin, icon_phone, icon_mail, icon_arrow_right, icon_sparkles

def AboutRoute():
    # 1. Hero Header (Base: Dark Gradients; dark: White Gradients)
    header = Div(
        Div(
            
            H1("About Designhub", cls="text-4xl sm:text-5xl font-black text-white dark:text-slate-900 text-center mb-6 font-heading"),
            P(
                "We are a multidisciplinary digital agency bridging high-performance Web Development, Mobile App Development, UI/UX Design, Graphics & Visual Branding, and Data Analytics.",
                cls="text-base text-slate-300 dark:text-slate-600 text-center max-w-3xl mx-auto leading-relaxed"
            ),
            cls="max-w-7xl mx-auto px-6 py-16 text-center"
        ),
        cls="bg-gradient-to-b from-slate-950 via-slate-900 to-sky-950 dark:from-sky-50/70 dark:via-slate-50 dark:to-white border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )

    # 2. Main Story & Image
    story_section = Div(
        Div(
            Div(
                # Left Column: Image Frame
                Div(
                    Img(
                        src="photos/Man_coding_on_multiple_monitors_202608240913.jpeg",
                        alt="Designhub Studio Dar es Salaam",
                        cls="w-full h-[420px] object-cover rounded-3xl shadow-xl border-4 border-slate-800 dark:border-white"
                    ),
                    cls="w-full lg:w-1/2"
                ),
                # Right Column: Story Text
                Div(
                    Span("OUR STORY & MANDATE", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-3 block font-heading"),
                    H2(SITE_CONFIG["about_heading"], cls="text-3xl font-black text-white dark:text-slate-900 mb-6 font-heading"),
                    P(
                        SITE_CONFIG["about_story"],
                        cls="text-sm text-slate-300 dark:text-slate-600 leading-relaxed mb-8"
                    ),

                    # Mission & Vision Cards
                    Div(
                        Div(
                            H4("Our Mission", cls="text-xs font-black uppercase text-sky-400 dark:text-sky-600 mb-2 font-heading"),
                            P(SITE_CONFIG["about_mission"], cls="text-xs text-slate-300 dark:text-slate-600 leading-relaxed"),
                            cls="p-5 bg-slate-900 dark:bg-sky-50/70 rounded-2xl border border-slate-800 dark:border-sky-100"
                        ),
                        Div(
                            H4("Our Vision", cls="text-xs font-black uppercase text-sky-400 dark:text-sky-600 mb-2 font-heading"),
                            P(SITE_CONFIG["about_vision"], cls="text-xs text-slate-300 dark:text-slate-600 leading-relaxed"),
                            cls="p-5 bg-slate-900 dark:bg-sky-50/70 rounded-2xl border border-slate-800 dark:border-sky-100"
                        ),
                        cls="grid grid-cols-1 sm:grid-cols-2 gap-4"
                    ),
                    cls="w-full lg:w-1/2"
                ),
                cls="flex flex-col lg:flex-row items-center gap-12 max-w-7xl mx-auto px-6 py-20"
            ),
            cls="w-full"
        ),
        cls="bg-slate-950 dark:bg-white border-b border-slate-900 dark:border-slate-200 transition-colors duration-200"
    )

    # 3. 5 Core Pillars
    pillars = [
        ("Web Development", SITE_CONFIG["pillar_1_desc"]),
        ("Mobile App Development", SITE_CONFIG["pillar_2_desc"]),
        ("UI/UX Product Design", SITE_CONFIG["pillar_3_desc"]),
        ("Graphics & Branding", SITE_CONFIG["pillar_4_desc"]),
        ("Data Analysis & BI", SITE_CONFIG["pillar_5_desc"]),
    ]

    pillar_cards = []
    for idx, (title, desc) in enumerate(pillars, 1):
        card = Div(
            Span(f"0{idx}", cls="text-2xl font-black text-sky-400 dark:text-sky-600 font-heading mb-2 block"),
            H3(title, cls="text-lg font-extrabold text-white dark:text-slate-900 mb-2 font-heading"),
            P(desc, cls="text-xs text-slate-300 dark:text-slate-600 leading-relaxed"),
            cls="p-6 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
        )
        pillar_cards.append(card)

    pillars_section = Div(
        Div(
            Div(
                Span("FIVE SPECIALIZED PILLARS", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-2 block text-center font-heading"),
                H2("Our Complete Spectrum of Capability", cls="text-3xl font-black text-white dark:text-slate-900 text-center mb-12 font-heading"),
            ),
            Div(*pillar_cards, cls="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6"),
            cls="max-w-7xl mx-auto px-6 py-20"
        ),
        cls="bg-slate-900 dark:bg-slate-50/60 border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )

    # 4. Tech Stack Badges
    tech_stack = [
        "Python", "FastHTML", "Flutter", "React", "Tailwind CSS",
        "PostgreSQL", "Figma", "Adobe Illustrator", "Photoshop",
        "PowerBI", "SQL", "Pandas", "NumPy", "Firebase", "REST APIs"
    ]

    tech_badges = [
        Span(tech, cls="px-4 py-2 bg-slate-900 dark:bg-white text-sky-400 dark:text-sky-700 text-xs font-extrabold rounded-xl border border-slate-800 dark:border-slate-200 shadow-sm font-heading")
        for tech in tech_stack
    ]

    tech_section = Div(
        Div(
            Div(
                Span("TECHNOLOGY STACK", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-2 block text-center font-heading"),
                H2("Tools & Frameworks We Master", cls="text-3xl font-black text-white dark:text-slate-900 text-center mb-10 font-heading"),
            ),
            Div(*tech_badges, cls="flex flex-wrap justify-center gap-3 max-w-4xl mx-auto"),
            cls="max-w-7xl mx-auto px-6 py-16"
        ),
        cls="bg-slate-950 dark:bg-white border-b border-slate-900 dark:border-slate-200 transition-colors duration-200"
    )

    # 5. Studio Info & Contact CTA
    contact_info = Div(
        Div(
            Div(
                Div(
                    Span("STUDIO LOCATION", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-2 block font-heading"),
                    H2("Visit Our Dar es Salaam Studio", cls="text-3xl font-black text-white dark:text-slate-900 mb-6 font-heading"),
                    P("We welcome business executives, product managers, and founders to visit our studio in Mwenge, Dar es Salaam for project discussions.", cls="text-sm text-slate-300 dark:text-slate-600 leading-relaxed mb-6"),
                    Div(
                        Div(icon_map_pin("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(SITE_CONFIG["address"], cls="text-xs font-bold text-white dark:text-slate-800"), cls="flex items-start gap-2.5 mb-3"),
                        Div(icon_phone("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(f"Phone: {SITE_CONFIG['phone']}", cls="text-xs font-bold text-white dark:text-slate-800"), cls="flex items-center gap-2.5 mb-3"),
                        Div(icon_mail("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(f"Email: {SITE_CONFIG['email']}", cls="text-xs font-bold text-white dark:text-slate-800"), cls="flex items-center gap-2.5"),
                        cls="p-5 bg-slate-900 dark:bg-slate-50/80 rounded-2xl border border-slate-800 dark:border-slate-200 mb-6"
                    ),
                    A(
                        Span("Contact Our Team"),
                        icon_arrow_right("w-4 h-4 ml-1"),
                        href="/contact",
                        cls="bg-sky-600 hover:bg-sky-500 text-white text-xs font-extrabold uppercase tracking-wider px-6 py-3 rounded-full transition-all inline-flex items-center shadow-md font-heading"
                    ),
                    cls="w-full lg:w-1/2"
                ),
                Div(
                    Img(
                        src="photos/data_analytics_dashboard_ui.jpg",
                        alt="Dar es Salaam Studio Data Analytics",
                        cls="w-full h-80 object-cover rounded-3xl shadow-lg border-2 border-slate-800 dark:border-white"
                    ),
                    cls="w-full lg:w-1/2"
                ),
                cls="flex flex-col lg:flex-row items-center gap-10"
            ),
            cls="max-w-7xl mx-auto px-6 py-16"
        ),
        cls="bg-slate-900 dark:bg-slate-50/70 transition-colors duration-200"
    )

    return MainLayout(
        Div(
            header,
            story_section,
            pillars_section,
            tech_section,
            contact_info,
            cls="w-full bg-slate-950 dark:bg-slate-50 transition-colors duration-200"
        ),
        title="About Us | Designhub - Dar es Salaam, Tanzania"
    )