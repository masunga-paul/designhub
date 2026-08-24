from fasthtml.common import *
from monsterui.franken import *
from monsterui.all import *
from lucide_icons import icon_sun, icon_moon

def ResponsiveNavbar():
    return Header(
        Div(
            # 1. Brand Logo & Name
            A(
                Div(
                    Div(
                        Span("Design", cls="text-2xl font-black tracking-tight text-white dark:text-slate-900 font-heading"),
                        Span("Hub", cls="text-2xl font-black text-sky-400 dark:text-sky-600 font-heading"),
                        cls="flex items-center"
                    ),
                    # Span("DAR ES SALAAM • TANZANIA", cls="text-[9px] font-bold tracking-widest text-slate-400 dark:text-slate-500 uppercase block -mt-1 font-heading"),
                    # cls="flex flex-col justify-center"
                ),
                href="/",
                cls="group transition-opacity hover:opacity-90"
            ),
            
            # 2. Desktop Navigation Links (Default Dark Mode base / dark: White gradient mode)
            Div(
                A("Home", href='/', cls="text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                A('Services', href='/services', cls="text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                A('Portfolio', href='/portfolio', cls="text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                A('About Us', href='/about', cls="text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                A("Reviews", href='/reviews', cls="text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                A("Contact", href='/contact', cls="text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                A("Portal", href='/admin', cls="text-xs font-bold uppercase tracking-wider text-slate-400 dark:text-slate-500 hover:text-sky-400 dark:hover:text-sky-600 transition-colors py-2 font-heading"),
                cls="hidden lg:flex items-center gap-x-7"
            ),

            # 3. Desktop Actions: Theme Toggle Button & Get Quote CTA
            Div(
                # Theme Toggle Button (Base: Sun for Dark Mode; dark: Moon for White Gradients Mode)
                Button(
                    Span(icon_sun("w-5 h-5 block dark:hidden text-amber-400")),
                    Span(icon_moon("w-5 h-5 hidden dark:block text-slate-700")),
                    onclick="toggleDarkMode()",
                    type="button",
                    title="Toggle White Gradients Theme",
                    cls="p-2.5 rounded-full bg-slate-800 dark:bg-slate-100 text-slate-200 dark:text-slate-800 hover:bg-slate-700 dark:hover:bg-slate-200 z-500 transition-all cursor-pointer flex items-center justify-center border border-slate-700 dark:border-slate-200"
                ),
                A(
                    "Get a Quote", 
                    href="/contact", 
                    cls="hidden sm:inline-flex items-center justify-center bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white px-5 py-2.5 rounded-full text-xs font-extrabold uppercase tracking-wider shadow-md hover:shadow-lg transition-all font-heading"
                ),
                # Mobile Menu Toggle
                A(
                    NotStr('<svg class="w-6 h-6 text-slate-200 dark:text-slate-800" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>'),
                    onclick="document.getElementById('mobile-dropdown').classList.toggle('hidden')",
                    cls="lg:hidden p-2 text-slate-200 dark:text-slate-800 hover:text-sky-400 cursor-pointer flex items-center justify-center rounded-lg border border-slate-700 dark:border-slate-200"
                ),
                cls="flex items-center gap-3"
            ),

            cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between w-full"
        ),

        # Mobile Dropdown Navigation Menu
        Div(
            Div(
                A("Home", href='/', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                A('Services', href='/services', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                A('Portfolio', href='/portfolio', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                A('About Us', href='/about', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                A("Reviews", href='/reviews', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                A("Contact", href='/contact', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-200 dark:text-slate-800 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                A("Portal", href='/admin', cls="block px-4 py-2.5 text-xs font-bold uppercase tracking-wider text-slate-400 dark:text-slate-500 hover:bg-slate-800 dark:hover:bg-slate-100 rounded-lg transition-colors font-heading"),
                cls="px-4 py-3 space-y-1 max-w-7xl mx-auto"
            ),
            id="mobile-dropdown",
            cls="hidden lg:hidden bg-slate-900 dark:bg-white border-b border-slate-800 dark:border-slate-200 w-full shadow-lg"
        ),

        cls="sticky top-0 z-50 w-full bg-slate-950/90 dark:bg-white/90 backdrop-blur-md border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )