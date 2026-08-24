# hire.py
from fasthtml.common import *
from urllib.parse import quote
from layout import shell, section_title, WHATSAPP_URL, PHONE_DISPLAY, PHONE_TEL

SERVICES = ["Graphic Design", "UI/UX Design", "Web Development", "Data Analysis", "Full Package"]
BUDGETS  = ["< TZS 800,000", "TZS 1,000,000 – TZS 2,000,000", "TZS 3,000,000 – TZS 4,000,000", "$TZS 5,000,000"]

def hire_form():
    return Form(
        Input(name="name",  placeholder="Your name", required=True, cls="inp mb-4"),
        Input(name="reach", placeholder="Phone or email",           cls="inp mb-4"),
        Select(*[Option(s) for s in SERVICES], name="service", cls="inp mb-4"),
        Select(*[Option(b) for b in BUDGETS],  name="budget",  cls="inp mb-4"),
        Textarea(name="message", rows=4, placeholder="Project details", cls="inp mb-4"),
        Button("🚀  Hire Design Hub", cls="grad-btn px-8 py-3 font-medium w-full"),
        Div(id="hire-result", cls="mt-4"),
        hx_post="/hire", hx_target="#hire-result", hx_swap="innerHTML")

def register(app):
    @app.get("/hire")
    def hire(req):
        return shell(req, "Hire Me", "/hire",
            section_title("Let's build something", "Hire Me"),
            Div(
                Div(P(f"Prefer direct? Call {PHONE_DISPLAY}", cls="text-gray-300"),
                    A("Call now", href=PHONE_TEL, cls="pill px-5 py-2 inline-block mt-3 mr-3"),
                    A("WhatsApp", href=WHATSAPP_URL, target="_blank",
                      cls="pill px-5 py-2 inline-block mt-3"),
                    cls="flex-1"),
                Div(hire_form(), cls="flex-1"),
                cls="card-dark p-8 flex flex-col md:flex-row gap-10"))

    @app.post("/hire")
    def hire_submit(name: str, reach: str = "", service: str = "",
                    budget: str = "", message: str = ""):
        wa = WHATSAPP_URL + "?text=" + quote(
            f"Hi Design Hub! I'm {name}. I'd like to hire you for {service} "
            f"(budget {budget}). {message}")
        return Div(
            P(f"🎉 Request received, {name}!", cls="font-bold text-lg text-green-400"),
            P("Confirm instantly to skip the queue:", cls="text-gray-300 text-sm mt-2"),
            A("Confirm on WhatsApp →", href=wa, target="_blank",
              cls="grad-btn px-6 py-2.5 inline-block mt-3"),
            cls="card-dark p-6")