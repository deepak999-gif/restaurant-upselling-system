from collections import Counter


def build_item(name, price, section, role, cuisine, tags, cost_ratio):
    return {
        "item": name,
        "name": name,
        "price": price,
        "category": section,
        "section": section,
        "role": role,
        "cuisine": cuisine,
        "tags": tags,
        "cost_ratio": cost_ratio,
    }


MENU_ITEMS = [
    build_item("Plain Dosa", 165, "South Indian", "south_indian_main", "south_indian", ["dosa", "crispy", "light"], 0.31),
    build_item("Rawa Plain Dosa", 190, "South Indian", "south_indian_main", "south_indian", ["dosa", "rawa", "crispy"], 0.32),
    build_item("Masala Dosa", 200, "South Indian", "south_indian_main", "south_indian", ["dosa", "masala", "potato"], 0.33),
    build_item("Rawa Masala Dosa", 220, "South Indian", "south_indian_main", "south_indian", ["dosa", "rawa", "masala"], 0.33),
    build_item("Butter Masala Dosa", 215, "South Indian", "south_indian_main", "south_indian", ["dosa", "masala", "butter"], 0.35),
    build_item("Rawa Butter Masala Dosa", 230, "South Indian", "south_indian_main", "south_indian", ["dosa", "rawa", "butter"], 0.35),
    build_item("Onion Masala Dosa", 190, "South Indian", "south_indian_main", "south_indian", ["dosa", "onion", "masala"], 0.33),
    build_item("Onion Rawa Masala Dosa", 210, "South Indian", "south_indian_main", "south_indian", ["dosa", "onion", "rawa"], 0.34),
    build_item("Paneer Dosa", 300, "South Indian", "south_indian_main", "south_indian", ["dosa", "paneer", "rich"], 0.43),
    build_item("Rawa Paneer Dosa", 320, "South Indian", "south_indian_main", "south_indian", ["dosa", "paneer", "rawa"], 0.43),
    build_item("Spring Dosa", 340, "South Indian", "south_indian_main", "south_indian", ["dosa", "loaded", "fusion"], 0.40),
    build_item("Makhani Dosa", 350, "South Indian", "south_indian_main", "south_indian", ["dosa", "makhani", "rich"], 0.42),
    build_item("Knight Queen Masala Dosa", 350, "South Indian", "south_indian_main", "south_indian", ["dosa", "signature", "masala"], 0.41),
    build_item("Mysore Plain Dosa", 250, "South Indian", "south_indian_main", "south_indian", ["dosa", "mysore", "spicy"], 0.34),
    build_item("Mysore Masala Dosa", 270, "South Indian", "south_indian_main", "south_indian", ["dosa", "mysore", "masala"], 0.35),
    build_item("Cheese Dosa", 250, "South Indian", "south_indian_main", "south_indian", ["dosa", "cheese", "rich"], 0.41),
    build_item("Hot Garlic Cheese Dosa", 270, "South Indian", "south_indian_main", "south_indian", ["dosa", "garlic", "cheese", "spicy"], 0.42),
    build_item("Cheese Masala Dosa", 280, "South Indian", "south_indian_main", "south_indian", ["dosa", "cheese", "masala"], 0.42),
    build_item("Rawa Cheese Masala Dosa", 300, "South Indian", "south_indian_main", "south_indian", ["dosa", "rawa", "cheese"], 0.42),
    build_item("Plain Uttapam", 230, "South Indian", "south_indian_main", "south_indian", ["uttapam", "soft"], 0.33),
    build_item("Onion Uttapam", 240, "South Indian", "south_indian_main", "south_indian", ["uttapam", "onion"], 0.34),
    build_item("Tomato Uttapam", 240, "South Indian", "south_indian_main", "south_indian", ["uttapam", "tomato"], 0.34),
    build_item("Onion Tomato Uttapam", 250, "South Indian", "south_indian_main", "south_indian", ["uttapam", "onion", "tomato"], 0.35),
    build_item("Mix Veg Uttapam", 260, "South Indian", "south_indian_main", "south_indian", ["uttapam", "veg", "hearty"], 0.36),
    build_item("Paneer Uttapam", 280, "South Indian", "south_indian_main", "south_indian", ["uttapam", "paneer"], 0.42),
    build_item("Cheese Uttapam", 300, "South Indian", "south_indian_main", "south_indian", ["uttapam", "cheese"], 0.42),
    build_item("Plain Idli (2 pcs)", 170, "South Indian", "south_indian_side", "south_indian", ["idli", "light", "comfort"], 0.28),
    build_item("Rawa Idli (2 pcs)", 190, "South Indian", "south_indian_side", "south_indian", ["idli", "rawa", "light"], 0.29),
    build_item("Fried Idli (2 pcs)", 220, "South Indian", "south_indian_side", "south_indian", ["idli", "fried", "crispy"], 0.34),
    build_item("Chilli Idli (2 pcs)", 230, "South Indian", "south_indian_side", "south_indian", ["idli", "spicy", "indo"], 0.35),
    build_item("Plain Vada (2 pcs)", 170, "South Indian", "south_indian_side", "south_indian", ["vada", "crisp"], 0.29),
    build_item("Masala Vada (2 pcs)", 200, "South Indian", "south_indian_side", "south_indian", ["vada", "masala", "crisp"], 0.31),
    build_item("Curd Rice", 230, "South Indian", "south_indian_side", "south_indian", ["rice", "curd", "comfort"], 0.33),
    build_item("Paneer Chilli Dry", 320, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "dry", "spicy"], 0.42),
    build_item("Paneer Chilli Gravy", 330, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "gravy"], 0.44),
    build_item("Paneer Manchurian Dry", 320, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "dry"], 0.42),
    build_item("Paneer Manchurian Gravy", 330, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "gravy"], 0.44),
    build_item("Paneer 65", 330, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "crispy", "spicy"], 0.43),
    build_item("Paneer Lemon Corriander", 350, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "herby"], 0.44),
    build_item("Paneer Shaslik", 350, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "sizzled"], 0.45),
    build_item("Paneer Hot Pan", 350, "Chinese Starter", "starter", "indo_chinese", ["paneer", "starter", "hot"], 0.45),
    build_item("Crispy Chilli Potato Dry", 280, "Chinese Starter", "starter", "indo_chinese", ["potato", "starter", "crispy"], 0.28),
    build_item("Crispy Chilli Potato Gravy", 290, "Chinese Starter", "starter", "indo_chinese", ["potato", "starter", "gravy"], 0.30),
    build_item("Veg Noodles", 240, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "veg"], 0.34),
    build_item("Veg Hakka Noodles", 270, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "hakka"], 0.35),
    build_item("Chilli Garlic Noodles", 240, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "garlic", "spicy"], 0.34),
    build_item("Brunt Garlic Noodles", 270, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "garlic", "smoky"], 0.35),
    build_item("Veg Schezwan Noodles", 270, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "schezwan", "spicy"], 0.36),
    build_item("Veg Hongkong Noodles", 280, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "hongkong"], 0.36),
    build_item("Veg Singapuri Noodles", 280, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "singapuri"], 0.36),
    build_item("Indonesian Green Noodles", 290, "Noodles & Rice", "rice_noodles", "indo_chinese", ["noodles", "green", "herby"], 0.37),
    build_item("Veg Fried Rice", 240, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "fried"], 0.33),
    build_item("Veg Schezwan Fried Rice", 290, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "schezwan", "spicy"], 0.35),
    build_item("Veg Hongkong Rice", 290, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "hongkong"], 0.35),
    build_item("Veg Singapuri Rice", 290, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "singapuri"], 0.35),
    build_item("Mexican Rice", 310, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "mexican", "loaded"], 0.38),
    build_item("Chilli Garlic Fried Rice", 310, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "garlic", "spicy"], 0.36),
    build_item("Mushroom Fried Rice", 290, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "mushroom"], 0.38),
    build_item("Paneer Fried Rice", 270, "Noodles & Rice", "rice_noodles", "indo_chinese", ["rice", "paneer"], 0.40),
    build_item("Tandoori Roti", 30, "Breads", "bread", "indian", ["bread", "tandoor", "plain"], 0.16),
    build_item("Tandoori Butter Roti", 35, "Breads", "bread", "indian", ["bread", "tandoor", "butter"], 0.18),
    build_item("Missi Roti", 70, "Breads", "bread", "indian", ["bread", "roti", "hearty"], 0.20),
    build_item("Laccha Paratha", 70, "Breads", "bread", "indian", ["bread", "paratha", "layered"], 0.22),
    build_item("Pudina Laccha Paratha", 80, "Breads", "bread", "indian", ["bread", "paratha", "mint"], 0.23),
    build_item("Aloo Stuffed Paratha", 100, "Breads", "bread", "indian", ["bread", "paratha", "stuffed"], 0.27),
    build_item("Mix Veg Stuffed Paratha", 100, "Breads", "bread", "indian", ["bread", "paratha", "veg"], 0.27),
    build_item("Paneer Stuffed Paratha", 120, "Breads", "bread", "indian", ["bread", "paratha", "paneer"], 0.34),
    build_item("Aloo Stuffed Kulcha", 105, "Breads", "bread", "indian", ["bread", "kulcha", "stuffed"], 0.27),
    build_item("Paneer Stuffed Kulcha", 120, "Breads", "bread", "indian", ["bread", "kulcha", "paneer"], 0.34),
    build_item("Amritsari Kulcha", 125, "Breads", "bread", "indian", ["bread", "kulcha", "signature"], 0.28),
    build_item("Plain Naan", 60, "Breads", "bread", "indian", ["bread", "naan", "plain"], 0.18),
    build_item("Butter Naan", 65, "Breads", "bread", "indian", ["bread", "naan", "butter"], 0.19),
    build_item("Garlic Naan", 90, "Breads", "bread", "indian", ["bread", "naan", "garlic"], 0.21),
    build_item("Aloo Stuffed Naan", 110, "Breads", "bread", "indian", ["bread", "naan", "stuffed"], 0.28),
    build_item("Mix Stuffed Naan", 110, "Breads", "bread", "indian", ["bread", "naan", "veg"], 0.28),
    build_item("Kashmiri Naan", 150, "Breads", "bread", "indian", ["bread", "naan", "sweet"], 0.32),
    build_item("Cheese Naan", 135, "Breads", "bread", "indian", ["bread", "naan", "cheese"], 0.31),
    build_item("Paneer Stuffed Naan", 120, "Breads", "bread", "indian", ["bread", "naan", "paneer"], 0.33),
    build_item("Bread Basket", 370, "Breads", "bread", "indian", ["bread", "assorted", "sharing"], 0.26),
    build_item("Dal Fry Half", 140, "Indian Main Course", "main_curry", "indian", ["dal", "curry", "half"], 0.28),
    build_item("Dal Fry Full", 225, "Indian Main Course", "main_curry", "indian", ["dal", "curry"], 0.30),
    build_item("Dal Tadka", 250, "Indian Main Course", "main_curry", "indian", ["dal", "tadka"], 0.31),
    build_item("Dal Makhani", 290, "Indian Main Course", "main_curry", "indian", ["dal", "makhani", "rich"], 0.34),
    build_item("Dal Handi", 300, "Indian Main Course", "main_curry", "indian", ["dal", "handi"], 0.33),
    build_item("Dal Bukhara", 310, "Indian Main Course", "main_curry", "indian", ["dal", "signature"], 0.34),
    build_item("Dal Panchmail", 360, "Indian Main Course", "main_curry", "indian", ["dal", "special"], 0.35),
    build_item("Plain Dal Half", 120, "Indian Main Course", "main_curry", "indian", ["dal", "plain", "half"], 0.26),
    build_item("Plain Dal Full", 210, "Indian Main Course", "main_curry", "indian", ["dal", "plain"], 0.28),
    build_item("Mix Veg Half", 170, "Indian Main Course", "main_curry", "indian", ["veg", "curry", "half"], 0.30),
    build_item("Mix Veg Full", 270, "Indian Main Course", "main_curry", "indian", ["veg", "curry"], 0.33),
    build_item("Veg Jaipuri", 260, "Indian Main Course", "main_curry", "indian", ["veg", "jaipuri"], 0.34),
    build_item("Veg Kolhapuri", 260, "Indian Main Course", "main_curry", "indian", ["veg", "spicy"], 0.34),
    build_item("Veg Jalfrezi", 260, "Indian Main Course", "main_curry", "indian", ["veg", "jalfrezi"], 0.34),
    build_item("Aloo Jeera", 240, "Indian Main Course", "main_curry", "indian", ["aloo", "dry"], 0.29),
    build_item("Aloo Gobhi Dry", 250, "Indian Main Course", "main_curry", "indian", ["aloo", "gobhi", "dry"], 0.30),
    build_item("Aloo Gobhi Gravy", 260, "Indian Main Course", "main_curry", "indian", ["aloo", "gobhi", "gravy"], 0.31),
    build_item("Aloo Matar Dry", 240, "Indian Main Course", "main_curry", "indian", ["aloo", "matar", "dry"], 0.29),
    build_item("Aloo Matar Gravy", 250, "Indian Main Course", "main_curry", "indian", ["aloo", "matar", "gravy"], 0.30),
    build_item("Aloo Gobhi Matar Dry", 260, "Indian Main Course", "main_curry", "indian", ["aloo", "gobhi", "matar"], 0.31),
    build_item("Aloo Gobhi Matar Gravy", 270, "Indian Main Course", "main_curry", "indian", ["aloo", "gobhi", "matar", "gravy"], 0.32),
    build_item("Gobhi Matar Dry", 250, "Indian Main Course", "main_curry", "indian", ["gobhi", "matar", "dry"], 0.30),
    build_item("Gobhi Matar Gravy", 260, "Indian Main Course", "main_curry", "indian", ["gobhi", "matar", "gravy"], 0.31),
    build_item("Sev Tamatar", 215, "Indian Main Course", "main_curry", "indian", ["sev", "tamatar"], 0.29),
    build_item("Kashmiri Aloo", 225, "Indian Main Course", "main_curry", "indian", ["aloo", "kashmiri"], 0.30),
    build_item("Navratan Korma", 300, "Indian Main Course", "main_curry", "indian", ["veg", "korma", "rich"], 0.36),
    build_item("Malai Kofta", 330, "Indian Main Course", "main_curry", "indian", ["kofta", "rich"], 0.39),
    build_item("Khumbh Lazeez", 340, "Indian Main Course", "main_curry", "indian", ["mushroom", "rich"], 0.39),
    build_item("Corn Palak Masala", 330, "Indian Main Course", "main_curry", "indian", ["corn", "palak"], 0.37),
    build_item("Palak Paneer", 340, "Indian Main Course", "main_curry", "indian", ["paneer", "palak"], 0.42),
    build_item("Paneer Katakat", 340, "Indian Main Course", "main_curry", "indian", ["paneer", "rich"], 0.42),
    build_item("Paneer Lababdar", 360, "Indian Main Course", "main_curry", "indian", ["paneer", "lababdar"], 0.43),
    build_item("Paneer Makkhanwala", 370, "Indian Main Course", "main_curry", "indian", ["paneer", "butter"], 0.44),
    build_item("Paneer Kadhai", 350, "Indian Main Course", "main_curry", "indian", ["paneer", "kadhai"], 0.42),
    build_item("Paneer Pasanda", 350, "Indian Main Course", "main_curry", "indian", ["paneer", "rich"], 0.43),
    build_item("Punjabi Paneer Masala", 360, "Indian Main Course", "main_curry", "indian", ["paneer", "masala"], 0.43),
    build_item("Paneer Butter Masala", 340, "Indian Main Course", "main_curry", "indian", ["paneer", "butter"], 0.43),
    build_item("Paneer Tikka Masala", 360, "Indian Main Course", "main_curry", "indian", ["paneer", "tikka"], 0.43),
    build_item("Paneer Lucknawi", 360, "Indian Main Course", "main_curry", "indian", ["paneer", "rich"], 0.43),
    build_item("Matar Paneer Half", 220, "Indian Main Course", "main_curry", "indian", ["paneer", "matar", "half"], 0.39),
    build_item("Matar Paneer Full", 320, "Indian Main Course", "main_curry", "indian", ["paneer", "matar"], 0.41),
    build_item("Paneer Do Pyaza", 320, "Indian Main Course", "main_curry", "indian", ["paneer", "onion"], 0.41),
    build_item("Paneer Handi", 360, "Indian Main Course", "main_curry", "indian", ["paneer", "handi"], 0.43),
    build_item("Paneer Bhujiya", 290, "Indian Main Course", "main_curry", "indian", ["paneer", "bhujiya"], 0.39),
    build_item("Shahi Paneer", 360, "Indian Main Course", "main_curry", "indian", ["paneer", "shahi"], 0.43),
    build_item("Paneer Roganjosh", 350, "Indian Main Course", "main_curry", "indian", ["paneer", "roganjosh"], 0.42),
    build_item("Kaju Curry", 390, "Indian Main Course", "main_curry", "indian", ["kaju", "rich"], 0.47),
    build_item("Kaju Korma", 400, "Indian Main Course", "main_curry", "indian", ["kaju", "korma"], 0.48),
    build_item("Soya Chaap Curry", 260, "Indian Main Course", "main_curry", "indian", ["chaap", "curry"], 0.35),
    build_item("Handi Chaap", 350, "Indian Main Course", "main_curry", "indian", ["chaap", "handi"], 0.39),
    build_item("Soya Chaap Masala", 340, "Indian Main Course", "main_curry", "indian", ["chaap", "masala"], 0.38),
    build_item("Methi Malai Chaap", 360, "Indian Main Course", "main_curry", "indian", ["chaap", "malai"], 0.40),
    build_item("Lucknawi Malai Chaap", 380, "Indian Main Course", "main_curry", "indian", ["chaap", "malai"], 0.41),
    build_item("Soya Chaap Patiala", 360, "Indian Main Course", "main_curry", "indian", ["chaap", "patiala"], 0.40),
    build_item("Soya Chaap Roganjosh", 350, "Indian Main Course", "main_curry", "indian", ["chaap", "roganjosh"], 0.39),
    build_item("Chaap Do Pyaza", 350, "Indian Main Course", "main_curry", "indian", ["chaap", "onion"], 0.39),
    build_item("Mushroom Matar", 350, "Indian Main Course", "main_curry", "indian", ["mushroom", "matar"], 0.39),
    build_item("Babycorn Mushroom Matar", 380, "Indian Main Course", "main_curry", "indian", ["babycorn", "mushroom"], 0.40),
    build_item("Mushroom Do Pyaza", 360, "Indian Main Course", "main_curry", "indian", ["mushroom", "onion"], 0.39),
    build_item("Palak Mushroom", 340, "Indian Main Course", "main_curry", "indian", ["palak", "mushroom"], 0.38),
    build_item("Palak Corn Mushroom", 350, "Indian Main Course", "main_curry", "indian", ["palak", "corn", "mushroom"], 0.39),
    build_item("Mushroom Roganjosh", 360, "Indian Main Course", "main_curry", "indian", ["mushroom", "roganjosh"], 0.39),
    build_item("Chinese Platter", 330, "Platters & Sizzler", "platter", "indo_chinese", ["sharing", "platter"], 0.43),
    build_item("Tandoori Platter", 350, "Platters & Sizzler", "platter", "indian", ["sharing", "tandoori"], 0.44),
    build_item("Chef's Special Platter", 400, "Platters & Sizzler", "platter", "indian", ["sharing", "special"], 0.46),
    build_item("Oriental Sizzler", 330, "Platters & Sizzler", "platter", "indo_chinese", ["sizzler", "sharing"], 0.43),
    build_item("Pan Asian Sizzler", 310, "Platters & Sizzler", "platter", "indo_chinese", ["sizzler", "sharing"], 0.42),
    build_item("Tandoori Veg Sizzler", 480, "Platters & Sizzler", "platter", "indian", ["sizzler", "premium"], 0.50),
    build_item("Normal Thali", 210, "Thali", "thali", "indian", ["thali", "meal"], 0.41),
    build_item("Deluxe Thali", 310, "Thali", "thali", "indian", ["thali", "meal", "deluxe"], 0.46),
    build_item("Navras Thali", 350, "Thali", "thali", "indian", ["thali", "meal", "premium"], 0.48),
    build_item("South Indian Thali", 480, "Thali", "thali", "south_indian", ["thali", "meal", "south"], 0.50),
    build_item("Veg Manchow Soup", 150, "Soups", "soup", "indo_chinese", ["soup", "spicy"], 0.24),
    build_item("Hot N Sour Soup", 150, "Soups", "soup", "indo_chinese", ["soup", "tangy"], 0.24),
    build_item("Sweetcorn Soup", 150, "Soups", "soup", "indo_chinese", ["soup", "sweetcorn"], 0.23),
    build_item("Minestrone Soup", 150, "Soups", "soup", "continental", ["soup", "veg"], 0.24),
    build_item("Tamatar Dhaniya Shorba", 160, "Soups", "soup", "indian", ["soup", "tomato"], 0.23),
    build_item("Lemon Corriander Soup", 160, "Soups", "soup", "indo_chinese", ["soup", "herby"], 0.23),
    build_item("Creamy Soup", 170, "Soups", "soup", "continental", ["soup", "creamy"], 0.27),
    build_item("Brunt Garlic Soup", 180, "Soups", "soup", "indo_chinese", ["soup", "garlic"], 0.25),
]

