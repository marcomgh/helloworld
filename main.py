from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    html = """
    <html>
        <head>
            <title>Hello Render</title>
        </head>
        <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1>Hello World!</h1>
            <form action="/clicked" method="post">
                <button type="submit" style="padding: 10px 20px; font-size: 18px;">
                    Cliccami
                </button>
            </form>
        </body>
    </html>
    """
    return HTMLResponse(content=html)

@app.post("/clicked", response_class=HTMLResponse)
async def clicked():
    return """
    <html>
        <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1>Hai cliccato il pulsante!</h1>
            <a href="/">Torna indietro</a>
        </body>
    </html>
    """
