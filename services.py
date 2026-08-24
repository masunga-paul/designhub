from fasthtml.common import *
from monsterui.franken import *
from layout import MainLayout
from data_store import SERVICES_LIST
from lucide_icons import icon_check, icon_arrow_right, icon_sparkles

def ServicesRoute():
    # 1. Header (Base: Dark Gradients; dark: White Gradients)
    header = Div(
        Div(
            
            H1("Services & Technical Expertise", cls="text-4xl sm:text-5xl font-black text-white dark:text-slate-900 text-center mb-6 font-heading"),
            P(
                "Designhub provides comprehensive digital development, human-centered UI/UX design, brand graphics, and business data analytics tailored for scaling organizations.",
                cls="text-base text-slate-300 dark:text-slate-600 text-center max-w-3xl mx-auto leading-relaxed"
            ),
            cls="max-w-7xl mx-auto px-6 py-16 text-center"
        ),
        cls="bg-gradient-to-b from-slate-950 via-slate-900 to-sky-950 dark:from-sky-50/70 dark:via-slate-50 dark:to-white border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )

    # 2. Detailed Service Modules
    service_sections = []
    for idx, service in enumerate(SERVICES_LIST):
        is_even = idx % 2 == 1
        anchor_id = service["title"].lower().replace(" ", "-").replace("&", "and")
        
        # Features checklist
        feature_items = [
            Li(
                icon_check("w-4 h-4 text-emerald-400 dark:text-emerald-600 flex-shrink-0 mt-0.5"),
                Span(feat, cls="text-xs text-slate-300 dark:text-slate-700 font-medium"),
                cls="flex items-start gap-2.5"
            ) for feat in service["features"]
        ]

        # Tool tags
        tool_tags = [
            Span(tool, cls="px-3 py-1 bg-sky-950/60 dark:bg-sky-50 text-sky-300 dark:text-sky-800 text-xs font-bold rounded-lg border border-sky-800 dark:border-sky-100 font-heading")
            for tool in service["tools"]
        ]

        card_content = Div(
            Span(service["badge"], cls="text-[10px] font-black uppercase tracking-widest text-sky-400 dark:text-sky-600 bg-sky-950/80 dark:bg-sky-100 px-3 py-1 rounded-full inline-block mb-4 border border-sky-800 dark:border-sky-200 font-heading"),
            H2(service["title"], cls="text-3xl font-black text-white dark:text-slate-900 mb-4 font-heading"),
            P(service["desc"], cls="text-sm text-slate-300 dark:text-slate-600 leading-relaxed mb-6"),
            H4("Key Deliverables:", cls="text-xs font-black uppercase text-slate-200 dark:text-slate-800 tracking-wider mb-3 font-heading"),
            Ul(*feature_items, cls="space-y-2 list-none p-0 mb-8"),
            H4("Technologies Used:", cls="text-xs font-black uppercase text-slate-200 dark:text-slate-800 tracking-wider mb-3 font-heading"),
            Div(*tool_tags, cls="flex flex-wrap gap-2 mb-8"),
            A(
                Span(f"Inquire About {service['title']}"),
                icon_arrow_right("w-4 h-4 ml-1"),
                href=f"/contact?discipline={service['category']}",
                cls="bg-sky-600 hover:bg-sky-500 text-white font-extrabold text-xs uppercase tracking-wider px-6 py-3 rounded-full transition-all inline-flex items-center shadow-md font-heading"
            ),
            cls="w-full lg:w-1/2"
        )

        sample_img = "photos/web_booking_app_ui.jpg"
        if service["category"] == "Mobile Apps":
            sample_img = "photos/Modern Finance App UI _ Dark Mode Banking App Design.jpeg"
        elif service["category"] == "UI/UX Design":
            sample_img = "photos/CRM panel UX_UI design.jpeg"
        elif service["category"] == "Graphics Design":
            sample_img = "photos/graphics_branding_mockup.jpg"
        elif service["category"] == "Data Analysis":
            sample_img = "photos/data_analytics_dashboard_ui.jpg"

        image_content = Div(
            Img(
                src=sample_img,
                alt=service["title"],
                cls="w-full h-[380px] object-cover rounded-3xl shadow-xl border-4 border-slate-800 dark:border-white"
            ),
            cls="w-full lg:w-1/2"
        )

        items = [card_content, image_content] if not is_even else [image_content, card_content]

        section = Div(
            Div(
                Div(*items, cls="flex flex-col lg:flex-row items-center gap-12"),
                cls="max-w-7xl mx-auto px-6 py-20"
            ),
            id=anchor_id,
            cls="bg-slate-900 dark:bg-white border-b border-slate-800 dark:border-slate-200" if is_even else "bg-slate-950 dark:bg-slate-50/60 border-b border-slate-800 dark:border-slate-200"
        )
        service_sections.append(section)

    # 3. CTA
    cta = Div(
        Div(
            Div(
                H2("Need a Custom Service Package?", cls="text-3xl font-black text-white mb-4 font-heading"),
                P("We often combine Web Development, Mobile Apps, UI/UX, Graphics, and Data Analytics into full digital transformation packages for our partners.", cls="text-sm text-sky-100 max-w-2xl mx-auto mb-8 leading-relaxed"),
                A(
                    Span("Request a Consultation"),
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
            *service_sections,
            cta,
            cls="w-full bg-slate-950 dark:bg-slate-50 transition-colors duration-200"
        ),
        title="Services & Expertise | Designhub - Dar es Salaam"
    )