MENU_LOOKUP = {item["item"]: item for item in MENU_ITEMS}

FREEBIES = [
    {"name": "Extra Coconut Chutney", "est_cost": 10, "fit_roles": {"south_indian_main", "south_indian_side"}, "fit_cuisines": {"south_indian"}, "perceived_value": 22},
    {"name": "Mini Sambar Refill", "est_cost": 14, "fit_roles": {"south_indian_main", "south_indian_side", "thali"}, "fit_cuisines": {"south_indian"}, "perceived_value": 24},
    {"name": "Schezwan Dip Cup", "est_cost": 12, "fit_roles": {"starter", "rice_noodles", "soup", "platter"}, "fit_cuisines": {"indo_chinese"}, "perceived_value": 21},
    {"name": "Masala Onion Salad", "est_cost": 16, "fit_roles": {"starter", "main_curry", "bread", "platter"}, "fit_cuisines": {"indian", "indo_chinese"}, "perceived_value": 25},
    {"name": "House Pickle & Mint Chutney", "est_cost": 14, "fit_roles": {"bread", "main_curry", "thali"}, "fit_cuisines": {"indian"}, "perceived_value": 24},
    {"name": "Roasted Papad", "est_cost": 12, "fit_roles": {"main_curry", "thali", "bread"}, "fit_cuisines": {"indian", "south_indian"}, "perceived_value": 20},
    {"name": "Sweet Saunf Bites", "est_cost": 8, "fit_roles": {"thali", "platter", "main_curry", "bread"}, "fit_cuisines": {"indian", "south_indian", "indo_chinese"}, "perceived_value": 15},
]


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
        return "High-margin bread pairing completes curry orders without adding much kitchen cost."
    if candidate["role"] == "main_curry" and "bread" in roles and "main_curry" not in roles:
        return "A curry turns bread selections into a full meal and meaningfully lifts ticket size."
    if candidate["role"] == "starter" and not roles & {"starter", "platter"}:
        return "A starter improves the dining experience and gives the table something to share first."
    if candidate["role"] == "soup" and "soup" not in roles and "thali" not in roles:
        return "Soup is a light add-on with strong perceived value and a healthy margin."
    if candidate["role"] == "rice_noodles" and not roles & {"rice_noodles", "thali"}:
        return "A rice or noodle dish rounds out the meal and pairs well with starters."
    if candidate["role"] == "south_indian_side" and "south_indian_main" in roles:
        return "A South Indian side adds variety while staying consistent with the chosen cuisine."
    if candidate["role"] == "platter" and len(basket["items"]) >= 2:
        return "A sharing platter feels premium for groups and creates a strong upsell opportunity."
    if candidate["cuisine"] in cuisines:
        return "This stays within the same cuisine, so the recommendation feels natural to the customer."
    return "This item offers a good balance of margin, fit, and customer appeal."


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


def strategy_tag(candidate, basket):
    if candidate["role"] == "bread":
        return "High-margin bread upsell"
    if candidate["role"] == "starter":
        return "Experience booster"
    if candidate["role"] == "soup":
        return "Low-cost premium touch"
    if candidate["role"] == "south_indian_side":
        return "Cuisine-matched add-on"
    if candidate["role"] == "main_curry" and "bread" in basket["roles"]:
        return "Meal completion"
    if candidate["role"] == "rice_noodles":
        return "Table-sharing add-on"
    return "Balanced profit pick"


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
