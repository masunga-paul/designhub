import os
import json
from dotenv import load_dotenv
from fasthtml.common import *
from monsterui.franken import *
from pydantic import ValidationError
from layout import MainLayout
from data_store import (
    SITE_CONFIG, PORTFOLIO_ITEMS, TESTIMONIALS_LIST, CONTACT_SUBMISSIONS,
    add_portfolio_item, update_portfolio_item, delete_portfolio_item,
    add_testimonial, update_testimonial, delete_testimonial,
    delete_contact_submission, update_contact_submission_status,
    get_submission_trends, get_discipline_breakdown, get_portfolio_category_breakdown,
    update_site_config, list_uploaded_photos, delete_uploaded_photo
)
from schemas import AdminLoginFormSchema, PortfolioAddSchema, ReviewFormSchema
from form_utils import FormLabel, StyledInput, StyledSelect, StyledTextarea
from supabase_client import authenticate_admin, get_supabase
from lucide_icons import (
    icon_user, icon_lock, icon_briefcase, icon_trash, icon_plus,
    icon_arrow_right, icon_bar_chart, icon_message, icon_check_circle,
    icon_building, icon_log_out, icon_sparkles, icon_layout, icon_palette,
    icon_phone, icon_map_pin, icon_mail, icon_clock
)

load_dotenv()
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")

