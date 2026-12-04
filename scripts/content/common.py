from urllib.parse import quote_plus
def L(en, tr, ru): return {"en": en, "tr": tr, "ru": ru}
def booking(q): return f"https://www.booking.com/searchresults.html?ss={quote_plus(q)}"
def gyg(q): return f"https://www.getyourguide.com/s/?q={quote_plus(q)}"
