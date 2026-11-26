import argparse, logging
from brightline.data import load_orders

log = logging.getLogger("brightline")

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Brightline order tools")
    p.add_argument("--status", help="filter by status")
    p.add_argument("--year", type=int)
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.WARNING,
                        format="%(asctime)s %(levelname)s %(message)s")
    orders = load_orders()
    log.info("loaded %d orders", len(orders))
    if a.status:
        orders = [o for o in orders if o.status == a.status]
    if a.year:
        orders = [o for o in orders if o.order_date.year == a.year]
    print(len(orders))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
