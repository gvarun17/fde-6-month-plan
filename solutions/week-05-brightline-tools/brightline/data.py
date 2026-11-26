import csv
from pathlib import Path
from dataclasses import dataclass
from datetime import date
DATA_DIR = Path.home() / "fde/repo/data"
def read_csv(name, folder=None):
    with open(Path(folder or DATA_DIR)/name, newline="") as f:
        return list(csv.DictReader(f))
@dataclass(frozen=True)
class Order:
    order_id: int
    order_date: date
    customer_id: int
    ship_mode: str
    status: str
    @property
    def is_open(self) -> bool:
        return self.status == "Shipped"
def load_orders() -> list[Order]:
    return [Order(int(r["order_id"]), date.fromisoformat(r["order_date"]), int(r["customer_id"]),
                  r["ship_mode"], r["status"]) for r in read_csv("orders.csv")]
