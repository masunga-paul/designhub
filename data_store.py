import os
from datetime import datetime

SITE_CONFIG = {

    # Brand Information
    "agency_name": "Designhub",
    "agency_tagline": "Web Development • Mobile Apps • UI/UX Design • Graphics • Data Analysis",
    "location": "Dar es Salaam, Tanzania",
    "address": "Mwenge, Dar es Salaam, Tanzania",
    "phone": "+255 657 809 454",
    "email": "info@designhub.co.tz",
    "whatsapp": "255657809454",
    "working_hours": "Mon - Fri: 8:00 AM - 7:00 PM EAT",

    # Hero Banner (Home Page)
    "hero_badge": "Dar es Salaam's Premier Tech & Design Studio",
    "hero_title": "Crafting Web Apps, Mobile Systems & Data Intelligence",
    "hero_subtitle": "Designhub is a full-spectrum digital studio based in Dar es Salaam. We empower African and global enterprises through high-performance Web Applications, Cross-Platform Mobile Apps, Human-Centered UI/UX Design, Corporate Graphics, and Projects Data Analytics.",
    "hero_img": "photos/Man_coding_on_multiple_monitors_202608240913.jpeg",
    "hero_cta": "Get Free Quote",


    # About Page
    "about_badge": "OUR STORY & MANDATE",
    "about_heading": "Innovating Digital Experiences in Tanzania & Across the Globe",
    "about_story": "Founded in Dar es Salaam, Designhub bridges high-performance software engineering, user-centered design, and business data analytics. We help companies turn complex challenges into elegant web platforms, mobile products, memorable visual brands, and data-driven strategies.",
    "about_img": "photos/studio_workspace_about.jpg",
    "about_mission": "To empower African and global enterprises with world-class software, captivating design, and analytical clarity.",
    "about_vision": "To be East Africa's benchmark tech and design studio for digital transformation.",

    # Services Page
    "services_badge": "OUR DIGITAL SOLUTIONS",
    "services_title": "Services & Technical Expertise",
    "services_subtitle": "Designhub provides comprehensive digital development, human-centered UI/UX design, brand graphics, and business data analytics tailored for scaling organizations.",
    "pillar_1_title": "Web Development",
    "pillar_1_desc": "High-speed, secure, and scalable web applications engineered with FastHTML, Python, React, and modern full-stack architectures.",
    "pillar_2_title": "Mobile App Development",
    "pillar_2_desc": "Feature-packed iOS and Android apps built with Flutter and React Native for smooth performance and offline capability.",
    "pillar_3_title": "UI/UX Product Design",
    "pillar_3_desc": "User-tested wireframes, interactive Figma prototypes, and cohesive design systems engineered for high conversion rates.",
    "pillar_4_title": "Graphics & Brand Identity",
    "pillar_4_desc": "Distinctive logos, corporate branding suites, print media, and social media creative assets designed to captivate audiences.",
    "pillar_5_title": "Data Analysis & BI",
    "pillar_5_desc": "Transform raw business data into interactive PowerBI & Python dashboards, SQL data models, and executive insights.",

    # Projects / Portfolio Page
    "projects_badge": "CURATED PORTFOLIO",
    "projects_title": "Featured Case Studies & Software Works",
    "projects_subtitle": "Explore our recent digital projects delivered for clients across Dar es Salaam, East Africa, and globally.",

    # Reviews Page
    "reviews_badge": "CLIENT TESTIMONIALS",
    "reviews_title": "What Our Clients Say About Designhub",
    "reviews_subtitle": "Real feedback from leaders, founders, and enterprise executives who trust Designhub for engineering, design, and data science.",

    # Contact Page
    "contact_badge": "START A PROJECT",
    "contact_title": "Let's Build Something Exceptional Together",
    "contact_subtitle": "Fill out the project scope form below or reach out directly to our Dar es Salaam engineering studio.",

    # Key Statistics
    "stat_1_num": "150+",
    "stat_1_label": "Projects Delivered",
    "stat_2_num": "98%",
    "stat_2_label": "Client Satisfaction",
    "stat_3_num": "5+",
    "stat_3_label": "Core Disciplines",
    "stat_4_num": "10M+",
    "stat_4_label": "Data Points Analyzed",

    # Footer & Social Links
    "footer_about": "Designhub is a full-spectrum digital studio based in Dar es Salaam, Tanzania specializing in Web Development, Mobile Apps, UI/UX, Graphics, and Data Science.",
    "facebook_url": "https://facebook.com",
    "instagram_url": "https://instagram.com",
    "linkedin_url": "https://linkedin.com",
    "github_url": "https://github.com"
}


