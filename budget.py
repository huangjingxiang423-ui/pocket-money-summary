"""读取 CSV，并汇总收入、支出和结余。"""

import csv
from decimal import Decimal
from pathlib import Path


def main():
    income = Decimal("0")
    expenses = Decimal("0")
    records_path = Path(__file__).with_name("transactions.csv")

    with records_path.open(encoding="utf-8-sig", newline="") as records:
        for row in csv.DictReader(records):
            amount = Decimal(row["amount"])
            if amount >= 0:
                income += amount
            else:
                expenses -= amount

    print(f"收入：{income:.2f} 元")
    print(f"支出：{expenses:.2f} 元")
    print(f"结余：{income - expenses:.2f} 元")


if __name__ == "__main__":
    main()
