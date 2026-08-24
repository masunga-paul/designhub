from fasthtml.common import *
from monsterui.franken import *
from navbar import ResponsiveNavbar
from data_store import SITE_CONFIG
from lucide_icons import icon_whatsapp, icon_map_pin, icon_phone, icon_mail, icon_clock

def MainLayout(content, title="Designhub | Web, Mobile, UI/UX, Graphics & Data Studio"):
    # Google Fonts & Dark Mode script tag headers
    font_headers = (
        Title(title), # Sets browser tab title without rendering H1 text on top of webpage
        Link(rel="preconnect", href="https://fonts.googleapis.com"),
        Link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=""),
        Link(href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Raleway:ital,wght@0,300..900;1,300..900&display=swap", rel="stylesheet"),
        Script(src="https://cdn.jsdelivr.net/npm/apexcharts"),

        Style("""
            html, body {
                width: 100%;
                margin: 0;
                padding: 0;
            }
            body {
                font-family: 'Inter', sans-serif;
            }
            h1, h2, h3, h4, h5, h6, .font-heading {
                font-family: 'Raleway', sans-serif;
            }
        """),
        Script("""
            if (localStorage.theme === 'light') {
                document.documentElement.classList.add('dark');
            } else {
                document.documentElement.classList.remove('dark');
            }
            function toggleDarkMode() {
                if (document.documentElement.classList.contains('dark')) {
                    document.documentElement.classList.remove('dark');
                    localStorage.theme = 'dark';
                } else {
                    document.documentElement.classList.add('dark');
                    localStorage.theme = 'light';
                }
            }
        """)
    )

    # Footer (Full Width with Contained Inner Content)
    footer = Div(
        Div(
            Div(
                # Column 1: Brand & Socials
                Div(
                    Div(
                        Span("Design", cls="text-xl font-black text-white dark:text-slate-900 font-heading"),
                        Span("hub", cls="text-xl font-black text-sky-400 dark:text-sky-600 font-heading"),
                        cls="flex items-center mb-3"
                    ),
                    P("Empowering businesses in Dar es Salaam and worldwide with high-performance Web Applications, Cross-Platform Mobile Apps, Human-Centered UI/UX, Corporate Graphics, and Business Data Intelligence.", cls="text-xs text-slate-400 dark:text-slate-600 leading-relaxed mb-5"),
                    Div(
                        A(
                            icon_whatsapp("w-4 h-4 text-emerald-400 dark:text-emerald-600"),
                            href=f"https://wa.me/{SITE_CONFIG['whatsapp']}",
                            target="_blank",
                            title="Chat on WhatsApp",
                            cls="w-9 h-9 bg-emerald-950/60 dark:bg-emerald-100 border border-emerald-500/40 dark:border-emerald-300 rounded-full flex items-center justify-center text-white dark:text-emerald-800 hover:bg-emerald-600 transition-colors"
                        ),
                        A(
                            NotStr('<svg class="w-3.5 h-3.5 fill-current text-white dark:text-slate-700" viewBox="0 0 24 24"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>'),
                            href="https://linkedin.com",
                            target="_blank",
                            title="LinkedIn",
                            cls="w-9 h-9 bg-slate-800 dark:bg-slate-200 border border-slate-700 dark:border-slate-300 rounded-full flex items-center justify-center text-white dark:text-slate-800 hover:bg-sky-500 transition-colors"
                        ),
                        A(
                            NotStr('<svg class="w-3.5 h-3.5 fill-current text-white dark:text-slate-700" viewBox="0 0 24 24"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>'),
                            href="https://github.com",
                            target="_blank",
                            title="GitHub",
                            cls="w-9 h-9 bg-slate-800 dark:bg-slate-200 border border-slate-700 dark:border-slate-300 rounded-full flex items-center justify-center text-white dark:text-slate-800 hover:bg-sky-500 transition-colors"
                        ),
                        cls="flex gap-2.5 items-center"
                    ),
                    cls="w-full md:w-1/3"
                ),

                # Column 2: Disciplines
                Div(
                    H4("OUR EXPERTISE", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 mb-4 uppercase font-heading"),
                    Ul(
                        Li(A("Web Development", href="/services#web-development", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Mobile App Development", href="/services#mobile-apps", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("UI/UX Product Design", href="/services#ui-ux-design", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Graphics & Branding", href="/services#graphics-design", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Data Analysis", href="/services#data-analysis", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        cls="space-y-2.5 list-none p-0"
                    ),
                    cls="w-full sm:w-1/2 md:w-1/5"
                ),

                # Column 3: Quick Links
                Div(
                    H4("QUICK LINKS", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 mb-4 uppercase font-heading"),
                    Ul(
                        Li(A("Home", href="/", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Services", href="/services", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Portfolio Projects", href="/portfolio", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("About Designhub", href="/about", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Client Reviews", href="/reviews", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        Li(A("Contact & Quote", href="/contact", cls="text-xs text-slate-300 dark:text-slate-700 hover:text-white dark:hover:text-sky-600 transition-colors")),
                        cls="space-y-2.5 list-none p-0"
                    ),
                    cls="w-full sm:w-1/2 md:w-1/6"
                ),

                # Column 4: Contact & Location
                Div(
                    H4("DAR ES SALAAM STUDIO", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 mb-4 uppercase font-heading"),
                    Div(
                        Div(icon_map_pin("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(SITE_CONFIG["address"], cls="text-xs text-slate-300 dark:text-slate-700 leading-relaxed"), cls="flex gap-2 items-start mb-2"),
                        Div(icon_phone("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(f"Phone: {SITE_CONFIG['phone']}", cls="text-xs text-slate-300 dark:text-slate-700"), cls="flex gap-2 items-center mb-2"),
                        Div(icon_mail("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(f"Email: {SITE_CONFIG['email']}", cls="text-xs text-slate-300 dark:text-slate-700"), cls="flex gap-2 items-center mb-2"),
                        Div(icon_clock("w-4 h-4 text-sky-400 dark:text-sky-600 flex-shrink-0 mt-0.5"), P(SITE_CONFIG["working_hours"], cls="text-xs font-medium text-sky-300 dark:text-sky-700"), cls="flex gap-2 items-center"),
                    ),
                    cls="w-full md:w-1/4"
                ),
                cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-14 flex flex-col md:flex-row justify-between gap-10 border-b border-slate-800 dark:border-slate-200"
            ),
            cls="w-full bg-slate-950 dark:bg-slate-100 text-white dark:text-slate-900 border-t border-slate-900 dark:border-slate-200"
        ),
        
        # Bottom Copyright
        Div(
            Div(
                P("© 2026 Designhub. Mwenge, Dar es Salaam, Tanzania. All Rights Reserved.", cls="text-[11px] text-slate-400 dark:text-slate-600 font-medium"),
                Div(
                    Span("Developed by DesignHub", cls="text-[11px] text-slate-400 dark:text-slate-600 font-medium"),
                    cls="flex items-center gap-3"
                ),
                cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5 flex flex-col sm:flex-row justify-between items-center gap-3"
            ),
            cls="bg-slate-950 dark:bg-slate-100 w-full border-t border-slate-900 dark:border-slate-200"
        ),
        cls="w-full"
    )
    
    # Opening Preloader Loading Animation Overlay
    preloader = Div(
        Div(
            # Glowing Spinner Ring with Logo Emblem inside
            Div(
                Div(cls="w-20 h-20 rounded-full border-4 border-t-sky-400 border-r-blue-500 border-b-transparent border-l-sky-500 animate-spin"),
                Div(
                    Span("D", cls="text-2xl font-black text-white font-heading"),
                    cls="absolute inset-0 flex items-center justify-center"
                ),
                cls="relative mb-6"
            ),
            # Brand Name & Status Text
            Div(
                H2("DESIGNHUB", cls="text-2xl font-black tracking-[0.2em] bg-gradient-to-r from-sky-400 via-blue-300 to-indigo-300 bg-clip-text text-transparent font-heading mb-2 animate-pulse"),
                P("", cls="text-[10px] font-extrabold tracking-widest text-sky-400/80 uppercase font-heading mb-3"),
                Div(
                    Div(cls="w-1.5 h-1.5 rounded-full bg-sky-400 animate-ping"),
                    Span("Loading Exprtise Experience...", cls="text-xs text-slate-400 font-medium"),
                    cls="flex items-center gap-2 bg-slate-900/80 px-4 py-1.5 rounded-full border border-slate-800"
                ),
                cls="flex flex-col items-center"
            ),
            cls="flex flex-col items-center justify-center"
        ),
        id="app-preloader",
        cls="fixed inset-0 z-[99999] bg-slate-950/95 backdrop-blur-xl flex items-center justify-center transition-all duration-700 pointer-events-auto"
    )

    loader_script = Script("""
        window.addEventListener('load', function() {
            var loader = document.getElementById('app-preloader');
            if (loader) {
                setTimeout(function() {
                    loader.style.opacity = '0';
                    loader.style.pointerEvents = 'none';
                    setTimeout(function() { loader.style.display = 'none'; }, 700);
                }, 300);
            }
        });
    """)

    # Return Title tag in head + full width body wrapper with sticky navbar
    return (
        font_headers,
        preloader,
        loader_script,
        Div(
            ResponsiveNavbar(),
            Div(content, cls="w-full flex-grow"),
            footer,
            cls="min-h-screen flex flex-col w-full bg-slate-950 dark:bg-slate-50 text-white dark:text-slate-900 transition-colors duration-200"
        )
    )