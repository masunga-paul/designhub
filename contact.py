from fasthtml.common import *
from monsterui.franken import *
from pydantic import ValidationError
from layout import MainLayout
from data_store import SITE_CONFIG, add_contact_submission
from schemas import ContactFormSchema
from form_utils import FormLabel, StyledInput, StyledSelect, StyledTextarea
from lucide_icons import (
    icon_map_pin, icon_phone, icon_mail, icon_clock, icon_whatsapp,
    icon_user, icon_briefcase, icon_dollar, icon_message, icon_arrow_right,
    icon_check_circle
)

def ContactRoute(msg: str = "", field_errors: dict = None, discipline_preselect: str = "Web Development", form_data: dict = None):
    if form_data is None:
        form_data = {}
    if field_errors is None:
        field_errors = {}

    header = Div(
        Div(
            Div(
                icon_mail("w-4 h-4 text-sky-400 dark:text-sky-600"),
                Span(SITE_CONFIG.get("contact_badge", "START A PROJECT"), cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase font-heading"),
                cls="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-sky-950/60 dark:bg-sky-100 border border-sky-800 dark:border-sky-200 mb-4"
            ),
            H1(SITE_CONFIG.get("contact_title", "Let's Build Something Impactful"), cls="text-4xl sm:text-5xl font-black text-white dark:text-slate-900 text-center mb-6 font-heading"),
            P(
                SITE_CONFIG.get("contact_subtitle", "Have a project requirement? Contact our team in Mwenge, Dar es Salaam."),
                cls="text-base text-slate-300 dark:text-slate-600 text-center max-w-3xl mx-auto leading-relaxed"
            ),

            cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 text-center w-full"
        ),
        cls="w-full bg-gradient-to-b from-slate-950 via-slate-900 to-sky-950 dark:from-sky-50/70 dark:via-slate-50 dark:to-white border-b border-slate-800 dark:border-slate-200 transition-colors duration-200"
    )

    # Success notification
    notification = None
    if msg:
        notification = Div(
            Div(icon_check_circle("w-5 h-5 text-emerald-400 dark:text-emerald-600 flex-shrink-0"), P(msg, cls="text-xs font-bold text-emerald-300 dark:text-emerald-800"), cls="flex items-center gap-3"),
            cls="max-w-3xl mx-auto my-6 p-4 bg-emerald-950/60 dark:bg-emerald-50 border border-emerald-800 dark:border-emerald-200 rounded-2xl shadow-sm"
        )

    # Discipline options
    disciplines = [
        "Web Development",
        "Mobile App Development",
        "UI/UX Design",
        "Graphics Design",
        "Data Analysis",
        "Full-Spectrum Digital Package"
    ]

    selected_discipline = form_data.get("discipline", discipline_preselect)
    discipline_options = [
        Option(d, value=d, selected=(d.lower() == selected_discipline.lower()))
        for d in disciplines
    ]

    selected_budget = form_data.get("budget", "TZS 1,000,000 - TZS 2,000,000")
    budget_options = [
        Option("TZS 500,000 - TZS 900,000", value="TZS 500,000 - TZS 900,000", selected=(selected_budget == "TZS 500,000 - TZS 900,000")),
        Option("TZS 1,000,000 - TZS 2,000,000", value="TZS 1,000,000 - TZS 2,000,000", selected=(selected_budget == "TZS 1,000,000 - TZS 2,000,000")),
        Option("TZS 3,000,000 - TZS 5,000,000", value="TZS 3,000,000 - TZS 5,000,000", selected=(selected_budget == "TZS 3,000,000 - TZS 5,000,000")),
        Option("TZS 5,000,000 - TZS 10,000,000", value="TZS 5,000,000 - TZS 10,000,000", selected=(selected_budget == "TZS 5,000,000 - TZS 10,000,000")),
        Option("TZS 10,000,000+", value="TZS 10,000,000+", selected=(selected_budget == "TZS 10,000,000+"))
    ]

    # Contact body
    contact_body = Div(
        Div(
            # Left Info Column
            Div(
                Span("CONTACT DETAILS", cls="text-xs font-black tracking-widest text-sky-400 dark:text-sky-600 uppercase mb-3 block font-heading"),
                H2("Mwenge, Dar es Salaam", cls="text-3xl font-black text-white dark:text-slate-900 mb-6 font-heading"),
                P("Reach out to us directly for project estimations, technology partnerships, or design audits.", cls="text-xs text-slate-300 dark:text-slate-600 leading-relaxed mb-8"),
                
                Div(
                    Div(
                        icon_map_pin("w-6 h-6 text-sky-400 dark:text-sky-600 flex-shrink-0"),
                        Div(
                            H4("Physical Location", cls="text-xs font-black text-white dark:text-slate-900 uppercase font-heading"),
                            P(SITE_CONFIG["address"], cls="text-xs text-slate-300 dark:text-slate-600 mt-1"),
                        ),
                        cls="flex items-start gap-4 p-5 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
                    ),
                    Div(
                        icon_phone("w-6 h-6 text-sky-400 dark:text-sky-600 flex-shrink-0"),
                        Div(
                            H4("Phone & WhatsApp", cls="text-xs font-black text-white dark:text-slate-900 uppercase font-heading"),
                            P(SITE_CONFIG["phone"], cls="text-xs text-slate-300 dark:text-slate-600 mt-1"),
                            A(
                                Span("Direct WhatsApp Chat"),
                                icon_arrow_right("w-3 h-3 ml-1"),
                                href=f"https://wa.me/{SITE_CONFIG['whatsapp']}", 
                                target="_blank", 
                                cls="text-[11px] font-bold text-emerald-400 dark:text-emerald-600 hover:underline flex items-center mt-1 font-heading"
                            )
                        ),
                        cls="flex items-start gap-4 p-5 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
                    ),
                    Div(
                        icon_mail("w-6 h-6 text-sky-400 dark:text-sky-600 flex-shrink-0"),
                        Div(
                            H4("Email Address", cls="text-xs font-black text-white dark:text-slate-900 uppercase font-heading"),
                            P(SITE_CONFIG["email"], cls="text-xs text-slate-300 dark:text-slate-600 mt-1"),
                        ),
                        cls="flex items-start gap-4 p-5 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
                    ),
                    Div(
                        icon_clock("w-6 h-6 text-sky-400 dark:text-sky-600 flex-shrink-0"),
                        Div(
                            H4("Office Hours", cls="text-xs font-black text-white dark:text-slate-900 uppercase font-heading"),
                            P(SITE_CONFIG["working_hours"], cls="text-xs text-slate-300 dark:text-slate-600 mt-1"),
                        ),
                        cls="flex items-start gap-4 p-5 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
                    ),
                    cls="space-y-4"
                ),
                cls="w-full lg:w-1/2"
            ),

            # Right Form Column with Field-Level Pydantic Validation Errors
            Div(
                H3("Request Project Quote", cls="text-2xl font-black text-white dark:text-slate-900 mb-2 font-heading"),
                P("Fill out the project details below. Validation errors are rendered below each input field.", cls="text-xs text-slate-400 dark:text-slate-500 mb-8"),
                Form(
                    Div(
                        Div(
                            FormLabel("Full Name", icon=icon_user("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledInput(type="text", name="name", value=form_data.get("name", ""), placeholder="e.g. Baraka Elias", error_msg=field_errors.get("name", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        Div(
                            FormLabel("Email Address", icon=icon_mail("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledInput(type="text", name="email", value=form_data.get("email", ""), placeholder="baraka@example.co.tz", error_msg=field_errors.get("email", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        cls="flex flex-col sm:flex-row gap-5 mb-5"
                    ),
                    Div(
                        Div(
                            FormLabel("Phone Number", icon=icon_phone("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), optional=True),
                            StyledInput(type="text", name="phone", value=form_data.get("phone", ""), placeholder="+255 700 000 000", error_msg=field_errors.get("phone", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        Div(
                            FormLabel("Core Discipline", icon=icon_briefcase("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledSelect(*discipline_options, name="discipline", error_msg=field_errors.get("discipline", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        cls="flex flex-col sm:flex-row gap-5 mb-5"
                    ),
                    Div(
                        FormLabel("Estimated Budget Range", icon=icon_dollar("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), optional=True),
                        StyledSelect(*budget_options, name="budget", error_msg=field_errors.get("budget", ""), cls="mb-5"),
                    ),
                    Div(
                        FormLabel("Project Details & Requirements", icon=icon_message("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                        StyledTextarea(form_data.get("message", ""), name="message", rows="5", placeholder="Describe your web app, mobile app, UI/UX, graphics or data analysis needs...", error_msg=field_errors.get("message", ""), cls="mb-6"),
                    ),
                    Button(
                        Span("Submit Inquiry"),
                        icon_arrow_right("w-4 h-4 ml-1"),
                        type="submit",
                        cls="w-full bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white font-extrabold text-xs uppercase tracking-wider py-4 rounded-xl shadow-lg hover:shadow-xl transition-all cursor-pointer flex items-center justify-center gap-2 font-heading"
                    ),
                    action="/contact",
                    method="post",
                    novalidate=True
                ),
                cls="w-full lg:w-1/2 bg-slate-900 dark:bg-white p-8 sm:p-10 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-lg"
            ),
            cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 flex flex-col lg:flex-row gap-12 w-full"
        ),
        cls="w-full bg-slate-950/60 dark:bg-slate-50/60"
    )

    return MainLayout(
        Div(
            header,
            notification if notification else "",
            contact_body,
            cls="w-full bg-slate-950 dark:bg-slate-50 transition-colors duration-200"
        ),
        title="Contact & Quote | Designhub - Dar es Salaam"
    )

def ContactPostRoute(name: str = "", email: str = "", phone: str = "", discipline: str = "Web Development", budget: str = "", message: str = ""):
    raw_data = {
        "name": name,
        "email": email,
        "phone": phone,
        "discipline": discipline,
        "budget": budget,
        "message": message
    }
    
    # Field-Level Pydantic Validation
    try:
        validated_data = ContactFormSchema.model_validate(raw_data)
        add_contact_submission(
            name=validated_data.name,
            email=validated_data.email,
            phone=validated_data.phone,
            discipline=validated_data.discipline,
            budget=validated_data.budget,
            message=validated_data.message
        )
        return ContactRoute(msg="Thank you! for your inquiry. Our team will contact you shortly.")
    except ValidationError as ve:
        field_errors = {}
        for err in ve.errors():
            field_name = err["loc"][0] if err["loc"] else "general"
            msg = err["msg"].replace("Value error, ", "")
            field_errors[field_name] = msg
        return ContactRoute(field_errors=field_errors, form_data=raw_data)