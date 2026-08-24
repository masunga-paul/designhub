from fasthtml.common import *
from monsterui.franken import *
from monsterui.all import *
from data_store import SITE_CONFIG

def Footer():
    return Div(
        # Main Upper Footer Section (Deep Blue Background)
        Div(
            Div(
                # Column 1: Brand & Socials
                Div(
                    H3("HIM CHURCH", cls="text-lg font-bold text-white mb-3 tracking-wider"),
                    P(SITE_CONFIG.get("footer_tagline", "Loving God. Loving People.\nMaking a Difference."), cls="text-xs text-gray-200 leading-relaxed mb-4 whitespace-pre-line"),
                    Div(
                        A(NotStr('<svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>'), href=SITE_CONFIG.get("footer_facebook_url", "https://facebook.com"), target="_blank", cls="w-7 h-7 bg-white/10 rounded-full flex items-center justify-center text-white text-xs hover:bg-amber-500 transition-colors"),
                        A(NotStr('<svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M22.54 6.42a2.78 2.78 0 0 0-1.94-2C18.88 4 12 4 12 4s-6.88 0-8.6.46a2.78 2.78 0 0 0-1.94 2A29 29 0 0 0 1 11.75a29 29 0 0 0 .46 5.33A2.78 2.78 0 0 0 3.4 19c1.72.46 8.6.46 8.6.46s6.88 0 8.6-.46a2.78 2.78 0 0 0 1.94-2 29 29 0 0 0 .46-5.25 29 29 0 0 0-.46-5.33z"/><polygon points="9.75 15.02 15.5 11.75 9.75 8.48 9.75 15.02" fill="#1a2b4c"/></svg>'), href=SITE_CONFIG.get("footer_youtube_url", "https://www.youtube.com/channel/UCeJZtJ7RrKZWDETDxWScrFg"), target="_blank", cls="w-7 h-7 bg-white/10 rounded-full flex items-center justify-center text-white text-xs hover:bg-amber-500 transition-colors"),
                        cls="flex gap-2"
                    ),
                    cls="w-full md:w-1/3"
                ),
                
                # Column 2: Quick Links
                Div(
                    H4("QUICK LINKS", cls="text-xs font-bold tracking-wider text-white mb-3 uppercase"),
                    Ul(
                        Li(A("Home", href="/", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("About Us", href="/about", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("Sermons", href="/sermons", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("Give Online", href="/give", cls="text-xs text-amber-400 font-bold hover:text-white transition-colors")),
                        Li(A("Testimony", href="/testimony", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("Contact Us", href="/contact", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        cls="space-y-1.5 list-none p-0"
                    ),
                    cls="w-full md:w-1/6"
                ),
                
                # Column 3: Ministries
                Div(
                    H4("MINISTRIES", cls="text-xs font-bold tracking-wider text-white mb-3 uppercase"),
                    Ul(
                        Li(A("Prayer", href="#", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("Prophecy", href="#", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("Sermons", href="#", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        Li(A("Deliverance", href="#", cls="text-xs text-gray-200 hover:text-white transition-colors")),
                        cls="space-y-1.5 list-none p-0"
                    ),
                    cls="w-full md:w-1/6"
                ),
                
                # Column 4: Contact Us
                Div(
                    H4("CONTACT US", cls="text-xs font-bold tracking-wider text-white mb-3 uppercase"),
                    P(SITE_CONFIG.get("location_address", "Ubungo EACLCC, Dar es Salaam, Tanzania"), cls="text-xs text-gray-200 mb-2 whitespace-pre-line leading-relaxed"),
                    P(SITE_CONFIG.get("contact_phone", "+255 655 272 098"), cls="text-xs text-gray-200 mb-2"),
                    P(SITE_CONFIG.get("contact_email", "info@himchurch.com"), cls="text-xs text-gray-200 mb-2"),
                    P(SITE_CONFIG.get("service_times", "Sun: 9:00 AM & 11:00 AM"), cls="text-xs text-gray-200"),
                    cls="w-full md:w-1/3"
                ),
                cls="max-w-7xl mx-auto px-6 py-12 flex flex-col md:flex-row justify-between gap-8 border-b border-white/10"
            ),
            cls="bg-sky-900 w-full"
        ),
        
        # Bottom Copyright Bar (Light Blue Background)
        Div(
            Div(
                P("© 2026 HIM Church. All Rights Reserved.", cls="text-[11px] text-blue-900 m-0"),
                A("Developed by DesignHub Inc", href="#", cls="text-[11px] text-blue-900 hover:underline m-0"),
                cls="max-w-7xl mx-auto px-6 py-4 flex flex-col sm:flex-row justify-between items-center gap-2"
            ),
            cls="bg-gradient-to-l from-sky-50 to-slate-50 w-full"
        ),
        cls="w-full"
    )