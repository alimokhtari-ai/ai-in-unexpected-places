"""One distinction for a kitchen assistant: unknown inventory versus empty inventory."""
import json


def check(stock, recipe):
    """Treat ingredients as exact labels. A shopping list is never evidence of stock."""
    def labels(data):
        if not isinstance(data, list) or not all(isinstance(s, str) and s.strip() for s in data):
            raise ValueError("Use a list of non-empty ingredient names.")
        return list(dict.fromkeys(name.strip() for name in data))

    needs = labels(recipe)
    if not needs:
        raise ValueError("Name at least one required ingredient.")
    if stock is None:
        return {"decision": "ask", "on_hand": None, "to_buy": None}
    have = set(labels(stock))
    missing = [item for item in needs if item not in have]
    return {"decision": "shop" if missing else "ready",
            "on_hand": [item for item in needs if item in have], "to_buy": missing}


if __name__ == "__main__":
    for items in (None, [], ["لیمو"], ["لیمو", "آب"]):
        print(json.dumps({"input": items, **check(items, ["لیمو", "آب"])}, ensure_ascii=False))
