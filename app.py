from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel
import io
import os
import pandas as pd
import qrcode
import socket

app = FastAPI()

# Allow React frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev, later restrict to your domain
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load menu
menu = pd.read_csv("menu.csv")

# Recommendation dictionaries
recommendations = {
    "Burger": "Cheese Fries",
    "Pizza": "Garlic Bread"
}
free_items = {
    "Cheese Fries": "Coke",
    "Garlic Bread": "Ice Cream"
}

class Order(BaseModel):
    items: list


def get_local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()


def get_frontend_url():
    return os.getenv("FRONTEND_URL") or f"http://{get_local_ip()}:3000"


@app.get("/")
def health_check():
    return {"status": "ok"}

@app.get("/menu")
def get_menu():
    return menu.to_dict(orient="records")

@app.post("/recommend")
def recommend(order: Order):
    rec = next((recommendations[item] for item in order.items if item in recommendations), None)
    return {"recommended": rec}

@app.post("/free")
def free_item(order: Order):
    free = next((free_items[item] for item in order.items if item in free_items), None)
    return {"free": free}


@app.get("/qr-image")
def qr_image(target: str | None = None):
    app_url = target or get_frontend_url()
    qr = qrcode.QRCode(border=2, box_size=10)
    qr.add_data(app_url)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    return StreamingResponse(buffer, media_type="image/png")


@app.get("/qr", response_class=HTMLResponse)
def qr_page(target: str | None = None):
    app_url = target or get_frontend_url()
    return f"""
    <!DOCTYPE html>
    <html lang="en">
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>Scan To Open App</title>
        <style>
          body {{
            margin: 0;
            min-height: 100vh;
            display: grid;
            place-items: center;
            background: linear-gradient(180deg, #f8c892, #ef9d66);
            font-family: Arial, sans-serif;
            color: #4a2613;
          }}
          .card {{
            width: min(92vw, 420px);
            padding: 28px;
            border-radius: 24px;
            background: rgba(255, 248, 240, 0.96);
            box-shadow: 0 24px 60px rgba(104, 54, 20, 0.18);
            text-align: center;
          }}
          img {{
            width: min(78vw, 280px);
            height: auto;
            border-radius: 18px;
            background: white;
            padding: 14px;
          }}
          code {{
            display: block;
            margin-top: 14px;
            padding: 12px;
            border-radius: 12px;
            background: #fff;
            word-break: break-all;
          }}
          p {{
            line-height: 1.6;
          }}
        </style>
      </head>
      <body>
        <main class="card">
          <h1>Scan To Open</h1>
          <p>Use your Android phone camera to scan this QR code and open the restaurant scratch app.</p>
          <img src="/qr-image?target={app_url}" alt="QR code for app" />
          <code>{app_url}</code>
        </main>
      </body>
    </html>
    """
