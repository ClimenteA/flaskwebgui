from urllib.parse import urlencode

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from flaskwebgui import FlaskUI, close_application

app = FastAPI()

# Mounting default static files
app.mount("/public", StaticFiles(directory="public/"))
templates = Jinja2Templates(directory="templates")

# Demo credentials for the login form
DEMO_EMAIL = "user@example.com"
DEMO_PASSWORD = "password123"


@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "error": request.query_params.get("error"),
            "message": request.query_params.get("message"),
        },
    )


@app.post("/login")
async def login(request: Request):
    form = await request.form()
    email = str(form.get("email", "")).strip()
    password = str(form.get("password", ""))

    if email == DEMO_EMAIL and password == DEMO_PASSWORD:
        query = urlencode({"message": f"Welcome, {email}! You are logged in."})
    else:
        query = urlencode(
            {"error": f"Invalid email or password. Try {DEMO_EMAIL} / {DEMO_PASSWORD}."}
        )

    return RedirectResponse(url=f"/?{query}", status_code=303)


@app.get("/home", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "some_page.html")


@app.get("/close")
async def close_server():
    close_application()


def start_fastapi(**kwargs):
    import uvicorn

    uvicorn.run(**kwargs)


if __name__ == "__main__":
    # Default start fastapi

    FlaskUI(
        app=app,
        server="fastapi",
        width=800,
        height=600,
        app_mode=True,
    ).run()

    # Default start fastapi with custom port

    # FlaskUI(
    #     server="fastapi",
    #     app=app,
    #     port=3000,
    #     width=800,
    #     height=600,
    # ).run()

    # Default start fastapi with custom kwargs

    # FlaskUI(
    #     server="fastapi",
    #     server_kwargs={
    #         "app": app,
    #         "port": 3000,
    #     },
    #     width=800,
    #     height=600,
    # ).run()

    # Custom start fastapi

    # def saybye():
    #     print("on_exit bye")

    # FlaskUI(
    #     server=start_fastapi,
    #     server_kwargs={
    #         "app": "main:app",
    #         "port": 3000,
    #     },
    #     width=800,
    #     height=600,
    #     on_shutdown=saybye,
    # ).run()
