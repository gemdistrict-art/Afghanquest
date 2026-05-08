from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def read_index():
    return FileResponse("index.html")

@app.get("/privacy", response_class=HTMLResponse)
async def read_privacy():
    return FileResponse("privacy.html")

@app.get("/privacy-en", response_class=HTMLResponse)
async def read_privacy_en():
    return FileResponse("privacy-en.html")

@app.get("/terms", response_class=HTMLResponse)
async def read_terms():
    return FileResponse("terms.html")

@app.get("/terms-en", response_class=HTMLResponse)
async def read_terms_en():
    return FileResponse("terms-en.html")

@app.get("/cookies", response_class=HTMLResponse)
async def read_cookies():
    return FileResponse("cookies.html")

@app.get("/cookies-en", response_class=HTMLResponse)
async def read_cookies_en():
    return FileResponse("cookies-en.html")

# Optional: Serve other static files if they exist (images, etc)
# Since we don't have them in the repo yet, we'll just focus on the main pages.
# If images are added later, we can uncomment this:
# if os.path.exists("static"):
#     app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
