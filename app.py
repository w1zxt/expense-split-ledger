"""Деление общих расходов."""
import argparse
import json
from pathlib import Path



def analyze(data):
    if not data or any(type(v) is not int or v < 0 for v in data.values()):
        raise ValueError("Нужны участники и целые суммы от нуля")
    share, extra = divmod(sum(data.values()), len(data))
    balances = {p: paid-share-int(i < extra) for i, (p, paid) in enumerate(data.items())}
    creditors = [p for p in balances if balances[p] > 0]
    transfers = []
    for payer in balances:
        while balances[payer] < 0:
            recipient = creditors[-1]
            amount = min(-balances[payer], balances[recipient])
            transfers.append({"from": payer, "to": recipient, "amount": amount})
            balances[payer] += amount
            balances[recipient] -= amount
            if balances[recipient] == 0:
                creditors.pop()
    return transfers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Путь к файлу JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = analyze(data)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f"Ошибка входных данных: {exc}\n")
    if isinstance(result, str):
        print(result, end="" if result.endswith("\n") else "\n")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
