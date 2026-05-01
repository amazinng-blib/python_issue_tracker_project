# how to activate virtual environment
# python -m venv .venv
# .\env\Scripts\activate.bat --- cmd
# .\env\Scripts\Activate.ps1 --- powershell
# devsheet.io -- a website to find most python commands -- https://devsheets.io/sheets/fastapi
# create virtual environment -- python -m venv .venv


from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timer_middleware
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.middleware("http")(timer_middleware)  # Register the timer middleware
app.add_middleware(
    CORSMiddleware,
    # Allow all origins (you can specify specific origins if needed)
    allow_origins=["*"],
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
    allow_credentials=True,

)
app.include_router(issues_router)


@app.get("/health")
def health():
    return {"status": "ok"}


# how to generate requirements.txt file
# pip freeze > requirements.txt
# this requirements.txt file will be used to install dependencies in production environment
