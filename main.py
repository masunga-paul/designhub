import os
import logging
from dotenv import load_dotenv
from fasthtml.common import *
from monsterui.all import *

load_dotenv()

# Filter out repetitive Chrome DevTools /json/ polling logs from terminal output
class DevToolsLogFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        return "/json/" not in record.getMessage()

logging.getLogger("uvicorn.access").addFilter(DevToolsLogFilter())


# Import page route handlers for Designhub
from home import homepage
from about import AboutRoute
from services import ServicesRoute
from projects import ProjectsRoute
from reviews import ReviewsRoute, ReviewsPostRoute
from contact import ContactRoute, ContactPostRoute
from admin import (
    AdminDashboardRoute, AdminLoginRoute, AdminLoginPostRoute, AdminLogoutRoute,
    AdminInquiryDeleteRoute, AdminInquiryStatusPostRoute, AdminPortfolioAddRoute,
    AdminPortfolioDeleteRoute, AdminReviewAddRoute, AdminReviewDeleteRoute,
    AdminCustomizePostRoute, AdminUploadPhotoPostRoute, AdminPhotoDeleteRoute
)

# Header & Theme setup using MonsterUI
hdrs = Theme.blue.headers()

secret_key = os.getenv("SECRET_KEY", "designhub_prod_session_secret_key_809454")

app, rt = fast_app(
    hdrs=hdrs,
    pwr=True,
    secret_key=secret_key,
    title="Designhub | Web, Mobile, UI/UX, Graphics & Data Studio"
)



# Serve static images from photos directory
@rt("/photos/{fname:path}")
def get(fname: str):
    photo_path = os.path.join(os.path.dirname(__file__), "photos", fname)
    if os.path.exists(photo_path):
        return FileResponse(photo_path)
    return Response("Image not found", status_code=404)

# Handle DevTools CDP queries silently
@rt("/json/{path:path}")
def get(path: str):
    return Response("{}", media_type="application/json")

# 1. Homepage

@rt("/")
def get():
    return homepage()

# 2. About Us Page
@rt("/about")
def get():
    return AboutRoute()

# 3. Services & Capabilities Page
@rt("/services")
def get():
    return ServicesRoute()

# 4. Portfolio & Projects Showcase
@rt("/portfolio")
def get(cat: str = "All"):
    return ProjectsRoute(filter_cat=cat)

@rt("/projects")
def get(cat: str = "All"):
    return ProjectsRoute(filter_cat=cat)

# 5. Client Reviews & Feedback Page
@rt("/reviews")
def get(msg: str = ""):
    return ReviewsRoute(msg=msg)

@rt("/reviews")
def post(quote: str = "", name: str = "", role: str = "", company: str = "", loc: str = ""):
    return ReviewsPostRoute(quote, name, role, company, loc)

# 6. Contact & Project Quote Page
@rt("/contact")
def get(msg: str = "", discipline: str = "Web Development"):
    return ContactRoute(msg=msg, discipline_preselect=discipline)

@rt("/contact")
def post(name: str = "", email: str = "", phone: str = "", discipline: str = "Web Development", budget: str = "", message: str = ""):
    return ContactPostRoute(name, email, phone, discipline, budget, message)

# 7. Admin Management Portal (With Fixed Sidebar, Live Customizer, Computer Uploads & Analytics Charts)
@rt("/admin")
def get(session, tab: str = "overview", msg: str = ""):
    return AdminDashboardRoute(session, tab=tab, msg=msg)

@rt("/admin/login")
def get(session):
    if session.get("logged_in"):
        return RedirectResponse("/admin", status_code=303)
    return AdminLoginRoute()

@rt("/admin/login")
async def post(session, request: Request):
    return await AdminLoginPostRoute(session, request)


@rt("/admin/logout")
def get(session):
    return AdminLogoutRoute(session)

@rt("/admin/inquiry/delete")
def get(session, id: int = 0):
    return AdminInquiryDeleteRoute(session, id)

@rt("/admin/inquiry/status")
def post(session, id: int = 0, status: str = "New"):
    return AdminInquiryStatusPostRoute(session, id, status)

@rt("/admin/portfolio/add")
def post(session, title: str = "", discipline: str = "Web", client: str = "", src: str = "", tools: str = "", desc: str = ""):
    return AdminPortfolioAddRoute(session, title, discipline, client, src, tools, desc)

@rt("/admin/portfolio/delete")
def get(session, id: int = 0):
    return AdminPortfolioDeleteRoute(session, id)

@rt("/admin/review/add")
def post(session, name: str = "", role: str = "", company: str = "", loc: str = "", quote: str = ""):
    return AdminReviewAddRoute(session, name, role, company, loc, quote)

@rt("/admin/review/delete")
def get(session, id: int = 0):
    return AdminReviewDeleteRoute(session, id)

@rt("/admin/customize")
async def post(session, request: Request):
    form_data = await request.form()
    return AdminCustomizePostRoute(session, **dict(form_data))

@rt("/admin/upload-photo")
def post(session, photo: UploadFile = None):
    return AdminUploadPhotoPostRoute(session, photo=photo)

@rt("/admin/photo/delete")
def get(session, filename: str = ""):
    return AdminPhotoDeleteRoute(session, filename)

serve()