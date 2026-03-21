from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel
import io
import os
import qrcode
import socket
import uuid

from database import (
    DEFAULT_RESTAURANT_ID,
    analytics_summary,
    create_or_update_order,
    init_db,
    list_orders,
    list_recommendation_events,
    list_restaurants,
    log_recommendation_shown,
    owner_accounts_for_restaurant,
    set_recommendation_acceptance,
)
from menu_data import MENU_ITEMS
from recommendation import build_recommendations

app = FastAPI()

# Allow React frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev, later restrict to your domain
    allow_methods=["*"],
    allow_headers=["*"],
)

class Order(BaseModel):
    items: list[str]


class RecommendationRequest(BaseModel):
    items: list[str]
    order_id: str | None = None
    table_session_id: str | None = None
    restaurant_id: str | None = None


class OfferDecision(BaseModel):
    event_id: str
    accepted: bool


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


@app.on_event("startup")
def startup_event():
    init_db()


@app.get("/")
def health_check():
    return {"status": "ok"}

@app.get("/menu")
def get_menu():
    return MENU_ITEMS

@app.post("/recommend")
def recommend(order: RecommendationRequest):
    restaurant_id = order.restaurant_id or DEFAULT_RESTAURANT_ID
    table_session_id = order.table_session_id or str(uuid.uuid4())
    order_id = create_or_update_order(order.items, table_session_id, restaurant_id, order.order_id)
    result = build_recommendations(order.items)

    event_id = None
    if result["recommendations"]:
        event_id = log_recommendation_shown(
            order_id,
            restaurant_id,
            table_session_id,
            order.items,
            result["recommendations"][0],
        )

    return {
        **result,
        "order_id": order_id,
        "restaurant_id": restaurant_id,
        "table_session_id": table_session_id,
        "recommendation_event_id": event_id,
    }

@app.post("/free")
def free_item(order: Order):
    recommendations = build_recommendations(order.items, limit=1)["recommendations"]
    if not recommendations:
        return {"free": None}
    return {"free": recommendations[0]["free_item"]}


@app.post("/offer/decision")
def offer_decision(decision: OfferDecision):
    set_recommendation_acceptance(decision.event_id, decision.accepted)
    return {"status": "saved", "accepted": decision.accepted}


@app.get("/analytics")
def analytics(restaurant_id: str | None = None):
    return analytics_summary(restaurant_id)


@app.get("/analytics/orders")
def analytics_orders(restaurant_id: str | None = None):
    return {"orders": list_orders(restaurant_id)}


@app.get("/analytics/events")
def analytics_events(restaurant_id: str | None = None):
    return {"events": list_recommendation_events(restaurant_id)}


@app.get("/admin/restaurants")
def admin_restaurants():
    return {"restaurants": list_restaurants()}


@app.get("/admin/owners")
def admin_owners(restaurant_id: str | None = None):
    return {"owners": owner_accounts_for_restaurant(restaurant_id)}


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