SERVICES_LIST = [
    {
        "id": 1,
        "title": "Web Development",
        "category": "Web Development",
        "badge": "Full-Stack & Web Apps",
        "desc": "Custom web applications, enterprise portals, e-commerce platforms, and API backend architectures built with FastHTML, Python, React, and Tailwind CSS.",
        "icon_svg": '<svg class="w-7 h-7 text-sky-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9"/></svg>',
        "features": ["FastHTML & Python Microservices", "Responsive Web Apps", "REST & GraphQL APIs", "PostgreSQL & Database Architecture", "Payment Gateway Integration (M-Pesa, Card, FLW)"],
        "tools": ["Python", "FastHTML", "React", "Tailwind CSS", "PostgreSQL"]
    },
    {
        "id": 2,
        "title": "Mobile App Development",
        "category": "Mobile Apps",
        "badge": "iOS & Android",
        "desc": "Cross-platform and native mobile apps with biometric security, offline synchronization, real-time push notifications, and high fps performance.",
        "icon_svg": '<svg class="w-7 h-7 text-emerald-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 18h.01M8 21h8a2 2 0 002-2V5a2 2 0 00-2-2H8a2 2 0 00-2 2v14a2 2 0 002 2z"/></svg>',
        "features": ["Flutter & Dart Cross-Platform Apps", "Firebase & Cloud Backend Sync", "Offline-First Data Storage", "Location & Maps SDK Integration", "App Store & Play Store Deployment"],
        "tools": ["Flutter", "React Native", "Firebase", "SQLite", "REST APIs"]
    },
    {
        "id": 3,
        "title": "UI/UX & Product Design",
        "category": "UI/UX Design",
        "badge": "User Experience",
        "desc": "Human-centered digital design services. We craft wireframes, interactive Figma prototypes, usability tests, and design systems for maximum engagement.",
        "icon_svg": '<svg class="w-7 h-7 text-indigo-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01"/></svg>',
        "features": ["User Journey Mapping & Persona Research", "High-Fidelity Figma Wireframing", "Interactive Clickable Prototypes", "Design System & Style Guides", "UX Audit & Conversion Optimization"],
        "tools": ["Figma", "Adobe XD", "Prototyping", "Design Systems"]
    },
    {
        "id": 4,
        "title": "Graphics Design & Branding",
        "category": "Graphics Design",
        "badge": "Visual Identity",
        "desc": "Creating iconic brand identity guidelines, corporate logo packages, print marketing materials, packaging artwork, and social media creative toolkits.",
        "icon_svg": '<svg class="w-7 h-7 text-amber-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>',
        "features": ["Corporate Identity & Logo Design", "Brand Style Guides & Typography", "Print & Packaging Artwork", "Social Media Templates & Banners", "Vector Art & Custom Illustrations"],
        "tools": ["Adobe Illustrator", "Photoshop", "InDesign", "Branding Suites"]
    },
    {
        "id": 5,
        "title": "Data Analysis & BI",
        "category": "Data Analysis",
        "badge": "Business Intelligence",
        "desc": "Turn unstructured business data into interactive visual dashboards, automated data cleaning pipelines, statistical models, and executive insights.",
        "icon_svg": '<svg class="w-7 h-7 text-purple-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>',
        "features": ["Interactive PowerBI & Tableau Dashboards", "Python Data Manipulation (Pandas/NumPy)", "SQL Query Optimization & Data Modeling", "Sales & Revenue Trend Analysis", "Predictive Forecasting & Reporting"],
        "tools": ["Python", "R", "PowerBI", "SQL", "Tableau", "Excel"]
    }
]

