"""How to pay Zac: the one list behind /pay/ (Zac asked, Dec 27, 2026: "add all my payment links. I have Wise, Zelle, Cash App, and Venmo").

Only links and handles he sent himself go in here. Never a bank account or routing number: this repo is public.
A method without a `link` or a `handle` stays off the page until he sends it. After changing a link, run `python3 _build/paycodes.py` to draw its code again, then build.
`where` says who can use it, in a few words. Keep it to what is certain.
"""
METHODS = [
    dict(key="wise", name="Wise", where="For anyone with a Wise account, in most countries", link="https://wise.com/pay/me/zacharyadamc10", handle="zacharyadamc10", say="Pay with Wise"),
    dict(key="cash-app", name="Cash App", where="From the United States", link="https://cash.app/$zcrush1313", handle="$zcrush1313", say="Pay with Cash App"),
    dict(key="venmo", name="Venmo", where="From the United States", link=None, handle=None, say="Pay with Venmo"),
    dict(key="zelle", name="Zelle", where="From a US bank account", link=None, handle=None, say=None),   # Zelle has no link: `handle` is the email or phone it is registered to
]
LIVE = [m for m in METHODS if m["link"] or m["handle"]]
