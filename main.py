# main.py
from fasthtml.common import *
from starlette.staticfiles import StaticFiles
import home, about_me, portfolio, contact, hire

app = FastHTML()
app.mount("/public", StaticFiles(directory="public"), name="public")

home.register(app)
about_me.register(app)
portfolio.register(app)
contact.register(app)
hire.register(app)

serve()