PORTFOLIO_ITEMS = [
    {
        "id": 1,
        "title": "Finance Mobile App",
        "category": "Mobile App",
        "discipline": "Mobile",
        "client": "Fintech company Ltd",
        "src": "photos/Modern Finance App UI _ Dark Mode Banking App Design.jpeg",
        "desc": "Cross-platform mobile payment wallet app with biometrics, instant M-Pesa / Tigo Pesa integration, and expense analytics.",
        "tools": "Flutter, Supabase, REST APIs"
    },
    {
        "id": 2,
        "title":  "Admin Dashboard UI/UX System",
        "category": "UI/UX Design",
        "discipline": "UI/UX",
        "client": "Digital Solutions Ltd",
        "src": "photos/CRM panel UX_UI design.jpeg",
        "desc": "Comprehensive clinical & patient portal UI design with interactive wireframes and design system component library.",
        "tools": "Figma, Sketch, Wireframing"
    },
    {
        "id": 3,
        "title": "Web Booking Engine",
        "category": "Web Development",
        "discipline": "Web",
        "client": "Safari Tours Tanzania",
        "src": "photos/web_booking_app_ui.jpg",
        "desc": "High-performance web reservation system with real-time itinerary planning, interactive maps, and automated invoice generation.",
        "tools": "FastHTML, Python, Tailwind CSS, PostgreSQL"
    },
    {
        "id": 4,
        "title": "Retail Sales Intelligence Dashboard",
        "category": "Data Analysis",
        "discipline": "Data",
        "client": "Swahili Retail Group",
        "src": "photos/data_analytics_dashboard_ui.jpg",
        "desc": "Executive BI dashboard tracking 2M+ transactions, inventory turnover, and store profitability metrics across Dar es Salaam.",
        "tools": "Python, PowerBI, SQL, Pandas"
    },
    {
        "id": 5,
        "title": "Visual Brand Strategy",
        "category": "Graphics Design",
        "discipline": "Graphics",
        "client": "Zanzibar Spice Co.",
        "src": "photos/graphics_branding_mockup.jpg",
        "desc": "Full visual rebranding kit including logo design, eco-friendly product packaging, and social media brand guidelines.",
        "tools": "Adobe Illustrator, Photoshop, Print Design"
    },
    {
        "id": 6,
        "title": "Logistics Container Tracker",
        "category": "Web Development",
        "discipline": "Web",
        "client": "Dar Freight & Freight Ltd",
        "src": "photos/logistics_web_portal_ui.jpg",
        "desc": "Port & freight management portal allowing shipping clients to track container status live via GPS and SMS notifications.",
        "tools": "FastHTML, Python, REST APIs"
    },
    {
        "id": 7,
        "title": "Agritech Mobile App",
        "category": "Mobile App",
        "discipline": "Mobile",
        "client": "AgriTech East Africa",
        "src": "photos/agritech_mobile_app_ui.jpg",
        "desc": "Farmers advisory mobile app equipped with offline disease diagnosis, local market price updates, and weather alerts.",
        "tools": "Flutter, SQLite, Weather API"
    },
    {
        "id": 8,
        "title": "Commercial Financial Analytics",
        "category": "Data Analysis",
        "discipline": "Data",
        "client": "Azania Finance Group",
        "src": "photos/financial_analytics_dashboard_ui.jpg",
        "desc": "Automated financial risk model and credit performance dashboard for commercial loans portfolio in Tanzania.",
        "tools": "PowerBI, SQL, Python Data Science"
    }
]

TESTIMONIALS_LIST = [
    {
        "id": 1,
        "quote": "Designhub transformed our payment workflow into a smooth, reliable mobile application. Their expertise in both UI/UX design and Flutter development delivered beyond our expectations!",
        "name": "Joseph Mwangi",
        "role": "Chief Technology Officer",
        "company": "Kilimanjaro Tech",
        "loc": "Dar es Salaam, Tanzania"
    },
    {
        "id": 2,
        "quote": "The data analytics dashboard designed by Designhub gave our executive board total clarity over daily store sales and inventory across Dar es Salaam.",
        "name": "Amina Said",
        "role": "Head of Retail Operations",
        "company": "Swahili Retail Group",
        "loc": "Dar es Salaam, Tanzania"
    },
    {
        "id": 3,
        "quote": "Designhub built our tour booking engine using FastHTML and Python. The site is blazing fast, user-friendly, and boosted our booking conversions by 45%.",
        "name": "David Mtema",
        "role": "Managing Director",
        "company": "Safari Tours Tanzania",
        "loc": "Arusha, Tanzania"
    },
    {
        "id": 4,
        "quote": "Their branding and graphic design work gave our spice export company a world-class look. Highly recommended for any brand looking for top-tier visual identity!",
        "name": "Farida Hassan",
        "role": "Brand Manager",
        "company": "Zanzibar Spice Co.",
        "loc": "Zanzibar, Tanzania"
    }
]

