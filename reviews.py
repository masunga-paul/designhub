from fasthtml.common import *
from monsterui.franken import *
from pydantic import ValidationError
from layout import MainLayout
from data_store import TESTIMONIALS_LIST, add_testimonial, SITE_CONFIG
from schemas import ReviewFormSchema
from form_utils import FormLabel, StyledInput, StyledTextarea
from lucide_icons import (
    icon_star, icon_user, icon_briefcase, icon_building, icon_map_pin,
    icon_message, icon_arrow_right, icon_check_circle, icon_sparkles
)

def ReviewsRoute(msg: str = "", field_errors: dict = None, form_data: dict = None):
    if form_data is None:
        form_data = {}
    if field_errors is None:
        field_errors = {}

    header = Div(
        Div(
            
            H1(SITE_CONFIG.get("reviews_title", "What Our Clients Say"), cls="text-4xl sm:text-5xl font-black text-white dark:text-slate-900 text-center mb-6 font-heading"),
            P(
                SITE_CONFIG.get("reviews_subtitle", "Feedback from business leaders who partnered with Designhub."),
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
            cls="max-w-2xl mx-auto my-6 p-4 bg-emerald-950/60 dark:bg-emerald-50 border border-emerald-800 dark:border-emerald-200 rounded-2xl shadow-sm"
        )

    # Review cards
    cards = []
    for item in TESTIMONIALS_LIST:
        stars = Div(*[icon_star("w-4 h-4 text-amber-400") for _ in range(5)], cls="flex gap-1 mb-4")
        card = Div(
            stars,
            P(f'"{item["quote"]}"', cls="text-xs text-slate-300 dark:text-slate-700 italic leading-relaxed mb-6"),
            Div(
                P(item["name"], cls="text-xs font-black text-white dark:text-slate-900 font-heading"),
                P(f"{item.get('role', '')} • {item.get('company', '')}", cls="text-[11px] text-slate-400 dark:text-slate-500 font-medium"),
                P(item.get("loc", "Dar es Salaam, Tanzania"), cls="text-[10px] text-sky-400 dark:text-sky-600 font-bold mt-0.5 font-heading"),
                cls="border-t border-slate-800 dark:border-slate-200 pt-4"
            ),
            cls="bg-slate-900 dark:bg-white p-7 rounded-3xl shadow-sm border border-slate-800 dark:border-slate-200 flex flex-col justify-between"
        )
        cards.append(card)

    reviews_grid = Div(
        Div(*cards, cls="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"),
        cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 w-full"
    )

    # Submit Review Form with Field-Level Pydantic Validation Errors
    review_form = Div(
        Div(
            Div(
                H3("Leave Client Feedback", cls="text-2xl font-black text-white dark:text-slate-900 mb-2 text-center font-heading"),
                P("Did you partner with Designhub? Share your review with us.", cls="text-xs text-slate-400 dark:text-slate-500 text-center mb-8"),
                Form(
                    Div(
                        Div(
                            FormLabel("Your Name", icon=icon_user("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledInput(type="text", name="name", value=form_data.get("name", ""), placeholder="e.g. Baraka Elias", error_msg=field_errors.get("name", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        Div(
                            FormLabel("Your Role / Title", icon=icon_briefcase("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledInput(type="text", name="role", value=form_data.get("role", ""), placeholder="e.g. Managing Director", error_msg=field_errors.get("role", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        cls="flex flex-col sm:flex-row gap-5 mb-5"
                    ),
                    Div(
                        Div(
                            FormLabel("Company Name", icon=icon_building("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledInput(type="text", name="company", value=form_data.get("company", ""), placeholder="e.g. Swahili Retail Ltd", error_msg=field_errors.get("company", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        Div(
                            FormLabel("Location", icon=icon_map_pin("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                            StyledInput(type="text", name="loc", value=form_data.get("loc", ""), placeholder="e.g. Mwenge, Dar es Salaam", error_msg=field_errors.get("loc", "")),
                            cls="w-full sm:w-1/2"
                        ),
                        cls="flex flex-col sm:flex-row gap-5 mb-5"
                    ),
                    Div(
                        FormLabel("Your Feedback / Review", icon=icon_message("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                        StyledTextarea(form_data.get("quote", ""), name="quote", rows="4", placeholder="Describe your experience working with Designhub...", error_msg=field_errors.get("quote", ""), cls="mb-6"),
                    ),
                    Button(
                        Span("Submit Review"),
                        icon_arrow_right("w-4 h-4 ml-1"),
                        type="submit",
                        cls="w-full bg-sky-600 hover:bg-sky-500 text-white font-extrabold text-xs uppercase tracking-wider py-3.5 rounded-xl shadow-md transition-all cursor-pointer flex items-center justify-center gap-2 font-heading"
                    ),
                    action="/reviews",
                    method="post",
                    novalidate=True
                ),
                cls="max-w-2xl mx-auto bg-slate-900 dark:bg-white p-8 sm:p-10 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-lg"
            ),
            cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 w-full"
        ),
        cls="w-full bg-slate-950/60 dark:bg-slate-50/60 border-t border-slate-900 dark:border-slate-200"
    )

    return MainLayout(
        Div(
            header,
            notification if notification else "",
            reviews_grid,
            review_form,
            cls="w-full bg-slate-950 dark:bg-slate-50 transition-colors duration-200"
        ),
        title="Client Reviews | Designhub - Dar es Salaam"
    )

def ReviewsPostRoute(quote: str = "", name: str = "", role: str = "", company: str = "", loc: str = ""):
    raw_data = {
        "quote": quote,
        "name": name,
        "role": role,
        "company": company,
        "loc": loc
    }
    
    # Field-Level Pydantic Validation
    try:
        validated_data = ReviewFormSchema.model_validate(raw_data)
        add_testimonial(
            quote=validated_data.quote,
            name=validated_data.name,
            role=validated_data.role,
            company=validated_data.company,
            loc=validated_data.loc
        )
        return ReviewsRoute(msg="Thank you! for your review.")
    except ValidationError as ve:
        field_errors = {}
        for err in ve.errors():
            field_name = err["loc"][0] if err["loc"] else "general"
            msg = err["msg"].replace("Value error, ", "")
            field_errors[field_name] = msg
        return ReviewsRoute(field_errors=field_errors, form_data=raw_data)
