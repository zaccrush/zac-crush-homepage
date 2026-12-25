"""Comments, suggestions and reactions for Where is Zac today: the band on the homepage and the archive at /where-is-zac/.

Zac asked for it on December 25, 2026: "put a way people can make comments and suggestions and stuff, make it easy and user friendly".
No account, no email, and the name is optional. What people write waits for Zac's yes on his private page (netlify/functions/say-desk.mjs); taps on the three reactions count at once.
The script is templates/say.js, the server side is netlify/lib/say.mjs.
"""
from shell import HERE, e_
REACTS = [("respect", "👊", "Respect"), ("haha", "😂", "Haha"), ("take", "🛵", "Take me with you")]
def reacts(day, label="How was it?"):
    b = "".join(f'<button type="button" data-tap="{k}" aria-pressed="false"><span aria-hidden="true">{i}</span>{e_(t)}<b></b></button>' for k, i, t in REACTS)
    return f'<div class="taps3" role="group" aria-label="{e_(label)}" data-on="{day}">{b}</div>'
STARTS = [("Go to ", "Go to…"), ("Interview ", "Interview…"), ("Roll with ", "Roll with…"), ("Eat ", "Eat…")]
def form(newest, where):
    starts = "".join(f'<button type="button" data-start="{a}">{b}</button>' for a, b in STARTS)
    return f'''<form class="sayit" novalidate data-day="{newest}" data-where="{e_(where)}">
          <fieldset><legend class="sr-only">What is it?</legend><label><input type="radio" name="kind" value="comment" checked>A comment</label><label><input type="radio" name="kind" value="idea">A suggestion</label></fieldset>
          <p class="onday" hidden></p>
          <div class="starts" hidden>{starts}</div>
          <div><label for="say-text">Your comment</label><textarea id="say-text" name="text" rows="3" maxlength="500" placeholder="Say anything. I read them all."></textarea></div>
          <div><label for="say-name">Your name <span>(only if you want)</span></label><input id="say-name" name="name" type="text" maxlength="30" autocomplete="given-name"></div>
          <div class="sr-only" aria-hidden="true"><label>Website<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
          <p class="oops" role="alert" hidden></p>
          <button class="btn primary" type="submit">Send it to Zac</button>
          <p class="fine">No account and no email. I read each one first, and then it goes up.</p>
        </form>
        <div class="sent" tabindex="-1" hidden><h3>Got it. Thank you.</h3><blockquote></blockquote><p>I’ll read it, and then it goes up here for everyone.</p><button class="btn" type="button" data-more>Say something else</button></div>'''
def sheet(newest, where):
    """The same box in a pop-up, for the homepage."""
    return f'''    <dialog class="saybox t-blue" aria-labelledby="h-saybox">
      <form method="dialog"><h2 id="h-saybox">Talk to me</h2><button class="btn" type="submit">Close</button></form>
        {form(newest, where)}
    </dialog>'''
def wall(newest, where):
    """The box and everything Zac has said yes to, on the archive page."""
    return f'''    <section class="saywall t-blue" id="say" aria-labelledby="h-say">
      <div class="wrap">
        <div class="askbox">
        <h2 id="h-say">Talk to me</h2>
        <p class="lede">Tell me what you think, or tell me where to go next. A good one could be the next video.</p>
        {form(newest, where)}
        </div>
        <div class="said-all">
          <div class="todo" hidden><h3>What you want me to do</h3><ol></ol></div>
          <div class="heard" hidden><h3>What people say</h3><ol></ol><button class="btn" type="button" data-all hidden>Show all of them</button></div>
          <div class="nobody"><p><b>Nobody’s been first yet.</b> That could be you.</p></div>
        </div>
      </div>
    </section>'''
JS = (HERE / "templates/say.js").read_text().rstrip()