CONTACT_SUBMISSIONS = [
    {
        "id": 1,
        "name": "Baraka Elias",
        "email": "baraka@example.co.tz",
        "phone": "+255 712 345 678",
        "discipline": "Web Development",
        "budget": "$1,000 - $3,000",
        "message": "We need a custom e-commerce web platform for our retail chain in Dar es Salaam with M-Pesa integration.",
        "timestamp": "Aug 22, 2026 at 10:30 AM"
    },
    {
        "id": 2,
        "name": "Sophia Kimaro",
        "email": "sophia@example.com",
        "phone": "+255 754 987 654",
        "discipline": "Data Analysis",
        "budget": "$3,000 - $5,000",
        "message": "Looking for a PowerBI & Python data analyst to build automated weekly sales & inventory reporting dashboards.",
        "timestamp": "Aug 23, 2026 at 02:15 PM"
    }
]

# Helper Functions for CRUD Operations

# --- PORTFOLIO ITEMS ---
def add_portfolio_item(title: str, category: str, discipline: str, client: str, src: str, desc: str, tools: str):
    new_id = max([item["id"] for item in PORTFOLIO_ITEMS], default=0) + 1
    item = {
        "id": new_id,
        "title": title,
        "category": category,
        "discipline": discipline,
        "client": client,
        "src": src,
        "desc": desc,
        "tools": tools
    }
    PORTFOLIO_ITEMS.insert(0, item)
    return item

def update_portfolio_item(item_id: int, title: str, category: str, discipline: str, client: str, src: str, desc: str, tools: str):
    for item in PORTFOLIO_ITEMS:
        if item["id"] == item_id:
            item["title"] = title
            item["category"] = category
            item["discipline"] = discipline
            item["client"] = client
            item["src"] = src
            item["desc"] = desc
            item["tools"] = tools
            return item
    return None

def delete_portfolio_item(item_id: int):
    global PORTFOLIO_ITEMS
    PORTFOLIO_ITEMS[:] = [item for item in PORTFOLIO_ITEMS if item["id"] != item_id]

# --- TESTIMONIALS ---
def add_testimonial(quote: str, name: str, role: str, company: str, loc: str):
    new_id = max([item["id"] for item in TESTIMONIALS_LIST], default=0) + 1
    testimony = {"id": new_id, "quote": quote, "name": name, "role": role, "company": company, "loc": loc}
    TESTIMONIALS_LIST.insert(0, testimony)
    return testimony

def update_testimonial(item_id: int, quote: str, name: str, role: str, company: str, loc: str):
    for testimony in TESTIMONIALS_LIST:
        if testimony["id"] == item_id:
            testimony["quote"] = quote
            testimony["name"] = name
            testimony["role"] = role
            testimony["company"] = company
            testimony["loc"] = loc
            return testimony
    return None

def delete_testimonial(item_id: int):
    global TESTIMONIALS_LIST
    TESTIMONIALS_LIST[:] = [item for item in TESTIMONIALS_LIST if item["id"] != item_id]

# --- CONTACT SUBMISSIONS ---
def add_contact_submission(name: str, email: str, phone: str = "", discipline: str = "General", budget: str = "", message: str = ""):
    import datetime
    new_id = max([item["id"] for item in CONTACT_SUBMISSIONS], default=0) + 1
    now_str = datetime.datetime.now().strftime("%b %d, %Y at %I:%M %p")
    entry = {
        "id": new_id,
        "name": name,
        "email": email,
        "phone": phone,
        "discipline": discipline,
        "budget": budget,
        "message": message,
        "timestamp": now_str
    }
    CONTACT_SUBMISSIONS.insert(0, entry)
    return entry

def delete_contact_submission(item_id: int):
    global CONTACT_SUBMISSIONS
    CONTACT_SUBMISSIONS[:] = [item for item in CONTACT_SUBMISSIONS if item["id"] != item_id]

