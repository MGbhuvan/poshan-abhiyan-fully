from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from app.errors import register_exception_handlers
from app.routers.students import router as students_router
from app.routers.children import router as children_router
from app.routers.pregnant_women import router as pregnant_women_router
from app.routers.attendance import router as attendance_router
from app.routers.ration_stocks import router as ration_stocks_router
from app.schema import init_schema

app = FastAPI(title="Poshan Abhiyan Backend (Python)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)


@app.on_event("startup")
def on_startup():
    init_schema()


@app.get("/api/health")
def health():
    return {"ok": True}


app.include_router(students_router, prefix="/api")
app.include_router(children_router, prefix="/api")
app.include_router(pregnant_women_router, prefix="/api")
app.include_router(attendance_router, prefix="/api")
app.include_router(ration_stocks_router, prefix="/api")


@app.get("/")
def root():
    return RedirectResponse(url="/intro.html")


frontend_dir = Path(__file__).resolve().parents[2] / "frontend"
app.mount("/", StaticFiles(directory=str(frontend_dir), html=True), name="frontend")
