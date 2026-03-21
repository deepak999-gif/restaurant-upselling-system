from collections import Counter

from menu_data import FREEBIES, MENU_ITEMS, MENU_LOOKUP


def basket_summary(selected_names):
    selected = [MENU_LOOKUP[name] for name in selected_names if name in MENU_LOOKUP]
    sections = sorted({item["section"] for item in selected})
    roles = {item["role"] for item in selected}
    cuisines = {item["cuisine"] for item in selected}
    tag_counter = Counter(tag for item in selected for tag in item["tags"])
    total = sum(item["price"] for item in selected)
    return {
        "items": selected,
        "roles": roles,
        "sections": sections,
        "cuisines": cuisines,
        "tags": tag_counter,
        "total": total,
    }


def choose_freebie(candidate, basket, expected_profit):
    best_freebie = None
    best_score = -1
    profit_guardrail = max(18, expected_profit * 0.26)

    for freebie in FREEBIES:
        if freebie["est_cost"] > profit_guardrail:
            continue

        score = freebie["perceived_value"]
        if candidate["role"] in freebie["fit_roles"]:
            score += 18
        if basket["roles"] & freebie["fit_roles"]:
            score += 10
        if candidate["cuisine"] in freebie["fit_cuisines"]:
            score += 16
        if basket["cuisines"] & freebie["fit_cuisines"]:
            score += 8

        if score > best_score:
            best_score = score
            best_freebie = freebie

    return best_freebie


def candidate_reason(candidate, basket):
    roles = basket["roles"]
    cuisines = basket["cuisines"]

    if candidate["role"] == "bread" and "main_curry" in roles and "bread" not in roles:
        return "Fresh bread makes curry orders feel complete and is easy for guests to accept."
    if candidate["role"] == "main_curry" and "bread" in roles and "main_curry" not in roles:
        return "A curry turns the current selection into a fuller meal."
    if candidate["role"] == "starter" and not roles & {"starter", "platter"}:
        return "A starter adds excitement and gives the table something tasty to begin with."
    if candidate["role"] == "soup" and "soup" not in roles and "thali" not in roles:
        return "Soup is a light comfort add-on that fits naturally before the meal."
    if candidate["role"] == "rice_noodles" and not roles & {"rice_noodles", "thali"}:
        return "This adds a satisfying extra dish without changing the meal style too much."
    if candidate["role"] == "south_indian_side" and "south_indian_main" in roles:
        return "This pairs naturally with South Indian dishes and adds variety to the plate."
    if candidate["cuisine"] in cuisines:
        return "This recommendation matches the flavor profile of the chosen dishes."
    return "This is a strong match for the current order."


def strategy_tag(candidate, basket):
    if candidate["role"] == "bread":
        return "Perfect with curry"
    if candidate["role"] == "starter":
        return "Great to start with"
    if candidate["role"] == "soup":
        return "Comfort add-on"
    if candidate["role"] == "south_indian_side":
        return "Pairs with your order"
    if candidate["role"] == "main_curry" and "bread" in basket["roles"]:
        return "Completes the meal"
    if candidate["role"] == "rice_noodles":
        return "More to enjoy"
    return "Recommended for you"


def score_candidate(candidate, basket):
    selected_names = {item["item"] for item in basket["items"]}
    if candidate["item"] in selected_names:
        return None

    roles = basket["roles"]
    total = basket["total"]
    score = 0

    if candidate["role"] == "bread" and "main_curry" in roles and "bread" not in roles:
        score += 42
    elif candidate["role"] == "main_curry" and "bread" in roles and "main_curry" not in roles:
        score += 38
    elif candidate["role"] == "starter" and not roles & {"starter", "platter"}:
        score += 30
    elif candidate["role"] == "soup" and "soup" not in roles and "thali" not in roles:
        score += 27
    elif candidate["role"] == "rice_noodles" and not roles & {"rice_noodles", "thali"}:
        score += 25
    elif candidate["role"] == "south_indian_side" and "south_indian_main" in roles:
        score += 24
    elif candidate["role"] == "platter" and len(basket["items"]) >= 2:
        score += 16

    if candidate["cuisine"] in basket["cuisines"]:
        score += 12

    if candidate["price"] <= max(120, total * 0.55):
        score += 10
    elif candidate["price"] <= total * 0.75:
        score += 4
    else:
        score -= 6

    expected_profit = round(candidate["price"] * (1 - candidate["cost_ratio"]), 2)
    freebie = choose_freebie(candidate, basket, expected_profit)
    if not freebie:
        return None

    profit_after_free = round(expected_profit - freebie["est_cost"], 2)
    if profit_after_free < 25:
        return None

    score += min(int(profit_after_free // 6), 22)
    if candidate["role"] == "bread":
        score += 8
    if candidate["role"] == "soup":
        score += 6
    if candidate["role"] == "thali":
        score -= 10

    return {
        "score": score,
        "addon": candidate["item"],
        "addon_price": candidate["price"],
        "free_item": freebie["name"],
        "free_item_est_cost": freebie["est_cost"],
        "estimated_profit_after_free": profit_after_free,
        "gross_margin_value": expected_profit,
        "reason": candidate_reason(candidate, basket),
        "strategy_tag": strategy_tag(candidate, basket),
    }


def build_recommendations(selected_names, limit=3):
    basket = basket_summary(selected_names)
    if not basket["items"]:
        return {
            "basket": {
                "selected_count": 0,
                "selected_total": 0,
                "sections": [],
                "cuisines": [],
            },
            "recommendations": [],
        }

    scored = []
    for candidate in MENU_ITEMS:
        result = score_candidate(candidate, basket)
        if result:
            scored.append(result)

    scored.sort(
        key=lambda item: (
            item["score"],
            item["estimated_profit_after_free"],
            -item["addon_price"],
        ),
        reverse=True,
    )

    return {
        "basket": {
            "selected_count": len(basket["items"]),
            "selected_total": basket["total"],
            "sections": basket["sections"],
            "cuisines": sorted(basket["cuisines"]),
        },
        "recommendations": scored[:limit],
    }
