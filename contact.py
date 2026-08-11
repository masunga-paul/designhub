# contact.py
from fasthtml.common import *
from layout import (shell, section_title, PHONE_DISPLAY, PHONE_TEL, WHATSAPP_URL)

def info_cards():
    return Div(
        Div(P("", cls="text-3xl"), H3("Call us", cls="font-bold mt-3"),
            A(PHONE_DISPLAY, href=PHONE_TEL, cls="grad-text font-semibold"),
            cls="card-dark p-6 text-center"),
        Div(P("", cls="text-3xl"), H3("WhatsApp", cls="font-bold mt-3"),
            A("Chat now", href=WHATSAPP_URL, target="_blank", cls="grad-text font-semibold"),
            cls="card-dark p-6 text-center"),
        Div(P("", cls="text-3xl"), H3("Based in", cls="font-bold mt-3"),
            P("Dar es Salaam, TZ — working worldwide", cls="text-gray-400 text-sm mt-1"),
            cls="card-dark p-6 text-center"),
        cls="grid md:grid-cols-3 gap-6 mb-10")

def contact_form():
    return Form(
        Input(name="name",    placeholder="Your name",  required=True, cls="inp mb-4"),
        Input(name="reach",   placeholder="Phone or email",            cls="inp mb-4"),
        Textarea(name="message", rows=5, placeholder="Tell us about your project", cls="inp mb-4"),
        Button("Send Message", cls="grad-btn px-8 py-3 font-medium"),
        Div(id="form-result", cls="mt-4"),
        hx_post="/contact", hx_target="#form-result", hx_swap="innerHTML")

def register(app):
    @app.get("/contact")
    def contact(req):
        return shell(req, "Contact", "/contact",
                     section_title("Say hello", "Contact"), info_cards(),
                     Div(contact_form(), cls="card-dark p-8 max-w-2xl"))

    @app.post("/contact")
    def contact_submit(name: str, reach: str = "", message: str = ""):
        return Div(P(f" Thanks {name}! We'll reach you at {reach or 'your contact'} shortly.",
                     cls="text-sm text-green-400"))