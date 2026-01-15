from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os

from swim_calculator import parse_line, calculate

app = FastAPI()


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount(
    "/static",
    StaticFiles(directory=os.path.join(BASE_DIR, "static")),
    name="static"
)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/calc", response_class=HTMLResponse)
def calc(
    request: Request,
    weight: float = Form(...),
    bmr: int = Form(...),
    menu: str = Form(...)
):
    menu_lines = [line for line in menu.splitlines() if line.strip()]

    parsed = [parse_line(l) for l in menu_lines]
    dist, swim_cal = calculate(parsed, weight)
    total = bmr + 450 + swim_cal

    return templates.TemplateResponse(
        "result.html",
        {
            "request": request,
            "distance": dist,
            "swim_cal": round(swim_cal),
            "total": round(total)
        }
    )
