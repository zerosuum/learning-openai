from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.modules.password.service import analyze_password_stats
from app.modules.password.service import analyze
from fastapi.responses import JSONResponse

router = APIRouter(
    prefix="/password",
    tags=["Password Analyzer"]
)

templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def password_form(request: Request):
    return templates.TemplateResponse(
        "password/form.html",
        {"request": request}
    )


@router.post("/analyze", response_class=HTMLResponse)
async def analyze_password(request: Request, password: str = Form(...)):
    result = analyze(password)

    return templates.TemplateResponse(
        "password/result.html",
        {
            "request": request,
            "result": result
        }
    )

@router.post("/analyze/json")
async def analyze_password_json(password: str = Form(...)):
    result = analyze(password)
    return JSONResponse(content=result.model_dump())