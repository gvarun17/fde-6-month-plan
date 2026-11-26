import os
import sqlite3
from fastapi import Depends, FastAPI, Header, HTTPException, Query
from pydantic import BaseModel, Field

DB_PATH = os.environ.get("DB_PATH", os.path.expanduser("~/fde/repo/data/shop.db"))
API_KEY = os.environ.get("API_KEY", "dev-key-change-me")

app = FastAPI(title="Brightline Orders API", version="0.1.0")


def get_db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    try:
        yield con
    finally:
        con.close()


def require_key(x_api_key: str | None = Header(default=None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="invalid or missing API key")


class OrderOut(BaseModel):
    order_id: int
    order_date: str
    ship_date: str
    customer_id: int
    ship_mode: str
    status: str
    total: float


class TicketIn(BaseModel):
    order_id: int = Field(gt=0)
    subject: str = Field(min_length=3, max_length=120)
    priority: str = Field(pattern="^P[123]$")


@app.get("/health")
def health():
    return {"status": "ok"}


ORDER_SQL = """
SELECT o.*, ROUND(COALESCE(SUM(p.unit_price * oi.quantity * (1 - oi.discount)), 0), 2) AS total
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN products p ON p.product_id = oi.product_id
WHERE o.order_id = ?
GROUP BY o.order_id
"""


@app.get("/orders/{order_id}", response_model=OrderOut, dependencies=[Depends(require_key)])
def get_order(order_id: int, db: sqlite3.Connection = Depends(get_db)):
    row = db.execute(ORDER_SQL, (order_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="order not found")
    return dict(row)


@app.get("/customers/{customer_id}/orders", dependencies=[Depends(require_key)])
def customer_orders(customer_id: int, status: str | None = None,
                    limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                    db: sqlite3.Connection = Depends(get_db)):
    sql, args = "SELECT * FROM orders WHERE customer_id = ?", [customer_id]
    if status:
        sql += " AND status = ?"
        args.append(status)
    sql += " ORDER BY order_date DESC, order_id LIMIT ? OFFSET ?"
    rows = db.execute(sql, [*args, limit, offset]).fetchall()
    return {"customer_id": customer_id, "count": len(rows), "items": [dict(r) for r in rows]}


TICKETS: list[dict] = []


@app.post("/tickets", status_code=201, dependencies=[Depends(require_key)])
def create_ticket(t: TicketIn):
    ticket = {"id": len(TICKETS) + 1, **t.model_dump()}
    TICKETS.append(ticket)
    return ticket
