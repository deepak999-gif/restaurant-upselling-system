from collections import Counter

from menu_data import FREEBIES, MENU_ITEMS, MENU_LOOKUP


FREEBIE_ENHANCEMENTS = {
    "Extra Coconut Chutney": {
        "display_name": "Chef's Coconut Chutney Pairing",
        "appeal": 18,
        "best_with_roles": {"south_indian_main", "south_indian_side"},
        "allowed_price_tiers": {"low", "mid"},
    },
    "Mini Sambar Refill": {
        "display_name": "Unlimited Style Mini Sambar Refill",
        "appeal": 32,
        "best_with_roles": {"south_indian_main", "south_indian_side", "thali"},
        "allowed_price_tiers": {"low", "mid", "high"},
    },
    "Schezwan Dip Cup": {
        "display_name": "Signature Schezwan Dip",
        "appeal": 18,
        "best_with_roles": {"starter", "rice_noodles", "platter"},
        "allowed_price_tiers": {"low", "mid"},
    },
    "Masala Onion Salad": {
        "display_name": "Fresh Masala Onion Salad",
        "appeal": 24,
        "best_with_roles": {"starter", "main_curry", "bread", "platter"},
        "allowed_price_tiers": {"low", "mid"},
    },
    "House Pickle & Mint Chutney": {
        "display_name": "House Pickle with Mint Chutney",
        "appeal": 20,
        "best_with_roles": {"bread", "main_curry", "thali"},
        "allowed_price_tiers": {"low", "mid"},
    },
    "Roasted Papad": {
        "display_name": "Roasted Papad Crunch",
        "appeal": 16,
        "best_with_roles": {"main_curry", "thali", "bread"},
        "allowed_price_tiers": {"low"},
    },
    "Sweet Saunf Bites": {
        "display_name": "After-Meal Sweet Saunf",
        "appeal": 12,
        "best_with_roles": {"thali", "platter", "main_curry", "bread"},
        "allowed_price_tiers": {"low"},
    },
}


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


def price_tier(price):
    if price <= 120:
        return "low"
    if price <= 260:
        return "mid"
    return "high"


def average_selected_price(basket):
    if not basket["items"]:
        return 0
    return basket["total"] / len(basket["items"])


def acceptance_fit(candidate, basket):
    roles = basket["roles"]
    score = 0

    if candidate["role"] == "bread" and "main_curry" in roles and "bread" not in roles:
        score += 44
    elif candidate["role"] == "main_curry" and "bread" in roles and "main_curry" not in roles:
        score += 40
    elif candidate["role"] == "south_indian_side" and "south_indian_main" in roles:
        score += 34
    elif candidate["role"] == "starter" and not roles & {"starter", "platter"}:
        score += 31
    elif candidate["role"] == "soup" and "soup" not in roles and "thali" not in roles:
        score += 27
    elif candidate["role"] == "rice_noodles" and not roles & {"rice_noodles", "thali"}:
        score += 25
    elif candidate["role"] == "platter" and len(basket["items"]) >= 2:
        score += 18

    if candidate["cuisine"] in basket["cuisines"]:
        score += 16

    tags = basket["tags"]
    shared_tags = sum(1 for tag in candidate["tags"] if tags[tag] > 0)
    score += min(shared_tags * 4, 12)

    avg_price = average_selected_price(basket)
    if avg_price:
        relative_price = candidate["price"] / avg_price
        if relative_price <= 0.65:
            score += 18
        elif relative_price <= 0.95:
            score += 14
        elif relative_price <= 1.2:
            score += 7
        else:
            score -= 14

    if candidate["price"] <= max(140, basket["total"] * 0.4):
        score += 12
    elif candidate["price"] <= basket["total"] * 0.6:
        score += 7
    else:
        score -= 10

    if len(basket["items"]) == 1 and candidate["price"] > basket["total"] * 1.1:
        score -= 10

    return score


def freebie_customer_appeal(candidate, basket, freebie):
    enhancement = FREEBIE_ENHANCEMENTS.get(freebie["name"], {})
    addon_tier = price_tier(candidate["price"])
    score = freebie["perceived_value"] + enhancement.get("appeal", 0)

    if candidate["role"] in enhancement.get("best_with_roles", set()):
        score += 14
    if candidate["role"] in freebie["fit_roles"]:
        score += 12
    if basket["roles"] & freebie["fit_roles"]:
        score += 8
    if candidate["cuisine"] in freebie["fit_cuisines"]:
        score += 10

    allowed_tiers = enhancement.get("allowed_price_tiers", {"low", "mid"})
    if addon_tier not in allowed_tiers:
        score -= 22

    if addon_tier == "high" and enhancement.get("appeal", 0) < 26:
        score -= 18

    return score


def choose_freebie(candidate, basket, expected_profit):
    best_freebie = None
    best_score = -1
    profit_guardrail = max(18, expected_profit * 0.3)

    for freebie in FREEBIES:
        if freebie["est_cost"] > profit_guardrail:
            continue

        score = freebie_customer_appeal(candidate, basket, freebie)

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

    expected_profit = round(candidate["price"] * (1 - candidate["cost_ratio"]), 2)
    freebie = choose_freebie(candidate, basket, expected_profit)
    if not freebie:
        return None

    profit_after_free = round(expected_profit - freebie["est_cost"], 2)
    min_profit_floor = 28 if price_tier(candidate["price"]) == "low" else 38
    if profit_after_free < min_profit_floor:
        return None

    acceptance_score = acceptance_fit(candidate, basket)
    freebie_score = freebie_customer_appeal(candidate, basket, freebie)
    profit_score = min(int(profit_after_free // 6), 22)

    if price_tier(candidate["price"]) == "high" and freebie_score < 44:
        return None

    final_score = (acceptance_score * 0.52) + (freebie_score * 0.28) + (profit_score * 0.20)

    return {
        "score": round(final_score, 2),
        "addon": candidate["item"],
        "addon_price": candidate["price"],
        "free_item": FREEBIE_ENHANCEMENTS.get(freebie["name"], {}).get("display_name", freebie["name"]),
        "free_item_est_cost": freebie["est_cost"],
        "estimated_profit_after_free": profit_after_free,
        "gross_margin_value": expected_profit,
        "reason": candidate_reason(candidate, basket),
        "strategy_tag": strategy_tag(candidate, basket),
        "acceptance_score": round(acceptance_score, 2),
        "freebie_score": round(freebie_score, 2),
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
