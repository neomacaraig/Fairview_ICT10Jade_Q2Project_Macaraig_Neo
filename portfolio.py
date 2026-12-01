from pyscript import document

cards = [
    ("card-drill2", "sets"),
    ("card-sw1", "sets"),
    ("card-skillstest", "dicts"),
    ("card-creator", "about"),
]

buttons = {
    "all": "btn-all",
    "sets": "btn-sets",
    "dicts": "btn-dicts",
    "about": "btn-about",
}

def filter_cards(event=None, category="all"):
    for card_id, card_category in cards:
        card = document.getElementById(card_id)
        if card:
            show = category == "all" or card_category == category
            card.style.display = "" if show else "none"

    for cat, btn_id in buttons.items():
        btn = document.getElementById(btn_id)
        if btn:
            if cat == category:
                btn.classList.add("active")
            else:
                btn.classList.remove("active")

def show_all(event):
    filter_cards(category="all")

def show_sets(event):
    filter_cards(category="sets")

def show_dicts(event):
    filter_cards(category="dicts")

def show_about(event):
    filter_cards(category="about")