# --- ANALYTICS FOR ADMIN DASHBOARD ---
def get_submission_trends():
    import datetime
    date_counts = {}
    for sub in CONTACT_SUBMISSIONS:
        ts = sub.get("timestamp", "")
        dt = None
        if " at " in ts:
            date_part = ts.split(" at ")[0].strip()
            for fmt in ("%b %d, %Y", "%Y-%m-%d", "%d/%m/%Y"):
                try:
                    dt = datetime.datetime.strptime(date_part, fmt).date()
                    break
                except Exception:
                    pass
        if not dt:
            dt = datetime.datetime.now().date()
        date_counts[dt] = date_counts.get(dt, 0) + 1

    if not date_counts:
        today = datetime.datetime.now().date()
        dates = [today - datetime.timedelta(days=i) for i in range(6, -1, -1)]
        categories = [d.strftime("%b %d") for d in dates]
        series = [0] * 7
        return categories, series

    sorted_dates = sorted(date_counts.keys())
    if len(sorted_dates) == 1:
        single_date = sorted_dates[0]
        start_date = single_date - datetime.timedelta(days=3)
        dates = [start_date + datetime.timedelta(days=i) for i in range(7)]
        categories = [d.strftime("%b %d") for d in dates]
        series = [date_counts.get(d, 0) for d in dates]
        return categories, series

    min_date, max_date = sorted_dates[0], sorted_dates[-1]
    total_days = (max_date - min_date).days + 1
    if total_days <= 14:
        all_dates = [min_date + datetime.timedelta(days=i) for i in range(total_days)]
        categories = [d.strftime("%b %d") for d in all_dates]
        series = [date_counts.get(d, 0) for d in all_dates]
        return categories, series
    else:
        recent_dates = sorted_dates[-10:]
        categories = [d.strftime("%b %d") for d in recent_dates]
        series = [date_counts[d] for d in recent_dates]
        return categories, series

def get_discipline_breakdown():
    counts = {
        "Web Development": 0,
        "Mobile Apps": 0,
        "UI/UX Design": 0,
        "Graphics Design": 0,
        "Data Analysis": 0,
        "General": 0
    }
    for sub in CONTACT_SUBMISSIONS:
        disc = sub.get("discipline", "General")
        if disc in counts:
            counts[disc] += 1
        else:
            counts["General"] += 1
    
    labels = list(counts.keys())
    series = list(counts.values())
    return labels, series

def update_site_config(new_config: dict):
    """
    Update global SITE_CONFIG parameters dynamically from admin panel.
    """
    for key, val in new_config.items():
        if val is not None and str(val).strip() != "":
            SITE_CONFIG[key] = val

    if len(SERVICES_LIST) >= 5:
        SERVICES_LIST[0]["desc"] = SITE_CONFIG.get("pillar_1_desc", SERVICES_LIST[0]["desc"])
        SERVICES_LIST[1]["desc"] = SITE_CONFIG.get("pillar_2_desc", SERVICES_LIST[1]["desc"])
        SERVICES_LIST[2]["desc"] = SITE_CONFIG.get("pillar_3_desc", SERVICES_LIST[2]["desc"])
        SERVICES_LIST[3]["desc"] = SITE_CONFIG.get("pillar_4_desc", SERVICES_LIST[3]["desc"])
        SERVICES_LIST[4]["desc"] = SITE_CONFIG.get("pillar_5_desc", SERVICES_LIST[4]["desc"])

import os

def list_uploaded_photos():
    photos_dir = os.path.join(os.path.dirname(__file__), "photos")
    if not os.path.exists(photos_dir):
        return []
    items = []
    for f in os.listdir(photos_dir):
        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif')):
            path = os.path.join(photos_dir, f)
            stat = os.stat(path)
            items.append({
                "filename": f,
                "rel_path": f"photos/{f}",
                "size_kb": round(stat.st_size / 1024, 1),
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M")
            })
    return sorted(items, key=lambda x: x["filename"].lower())

def delete_uploaded_photo(filename: str):
    filename = os.path.basename(filename)
    photos_dir = os.path.join(os.path.dirname(__file__), "photos")
    filepath = os.path.join(photos_dir, filename)
    if os.path.exists(filepath) and os.path.isfile(filepath):
        os.remove(filepath)
        return True
    return False

def get_portfolio_category_breakdown():
    counts = {
        "Web": 0,
        "Mobile": 0,
        "UI/UX": 0,
        "Graphics": 0,
        "Data": 0
    }
    for item in PORTFOLIO_ITEMS:
        disc = item.get("discipline", "Web")
        if disc in counts:
            counts[disc] += 1
        else:
            counts[disc] = 1
    return list(counts.keys()), list(counts.values())

def update_contact_submission_status(submission_id: int, status: str):
    for sub in CONTACT_SUBMISSIONS:
        if sub["id"] == submission_id:
            sub["status"] = status
            return True
    return False