def AdminLoginRoute(field_errors: dict = None, form_data: dict = None):
    if field_errors is None:
        field_errors = {}
    if form_data is None:
        form_data = {}

    general_err = field_errors.get("general")
    banner = None
    if general_err:
        banner = Div(
            P(general_err, cls="text-xs font-bold text-rose-400 font-heading"),
            cls="p-4 bg-rose-950/60 border border-rose-800 rounded-xl mb-6"
        )

    card = Div(
        Div(
            Div(
                H1("Designhub Admin Portal", cls="text-2xl font-black text-white dark:text-slate-900 text-center mb-2 font-heading"),
                P("Sign in with Supabase Auth to manage inquiries, edit website pages, and upload media.", cls="text-xs text-slate-400 dark:text-slate-500 text-center mb-8"),
                banner,
                Form(
                    Div(
                        FormLabel("Email / Username", icon=icon_user("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                        StyledInput(type="text", name="username", value=form_data.get("username", ""), placeholder="Enter your email or username", error_msg=field_errors.get("username", "")),
                        cls="mb-4"
                    ),
                    Div(
                        FormLabel("Password", icon=icon_lock("w-3.5 h-3.5 text-sky-400 dark:text-sky-600"), required=True),
                        StyledInput(type="password", name="password", value=form_data.get("password", ""), placeholder="Enter password", error_msg=field_errors.get("password", "")),
                        cls="mb-6"
                    ),
                    Button(
                        Span("Sign In to Dashboard"),
                        icon_arrow_right("w-4 h-4 ml-1"),
                        type="submit",
                        cls="w-full bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white font-extrabold text-xs uppercase tracking-wider py-3.5 rounded-xl transition-all shadow-lg flex items-center justify-center gap-2 font-heading cursor-pointer"
                    ),
                    action="/admin/login",
                    method="post",
                    novalidate=True
                ),
                cls="max-w-md mx-auto bg-slate-900 dark:bg-white p-8 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-xl"
            ),
            cls="w-full max-w-md mx-auto"
        ),
        cls="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 w-full"
    )
    return MainLayout(card, title="Admin Login | Designhub")

async def AdminLoginPostRoute(session, request: Request):
    form_data = await request.form()
    username = form_data.get("username", "")
    password = form_data.get("password", "")
    raw_data = {"username": username, "password": password}
    try:
        validated_data = AdminLoginFormSchema.model_validate(raw_data)
        
        # 1. Authenticate against Supabase Auth database
        success, res_info = authenticate_admin(validated_data.username, validated_data.password)
        if success:
            session["logged_in"] = True
            session["user"] = validated_data.username
            session["access_token"] = res_info
            session["auth_provider"] = "supabase"
            return RedirectResponse("/admin", status_code=303)

        # 2. Fallback check for local environment credentials if configured
        if ADMIN_USERNAME and ADMIN_PASSWORD and validated_data.username == ADMIN_USERNAME and validated_data.password == ADMIN_PASSWORD:
            session["logged_in"] = True
            session["user"] = validated_data.username
            session["auth_provider"] = "env_fallback"
            return RedirectResponse("/admin", status_code=303)

        # Auth failed
        err_msg = res_info if res_info else "Invalid email or password. Please check your Supabase Auth credentials."
        return AdminLoginRoute(field_errors={"general": err_msg}, form_data=raw_data)

    except ValidationError as ve:
        field_errors = {}
        for err in ve.errors():
            field_name = err["loc"][0] if err["loc"] else "general"
            msg = err["msg"].replace("Value error, ", "")
            field_errors[field_name] = msg
        return AdminLoginRoute(field_errors=field_errors, form_data=raw_data)

def AdminLogoutRoute(session):
    session.clear()
    return RedirectResponse("/admin/login", status_code=303)

def AdminDashboardRoute(session, tab: str = "overview", field_errors: dict = None, portfolio_data: dict = None, msg: str = ""):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)

    if portfolio_data is None:
        portfolio_data = {}
    if field_errors is None:
        field_errors = {}

    # Notification Banner
    toast = None
    if msg:
        toast = Div(
            P(msg, cls="text-xs font-bold text-emerald-400 dark:text-emerald-700 font-heading"),
            cls="p-4 bg-emerald-950/70 dark:bg-emerald-50 border border-emerald-800 dark:border-emerald-200 rounded-2xl mb-6 shadow-sm flex items-center justify-between"
        )

    # 1. Sidebar Navigation Items
    nav_items = [
        ("overview", "Overview & Apex Analytics", "bar_chart"),
        ("inquiries", "Client Inquiries", "message"),
        ("customize", "Website Page Customizer", "layout"),
        ("portfolio", "Portfolio Showcase CRUD", "briefcase"),
        ("photos", "Media & Photo Library CRUD", "palette"),
        ("reviews", "Client Reviews CRUD", "check_circle"),
    ]

    sidebar_links = []
    for tab_id, label, icon_key in nav_items:
        is_active = (tab == tab_id)
        active_cls = "bg-sky-600 text-white shadow-md font-extrabold" if is_active else "text-slate-400 hover:text-white hover:bg-slate-800/60 dark:text-slate-600 dark:hover:text-slate-900 dark:hover:bg-slate-100 font-semibold"
        link = A(
            Span(label, cls="text-xs font-heading"),
            href=f"/admin?tab={tab_id}",
            cls=f"flex items-center gap-3 px-4 py-3 rounded-xl transition-all mb-1.5 {active_cls}"
        )
        sidebar_links.append(link)

    sidebar = Div(
        Div(
            H2("Designhub Admin", cls="text-lg font-black text-white dark:text-slate-900 tracking-wider font-heading"),
            P("Dar es Salaam Studio", cls="text-[10px] text-sky-400 font-bold uppercase tracking-widest"),
            cls="px-4 pb-6 mb-4 border-b border-slate-800 dark:border-slate-200"
        ),
        Nav(*sidebar_links, cls="flex-1"),
        Div(
            A(
                Span("Sign Out"),
                icon_log_out("w-4 h-4 ml-1.5"),
                href="/admin/logout",
                cls="w-full flex items-center justify-center gap-2 px-4 py-2.5 bg-rose-950/60 hover:bg-rose-600 text-rose-300 hover:text-white border border-rose-800 dark:border-rose-300 rounded-xl text-xs font-extrabold transition-all font-heading"
            ),
            cls="pt-6 border-t border-slate-800 dark:border-slate-200"
        ),
        cls="w-64 fixed top-0 left-0 bottom-0 bg-slate-950 dark:bg-white border-r border-slate-800 dark:border-slate-200 p-5 flex flex-col z-30"
    )

    # 2. Tab Content Views
    content_view = None

    if tab == "overview":
        # Stat Cards
        stat_cards = Div(
            Div(
                H4("Total Inquiries", cls="text-xs font-bold text-slate-400 dark:text-slate-500 uppercase font-heading"),
                P(str(len(CONTACT_SUBMISSIONS)), cls="text-3xl font-black text-white dark:text-slate-900 mt-1 font-heading"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            Div(
                H4("Portfolio Projects", cls="text-xs font-bold text-slate-400 dark:text-slate-500 uppercase font-heading"),
                P(str(len(PORTFOLIO_ITEMS)), cls="text-3xl font-black text-sky-400 dark:text-sky-600 mt-1 font-heading"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            Div(
                H4("Client Reviews", cls="text-xs font-bold text-slate-400 dark:text-slate-500 uppercase font-heading"),
                P(str(len(TESTIMONIALS_LIST)), cls="text-3xl font-black text-emerald-400 dark:text-emerald-600 mt-1 font-heading"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            Div(
                H4("Uploaded Photos", cls="text-xs font-bold text-slate-400 dark:text-slate-500 uppercase font-heading"),
                P(str(len(list_uploaded_photos())), cls="text-3xl font-black text-amber-400 dark:text-amber-600 mt-1 font-heading"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-2xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            cls="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8"
        )

        # ApexCharts Data Preparation
        disc_labels, disc_series = get_discipline_breakdown()
        trend_cats, trend_series = get_submission_trends()
        port_cats, port_series = get_portfolio_category_breakdown()

        apex_script = Script(f"""
            document.addEventListener('DOMContentLoaded', function() {{
                if (typeof ApexCharts !== 'undefined') {{
                    // 1. Discipline Donut Chart
                    var optionsDisc = {{
                        chart: {{ type: 'donut', height: 290, background: 'transparent' }},
                        theme: {{ mode: 'dark' }},
                        series: {json.dumps(disc_series)},
                        labels: {json.dumps(disc_labels)},
                        colors: ['#38bdf8', '#10b981', '#6366f1', '#f59e0b', '#ec4899', '#94a3b8'],
                        legend: {{ position: 'bottom', labels: {{ colors: '#94a3b8' }} }},
                        dataLabels: {{ enabled: true }},
                        stroke: {{ show: false }}
                    }};
                    var chartDisc = new ApexCharts(document.querySelector("#apexDisciplineChart"), optionsDisc);
                    chartDisc.render();

                    // 2. Monthly Trend Area Chart
                    var optionsTrend = {{
                        chart: {{ type: 'area', height: 290, background: 'transparent', toolbar: {{ show: false }} }},
                        theme: {{ mode: 'dark' }},
                        colors: ['#38bdf8'],
                        stroke: {{ curve: 'smooth', width: 3 }},
                        fill: {{ type: 'gradient', gradient: {{ shadeIntensity: 1, opacityFrom: 0.6, opacityTo: 0.05 }} }},
                        series: [{{ name: 'Inquiries', data: {json.dumps(trend_series)} }}],
                        xaxis: {{ categories: {json.dumps(trend_cats)}, labels: {{ style: {{ colors: '#94a3b8' }} }} }},
                        yaxis: {{ labels: {{ style: {{ colors: '#94a3b8' }} }} }},
                        grid: {{ borderColor: '#334155', strokeDashArray: 4 }}
                    }};
                    var chartTrend = new ApexCharts(document.querySelector("#apexTrendChart"), optionsTrend);
                    chartTrend.render();

                    // 3. Portfolio Categories Bar Chart
                    var optionsPort = {{
                        chart: {{ type: 'bar', height: 290, background: 'transparent', toolbar: {{ show: false }} }},
                        theme: {{ mode: 'dark' }},
                        colors: ['#6366f1'],
                        plotOptions: {{ bar: {{ borderRadius: 6, horizontal: false, columnWidth: '45%' }} }},
                        series: [{{ name: 'Projects', data: {json.dumps(port_series)} }}],
                        xaxis: {{ categories: {json.dumps(port_cats)}, labels: {{ style: {{ colors: '#94a3b8' }} }} }},
                        yaxis: {{ labels: {{ style: {{ colors: '#94a3b8' }} }} }},
                        grid: {{ borderColor: '#334155', strokeDashArray: 4 }}
                    }};
                    var chartPort = new ApexCharts(document.querySelector("#apexPortfolioChart"), optionsPort);
                    chartPort.render();
                }}
            }});
        """)

        charts_grid = Div(
            Div(
                H3("Leads by Discipline (Apex Donut)", cls="text-sm font-black text-white dark:text-slate-900 mb-4 font-heading"),
                Div(id="apexDisciplineChart"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            Div(
                H3("Monthly Inquiries Trend (Apex Area)", cls="text-sm font-black text-white dark:text-slate-900 mb-4 font-heading"),
                Div(id="apexTrendChart"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            Div(
                H3("Portfolio Category Distribution (Apex Bar)", cls="text-sm font-black text-white dark:text-slate-900 mb-4 font-heading"),
                Div(id="apexPortfolioChart"),
                cls="p-6 bg-slate-900 dark:bg-white rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            ),
            cls="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8"
        )

        content_view = Div(stat_cards, charts_grid, apex_script)

    elif tab == "inquiries":
        # Inquiries Table with Status Updater
        inquiry_rows = []
        for item in CONTACT_SUBMISSIONS:
            status = item.get("status", "New")
            status_cls = "bg-amber-950/80 text-amber-300 dark:text-white border-amber-800" if status == "New" else "bg-emerald-950/80 text-emerald-300 border-emerald-800"
            row = Tr(
                Td(Span(f"#{item['id']}", cls="font-bold text-slate-400 text-xs")),
                Td(
                    Div(
                        P(item["name"], cls="font-bold text-white dark:text-slate-900 text-xs"),
                        P(item["email"], cls="text-[11px] text-slate-400 dark:text-slate-500"),
                        item.get("phone") and P(item["phone"], cls="text-[10px] text-emerald-400 dark:text-emerald-600 font-semibold")
                    )
                ),
                Td(Span(item.get("discipline", "General"), cls="px-2.5 py-1 bg-sky-950/60 dark:bg-sky-50 text-sky-300 dark:text-sky-700 font-bold text-[10px] rounded-md border border-sky-800 dark:border-sky-200 font-heading")),
                Td(Span(item.get("budget", "N/A"), cls="text-xs font-medium text-slate-300 dark:text-slate-700")),
                Td(P(item["message"], cls="text-xs text-slate-400 dark:text-slate-600 line-clamp-2 max-w-xs")),
                Td(
                    Form(
                        Select(
                            Option("New", value="New", selected=(status == "New")),
                            Option("In Progress", value="In Progress", selected=(status == "In Progress")),
                            Option("Contacted", value="Contacted", selected=(status == "Contacted")),
                            Option("Closed", value="Closed", selected=(status == "Closed")),
                            name="status",
                            onchange="this.form.submit()",
                            cls="text-[11px] py-1 px-2 bg-slate-800 text-slate-200 rounded-lg border border-slate-700 font-bold"
                        ),
                        Input(type="hidden", name="id", value=str(item["id"])),
                        action="/admin/inquiry/status",
                        method="post"
                    )
                ),
                Td(
                    A(
                        icon_trash("w-4 h-4 text-rose-400 dark:text-rose-600 hover:text-rose-300"),
                        href=f"/admin/inquiry/delete?id={item['id']}",
                        title="Delete Inquiry",
                        cls="p-1 inline-block"
                    )
                ),
                cls="border-b border-slate-800 dark:border-slate-200 hover:bg-slate-800/50"
            )
            inquiry_rows.append(row)

        content_view = Div(
            H3("Client Project Inquiries & Submissions", cls="text-xl font-black text-white dark:text-slate-900 mb-4 font-heading"),
            Div(
                Table(
                    Thead(
                        Tr(
                            Th("ID", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Client Info", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Discipline", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Budget", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Scope Details", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Lead Status", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Action", cls="text-[11px] font-extrabold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                        )
                    ),
                    Tbody(*inquiry_rows if inquiry_rows else [Tr(Td("No client inquiries logged yet.", colspan=7, cls="text-center py-6 text-xs text-slate-400"))]),
                    cls="w-full text-left"
                ),
                cls="overflow-x-auto bg-slate-900 dark:bg-white p-6 text-white rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm text-white"
            )
        )

    elif tab == "customize":
        # Comprehensive Every Page Customizer Form
        content_view = Div(
            H3("Live Website Page Customizer", cls="text-xl font-black text-white dark:text-slate-900 mb-2 font-heading"),
            P("Customize all copy, headings, statistics, studio contact info, and discipline descriptions across every page in real time.", cls="text-xs text-slate-400 mb-6"),
            Form(
                # Section 1: Home Page & Hero Banner
                Div(
                    H4("1. Home Page & Hero Banner", cls="text-sm font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading border-b border-slate-800 pb-2"),
                    Div(
                        Div(
                            FormLabel("Hero Badge", required=True),
                            StyledInput(type="text", name="hero_badge", value=SITE_CONFIG.get("hero_badge", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Hero CTA Button Text", required=True),
                            StyledInput(type="text", name="hero_cta", value=SITE_CONFIG.get("hero_cta", "Get Free Quote")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4"
                    ),
                    Div(
                        FormLabel("Hero Title H1", required=True),
                        StyledInput(type="text", name="hero_title", value=SITE_CONFIG.get("hero_title", ""), cls="mb-3"),
                    ),
                    Div(
                        FormLabel("Hero Subtitle", required=True),
                        StyledTextarea(SITE_CONFIG.get("hero_subtitle", ""), name="hero_subtitle", rows="2", cls="mb-6"),
                    ),
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-6"
                ),

                # Section 2: About Page
                Div(
                    H4("2. About Page & Studio Story", cls="text-sm font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading border-b border-slate-800 pb-2"),
                    Div(
                        FormLabel("About Heading H2", required=True),
                        StyledInput(type="text", name="about_heading", value=SITE_CONFIG.get("about_heading", ""), cls="mb-3"),
                    ),
                    Div(
                        FormLabel("About Story Paragraph", required=True),
                        StyledTextarea(SITE_CONFIG.get("about_story", ""), name="about_story", rows="3", cls="mb-4"),
                    ),
                    Div(
                        Div(
                            FormLabel("Our Mission"),
                            StyledTextarea(SITE_CONFIG.get("about_mission", ""), name="about_mission", rows="2"),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Our Vision"),
                            StyledTextarea(SITE_CONFIG.get("about_vision", ""), name="about_vision", rows="2"),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4 mb-6"
                    ),
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-6"
                ),

                # Section 3: Services & Core Disciplines
                Div(
                    H4("3. Services Page & 5 Core Disciplines", cls="text-sm font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading border-b border-slate-800 pb-2"),
                    Div(
                        Div(
                            FormLabel("Services Page Title"),
                            StyledInput(type="text", name="services_title", value=SITE_CONFIG.get("services_title", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Services Subtitle"),
                            StyledInput(type="text", name="services_subtitle", value=SITE_CONFIG.get("services_subtitle", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4 mb-4"
                    ),
                    Div(
                        FormLabel("1. Web Development Description"),
                        StyledTextarea(SITE_CONFIG.get("pillar_1_desc", ""), name="pillar_1_desc", rows="2", cls="mb-3"),
                    ),
                    Div(
                        FormLabel("2. Mobile App Development Description"),
                        StyledTextarea(SITE_CONFIG.get("pillar_2_desc", ""), name="pillar_2_desc", rows="2", cls="mb-3"),
                    ),
                    Div(
                        FormLabel("3. UI/UX Product Design Description"),
                        StyledTextarea(SITE_CONFIG.get("pillar_3_desc", ""), name="pillar_3_desc", rows="2", cls="mb-3"),
                    ),
                    Div(
                        FormLabel("4. Graphics & Brand Identity Description"),
                        StyledTextarea(SITE_CONFIG.get("pillar_4_desc", ""), name="pillar_4_desc", rows="2", cls="mb-3"),
                    ),
                    Div(
                        FormLabel("5. Data Analysis & BI Description"),
                        StyledTextarea(SITE_CONFIG.get("pillar_5_desc", ""), name="pillar_5_desc", rows="2", cls="mb-6"),
                    ),
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-6"
                ),

                # Section 4: Projects & Reviews Headers
                Div(
                    H4("4. Projects & Reviews Page Headers", cls="text-sm font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading border-b border-slate-800 pb-2"),
                    Div(
                        Div(
                            FormLabel("Projects Page Title"),
                            StyledInput(type="text", name="projects_title", value=SITE_CONFIG.get("projects_title", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Projects Subtitle"),
                            StyledInput(type="text", name="projects_subtitle", value=SITE_CONFIG.get("projects_subtitle", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4 mb-4"
                    ),
                    Div(
                        Div(
                            FormLabel("Reviews Page Title"),
                            StyledInput(type="text", name="reviews_title", value=SITE_CONFIG.get("reviews_title", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Reviews Subtitle"),
                            StyledInput(type="text", name="reviews_subtitle", value=SITE_CONFIG.get("reviews_subtitle", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4 mb-6"
                    ),
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-6"
                ),

                # Section 5: Contact Info & Studio Address
                Div(
                    H4("5. Contact Info & Dar es Salaam Studio", cls="text-sm font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading border-b border-slate-800 pb-2"),
                    Div(
                        Div(
                            FormLabel("Agency Name"),
                            StyledInput(type="text", name="agency_name", value=SITE_CONFIG.get("agency_name", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Studio Address (Dar es Salaam)"),
                            StyledInput(type="text", name="address", value=SITE_CONFIG.get("address", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4"
                    ),
                    Div(
                        Div(
                            FormLabel("Phone Number"),
                            StyledInput(type="text", name="phone", value=SITE_CONFIG.get("phone", "")),
                            cls="w-full sm:w-1/3 mb-3"
                        ),
                        Div(
                            FormLabel("WhatsApp Number (no +)"),
                            StyledInput(type="text", name="whatsapp", value=SITE_CONFIG.get("whatsapp", "")),
                            cls="w-full sm:w-1/3 mb-3"
                        ),
                        Div(
                            FormLabel("Email Address"),
                            StyledInput(type="text", name="email", value=SITE_CONFIG.get("email", "")),
                            cls="w-full sm:w-1/3 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4 mb-6"
                    ),
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-6"
                ),

                Button(
                    Span("Save & Publish Live Customization Across All Pages"),
                    icon_check_circle("w-4 h-4 ml-1"),
                    type="submit",
                    cls="w-full bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white font-extrabold text-xs uppercase tracking-wider py-4 rounded-2xl transition-all shadow-lg flex items-center justify-center gap-2 font-heading cursor-pointer"
                ),
                action="/admin/customize",
                method="post",
                cls="bg-slate-900 dark:bg-white p-6 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            )
        )

    elif tab == "portfolio":
        # Portfolio Showcase CRUD
        portfolio_rows = []
        for item in PORTFOLIO_ITEMS:
            row = Tr(
                Td(Img(src=item["src"], cls="w-12 h-12 object-cover rounded-xl border border-slate-800 dark:border-slate-200")),
                Td(P(item["title"], cls="font-bold text-white dark:text-slate-900 text-xs font-heading")),
                Td(Span(item["discipline"], cls="px-2 py-0.5 bg-slate-800 dark:bg-slate-100 text-slate-300 dark:text-slate-700 font-bold text-[10px] rounded-md font-heading")),
                Td(P(item["client"], cls="text-xs text-slate-300 dark:text-slate-600")),
                Td(
                    A(
                        icon_trash("w-4 h-4 text-rose-400 dark:text-rose-600 hover:text-rose-300"),
                        href=f"/admin/portfolio/delete?id={item['id']}",
                        title="Delete Project",
                        cls="p-1 inline-block"
                    )
                ),
                cls="border-b border-slate-800 dark:border-slate-200"
            )
            portfolio_rows.append(row)

        content_view = Div(
            H3("Portfolio Showcase Project CRUD", cls="text-xl font-black text-white dark:text-slate-900 mb-4 font-heading"),
            Div(
                Form(
                    H4("Add New Portfolio Showcase Project", cls="text-xs font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading"),
                    Div(
                        Div(
                            FormLabel("Project Title", required=True),
                            StyledInput(type="text", name="title", value=portfolio_data.get("title", ""), placeholder="e.g. Swahili E-Commerce Web App", error_msg=field_errors.get("title", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Discipline", required=True),
                            StyledSelect(
                                Option("Web", value="Web"),
                                Option("Mobile", value="Mobile"),
                                Option("UI/UX", value="UI/UX"),
                                Option("Graphics", value="Graphics"),
                                Option("Data", value="Data"),
                                name="discipline",
                                error_msg=field_errors.get("discipline", "")
                            ),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4"
                    ),
                    Div(
                        Div(
                            FormLabel("Client Name", required=True),
                            StyledInput(type="text", name="client", value=portfolio_data.get("client", ""), placeholder="e.g. Safari Tours", error_msg=field_errors.get("client", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Image File Path", required=True),
                            StyledInput(type="text", name="src", value=portfolio_data.get("src", ""), placeholder="photos/web_booking_app_ui.jpg", error_msg=field_errors.get("src", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4"
                    ),
                    Div(
                        FormLabel("Tools / Tech Stack", required=True),
                        StyledInput(type="text", name="tools", value=portfolio_data.get("tools", ""), placeholder="FastHTML, Python, PostgreSQL", error_msg=field_errors.get("tools", ""), cls="mb-4"),
                    ),
                    Div(
                        FormLabel("Description Summary", required=True),
                        StyledTextarea(portfolio_data.get("desc", ""), name="desc", rows="3", placeholder="Project scope, results, and architecture summary...", error_msg=field_errors.get("desc", ""), cls="mb-6"),
                    ),
                    Button(
                        Span("Create Portfolio Project"),
                        icon_plus("w-4 h-4 ml-1"),
                        type="submit",
                        cls="bg-sky-600 hover:bg-sky-500 text-white font-extrabold text-xs uppercase px-6 py-3.5 rounded-xl cursor-pointer flex items-center gap-1.5 font-heading shadow-md"
                    ),
                    action="/admin/portfolio/add",
                    method="post",
                    novalidate=True,
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-8"
                ),

                Table(
                    Thead(
                        Tr(
                            Th("Image", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Title", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Discipline", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Client", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Action", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                        )
                    ),
                    Tbody(*portfolio_rows),
                    cls="w-full text-left"
                ),
                cls="bg-slate-900 dark:bg-white p-6 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            )
        )

    elif tab == "photos":
        # Photo / Image Library CRUD
        uploaded_photos = list_uploaded_photos()
        photo_cards = []
        for photo in uploaded_photos:
            card = Div(
                Div(
                    Img(src=f"/{photo['rel_path']}", cls="w-full h-36 object-cover rounded-xl mb-3 border border-slate-800 dark:border-slate-200"),
                    cls="relative"
                ),
                P(photo["filename"], cls="font-bold text-white dark:text-slate-900 text-xs truncate font-heading mb-1"),
                Div(
                    Span(f"{photo['size_kb']} KB", cls="text-[10px] font-semibold text-slate-400 dark:text-slate-500"),
                    Span(photo["modified"], cls="text-[10px] text-slate-500 dark:text-slate-400"),
                    cls="flex justify-between items-center mb-3"
                ),
                Div(
                    Input(type="text", value=photo["rel_path"], readonly=True, cls="w-full bg-slate-950 dark:bg-slate-100 text-[10px] text-sky-400 font-mono px-2 py-1 rounded border border-slate-800 mb-2"),
                    A(
                        Span("Delete Image"),
                        icon_trash("w-3.5 h-3.5 ml-1"),
                        href=f"/admin/photo/delete?filename={photo['filename']}",
                        cls="w-full bg-rose-950/80 hover:bg-rose-600 text-rose-300 hover:text-white py-1.5 rounded-lg text-[11px] font-bold flex items-center justify-center gap-1 transition-all border border-rose-800 font-heading"
                    )
                ),
                cls="p-4 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200"
            )
            photo_cards.append(card)

        content_view = Div(
            H3("Media & Computer Image Upload CRUD", cls="text-xl font-black text-white dark:text-slate-900 mb-4 font-heading"),
            Div(
                Form(
                    H4("Upload Image / Photo From Computer", cls="text-xs font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading"),
                    Div(
                        FormLabel("Select Picture / Photo File", required=True),
                        Input(type="file", name="photo", accept="image/*", cls="w-full bg-slate-900 dark:bg-slate-100 text-slate-300 dark:text-slate-800 text-xs p-3 rounded-xl border border-slate-700 dark:border-slate-300 mb-4"),
                    ),
                    Button(
                        Span("Upload Computer Photo to Server"),
                        icon_plus("w-4 h-4 ml-1"),
                        type="submit",
                        cls="bg-sky-600 hover:bg-sky-500 text-white font-extrabold text-xs uppercase px-6 py-3 rounded-xl cursor-pointer flex items-center gap-1.5 font-heading shadow-md"
                    ),
                    action="/admin/upload-photo",
                    method="post",
                    enctype="multipart/form-data",
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-8"
                ),
                H4("Uploaded Photos & Graphics Gallery", cls="text-sm font-black text-white dark:text-slate-900 mb-4 font-heading"),
                Div(
                    *photo_cards if photo_cards else [P("No images uploaded yet.", cls="text-xs text-slate-400 py-6 text-center")],
                    cls="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4"
                ),
                cls="bg-slate-900 dark:bg-white p-6 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            )
        )

    elif tab == "reviews":
        # Client Reviews / Testimonials CRUD
        review_rows = []
        for item in TESTIMONIALS_LIST:
            row = Tr(
                Td(P(item["name"], cls="font-bold text-white dark:text-slate-900 text-xs font-heading")),
                Td(P(item.get("role", ""), cls="text-xs text-slate-300 dark:text-slate-600")),
                Td(P(item.get("company", ""), cls="text-xs text-slate-300 dark:text-slate-600")),
                Td(P(item.get("quote", ""), cls="text-xs text-slate-400 line-clamp-2 max-w-xs")),
                Td(
                    A(
                        icon_trash("w-4 h-4 text-rose-400 dark:text-rose-600 hover:text-rose-300"),
                        href=f"/admin/review/delete?id={item['id']}",
                        title="Delete Review",
                        cls="p-1 inline-block"
                    )
                ),
                cls="border-b border-slate-800 dark:border-slate-200"
            )
            review_rows.append(row)

        content_view = Div(
            H3("Client Testimonials & Reviews CRUD", cls="text-xl font-black text-white dark:text-slate-900 mb-4 font-heading"),
            Div(
                Form(
                    H4("Add New Client Review", cls="text-xs font-black uppercase text-sky-400 dark:text-sky-600 mb-4 font-heading"),
                    Div(
                        Div(
                            FormLabel("Client Full Name", required=True),
                            StyledInput(type="text", name="name", placeholder="e.g. Sarah Juma", error_msg=field_errors.get("name", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Role / Title", required=True),
                            StyledInput(type="text", name="role", placeholder="e.g. Managing Director", error_msg=field_errors.get("role", "")),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4"
                    ),
                    Div(
                        Div(
                            FormLabel("Company Name", required=True),
                            StyledInput(type="text", name="company", placeholder="e.g. Kilimanjaro Logistics"),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        Div(
                            FormLabel("Location", required=True),
                            StyledInput(type="text", name="loc", placeholder="e.g. Dar es Salaam, Tanzania"),
                            cls="w-full sm:w-1/2 mb-3"
                        ),
                        cls="flex flex-col sm:flex-row gap-4"
                    ),
                    Div(
                        FormLabel("Review Quote / Feedback", required=True),
                        StyledTextarea("", name="quote", rows="3", placeholder="Write client feedback summary...", error_msg=field_errors.get("quote", ""), cls="mb-6"),
                    ),
                    Button(
                        Span("Add Client Testimonial"),
                        icon_plus("w-4 h-4 ml-1"),
                        type="submit",
                        cls="bg-sky-600 hover:bg-sky-500 text-white font-extrabold text-xs uppercase px-6 py-3.5 rounded-xl cursor-pointer flex items-center gap-1.5 font-heading shadow-md"
                    ),
                    action="/admin/review/add",
                    method="post",
                    novalidate=True,
                    cls="p-6 bg-slate-950/60 dark:bg-slate-50/60 rounded-2xl border border-slate-800 dark:border-slate-200 mb-8"
                ),

                Table(
                    Thead(
                        Tr(
                            Th("Client Name", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Role", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Company", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Review Quote", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                            Th("Action", cls="text-[11px] font-bold uppercase text-slate-400 dark:text-slate-500 font-heading"),
                        )
                    ),
                    Tbody(*review_rows if review_rows else [Tr(Td("No client reviews recorded.", colspan=5, cls="text-center py-6 text-xs text-slate-400"))]),
                    cls="w-full text-left"
                ),
                cls="bg-slate-900 dark:bg-white p-6 rounded-3xl border border-slate-800 dark:border-slate-200 shadow-sm"
            )
        )

    layout_wrapper = Div(
        sidebar,
        Div(
            toast,
            content_view,
            cls="ml-64 p-8 min-h-screen"
        ),
        cls="bg-slate-950 dark:bg-slate-50 min-h-screen text-slate-100 dark:text-slate-900 transition-colors duration-200"
    )

    return MainLayout(layout_wrapper, title="Admin Dashboard | Designhub Studio")

def AdminInquiryDeleteRoute(session, id: int):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    delete_contact_submission(id)
    return RedirectResponse("/admin?tab=inquiries&msg=Inquiry+deleted", status_code=303)

def AdminInquiryStatusPostRoute(session, id: int, status: str = "New"):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    update_contact_submission_status(id, status)
    return RedirectResponse(f"/admin?tab=inquiries&msg=Updated+inquiry+#{id}+status+to+{status}", status_code=303)

def AdminPortfolioAddRoute(session, title: str = "", discipline: str = "Web", client: str = "", src: str = "", tools: str = "", desc: str = ""):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)

    raw_data = {
        "title": title,
        "discipline": discipline,
        "client": client,
        "src": src,
        "tools": tools,
        "desc": desc
    }
    
    try:
        validated_data = PortfolioAddSchema.model_validate(raw_data)
        category = f"{validated_data.discipline} Project"
        add_portfolio_item(
            title=validated_data.title,
            category=category,
            discipline=validated_data.discipline,
            client=validated_data.client,
            src=validated_data.src,
            desc=validated_data.desc,
            tools=validated_data.tools
        )
        return RedirectResponse("/admin?tab=portfolio&msg=New+portfolio+project+created", status_code=303)
    except ValidationError as ve:
        field_errors = {}
        for err in ve.errors():
            field_name = err["loc"][0] if err["loc"] else "general"
            msg = err["msg"].replace("Value error, ", "")
            field_errors[field_name] = msg
        return AdminDashboardRoute(session, tab="portfolio", field_errors=field_errors, portfolio_data=raw_data)

def AdminPortfolioDeleteRoute(session, id: int):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    delete_portfolio_item(id)
    return RedirectResponse("/admin?tab=portfolio&msg=Portfolio+item+deleted", status_code=303)

def AdminReviewAddRoute(session, name: str = "", role: str = "", company: str = "", loc: str = "", quote: str = ""):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    
    raw_data = {"name": name, "role": role, "company": company, "loc": loc, "quote": quote}
    try:
        validated_data = ReviewFormSchema.model_validate(raw_data)
        add_testimonial(
            name=validated_data.name,
            role=validated_data.role,
            company=validated_data.company,
            loc=validated_data.loc,
            quote=validated_data.quote
        )
        return RedirectResponse("/admin?tab=reviews&msg=New+client+review+added", status_code=303)
    except ValidationError as ve:
        field_errors = {}
        for err in ve.errors():
            field_name = err["loc"][0] if err["loc"] else "general"
            msg = err["msg"].replace("Value error, ", "")
            field_errors[field_name] = msg
        return AdminDashboardRoute(session, tab="reviews", field_errors=field_errors)

def AdminReviewDeleteRoute(session, id: int):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    delete_testimonial(id)
    return RedirectResponse("/admin?tab=reviews&msg=Review+deleted", status_code=303)

def AdminCustomizePostRoute(session, **form_kwargs):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    update_site_config(form_kwargs)
    return RedirectResponse("/admin?tab=customize&msg=Website+configuration+updated+live!", status_code=303)

def AdminUploadPhotoPostRoute(session, photo=None):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    if photo and hasattr(photo, "filename") and photo.filename:
        filename = os.path.basename(photo.filename).replace(" ", "_")
        photos_dir = os.path.join(os.path.dirname(__file__), "photos")
        os.makedirs(photos_dir, exist_ok=True)
        dest_path = os.path.join(photos_dir, filename)
        content = photo.file.read() if hasattr(photo, "file") else photo.read()
        with open(dest_path, "wb") as f:
            f.write(content)
        return RedirectResponse(f"/admin?tab=photos&msg=Uploaded+photo+{filename}+to+photos/", status_code=303)
    return RedirectResponse("/admin?tab=photos&msg=No+file+selected", status_code=303)

def AdminPhotoDeleteRoute(session, filename: str):
    if not session.get("logged_in"):
        return RedirectResponse("/admin/login", status_code=303)
    success = delete_uploaded_photo(filename)
    if success:
        return RedirectResponse(f"/admin?tab=photos&msg=Deleted+photo+{filename}", status_code=303)
    return RedirectResponse(f"/admin?tab=photos&msg=Failed+to+delete+{filename}", status_code=303)