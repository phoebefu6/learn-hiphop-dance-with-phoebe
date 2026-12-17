"""Build index.html from the donor's head/style block + this course's body. Mindmap data via json.dumps."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
donor = (R.parent / "learn-yoga-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</style>") + 8]
U = "https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six illustrated theory sessions on hip-hop dance for complete beginners: the 1973 Bronx party, the beat, bounce and rock, the classic steps and who made them, a groove lab you can play with, and how a cypher works. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Hip-hop Dance with Phoebe">
<meta property="og:description" content="The story, the beat, the body, the steps and the circle. Hip-hop dance explained for people who have never danced it.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Hip-hop Dance with Phoebe">
<meta name="twitter:description" content="The story, the beat, the body, the steps and the circle.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Learn Hip-hop Dance with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}
</head>
'''
from pagelib import D, T, INK, SOFT, TINT, CLAY, DEEP
S = [
 ("01-where-it-came-from.html", "📻", "Session 1 · foundations", "Where it came from", "A back-to-school party in the Bronx, a stretched drum break, two coasts and the dances people still mix up. With names, dates and the arguments.", "#34D399", '<span class="pill amber">▶ Start here</span>', ["The break", "Two coasts", "Party to studio"]),
 ("02-the-beat-and-the-groove.html", "🥁", "Session 2 · foundations", "The beat and the groove", "Find the kick and the snare, count an eight, hear swing, and see why a rhythm that is not too plain and not too busy makes you move.", "#34D399", '<span class="pill">clap on 2 and 4</span>', ["Boom and bap", "One eight", "Straight or swung"]),
 ("03-how-the-body-moves.html", "🦵", "Session 3 · foundations", "How the body moves", "Two kinds of bounce, four directions of rock, isolation, and a body scan that shows you what any dancer is really doing.", "#34D399", '<span class="pill">knees before arms</span>', ["Down and up", "Rock", "Isolation"]),
 ("04-steps-and-key-poses.html", "🕺", "Session 4 · core", "Steps and key poses", "Running Man, Roger Rabbit, Cabbage Patch, Harlem Shake, Dougie and more: how to spot each one, and whose it is.", "#FBBF24", '<span class="pill">drawn, named, credited</span>', ["The runners", "Named by the arms", "Poses from next door"]),
 ("05-the-groove-lab.html", "🎛️", "Session 5 · lab night", "The groove lab", "Play a beat, put a dancer down or up on it, speed it up and find the tempo where the bounce turns itself over.", "#F87171", '<span class="pill amber">★ the lab</span>', ["The 2013 study", "Two valleys", "Getting it back"]),
 ("06-in-the-circle.html", "⭕", "Session 6 · deeper", "In the circle", "How a cypher works, where to stand, how to give credit, how to tell a groove from a routine, and a plan for your first jam.", "#FB923C", '<span class="pill amber">🎟️ your jam plan</span>', ["The ring", "Whose step?", "Being a guest"]),
]
_n = [("toprock",0),("run_a",1),("cabbage2",0),("cheer",1),("dougie",0),("skate",1),("shake",0)]
strip = '<svg viewBox="0 0 980 216" role="img" aria-label="Seven dancers in a row, each in a different key pose: toprock, Running Man, Cabbage Patch, hands up, Dougie, Bart Simpson and Harlem Shake" style="width:100%;display:block">' + "".join(f'<g fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">{D(n,14+138*i,8,1.1,alt=bool(a))}</g><text x="{80+138*i}" y="202" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" fill="{DEEP}">{l}</text>' for i,((n,a),l) in enumerate(zip(_n,["Toprock","Running Man","Cabbage Patch","The ring","Dougie","Bart Simpson","Harlem Shake"]))) + "</svg>"
cards = "\n".join(f'''      <a class="course-card" href="courses/{f}" style="--diff:{c}">
        <span class="cicon">{i}</span>
        <span class="cnum">{n}</span>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="meta">{m}</span>
      </a>''' for f, i, n, t, d, c, m, _ in S)
def step(k): return f'<a class="pstep" href="courses/{S[k-1][0]}">{k}</a>'
arr = '<span class="parr">→</span>'
body = f'''<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Dance</div>
    <h1>Learn <span class="accent">Hip-hop Dance</span> with Phoebe</h1>
    <p class="sub">You have seen the Running Man at a wedding and a spin on a video, and somebody called both of them hip-hop. Six illustrated sessions on the theory of the dance for people who have never danced it: who made it, what dancers hear, what the body is doing, what the steps are called, and how to behave in a circle. The groove comes before the steps.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="8">8</b><span>party steps by name</span></div>
      <div class="stat"><b data-count="2">2</b><span>ways to bounce</span></div>
      <div class="stat"><b data-count="50">50</b><span>years of history</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div style="margin-top:28px;border:1px solid var(--hairline);border-radius:var(--radius);background:var(--indigo-50);padding:18px 18px 10px">{strip}</div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🎧 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· from a Bronx party to your first jam</span></h2>
      <p class="plede">The running case is <strong>Rae, a constructed office worker</strong> with a ticket to a community jam in six weeks and no idea what they will be looking at. Rae and everything Rae writes down are invented for teaching, and every page says so. The history, the people and the studies are real.</p>
      <p class="plede"><strong>Theory, not a dance class.</strong> You will understand hip-hop dance and be able to try the basics. A web page cannot see you, so for technique find a teacher, and go where people dance together.</p>
    </div>
    <div class="course-grid">
{cards}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>foundations</span>
      <span><i style="background:#FBBF24"></i>core</span>
      <span><i style="background:#FB923C"></i>deeper</span>
      <span><i style="background:#F87171"></i>lab night</span>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps means you can tell the story with names in it, clap in the right place, see a bounce, name a step, and stand in a cypher without worrying. Stamps live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same circle.</p>
      <div class="path"><b>🎟️ I am going to a show or a jam soon</b>
        {step(1)}{arr}
        {step(4)}{arr}
        {step(6)}
        <span style="font-size:.82rem;color:var(--muted)">the story, the steps, the manners</span>
      </div>
      <div class="path"><b>🎛️ I want to feel it first</b>
        {step(2)}{arr}
        {step(3)}{arr}
        {step(5)}
        <span style="font-size:.82rem;color:var(--muted)">hear the beat, find the bounce, play in the lab</span>
      </div>
      <div class="path"><b>⭕ The whole circle</b>
        {step(1)}{arr}{step(2)}{arr}{step(3)}{arr}{step(4)}{arr}{step(5)}{arr}{step(6)}
        <span style="font-size:.82rem;color:var(--muted)">from no idea to a plan for your first jam</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is certain and what is argued 🧾</h2>
      <p class="plede">Dance history is passed on by people, so some of it disagrees. Here is how solid each big claim is.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>"Hip-hop was born on 11 August 1973"</td><td><strong>Argued.</strong> The party happened. Whether it was the start of the music or of its legend is debated. Session 1</td></tr>
      <tr><td>"Locking and popping are kinds of breakdancing"</td><td><strong>Wrong.</strong> They grew separately in California, to funk. Session 1</td></tr>
      <tr><td>"Street dancers count in eights"</td><td><strong>Partly.</strong> Counting came in from studio dance in the 1970s. Session 2</td></tr>
      <tr><td>"The more complicated the beat, the more you want to dance"</td><td><strong>Not what a study found.</strong> The middle won. Session 2</td></tr>
      <tr><td>"MC Hammer invented the Running Man"</td><td><strong>Disputed.</strong> Several origins are claimed. Session 4</td></tr>
      <tr><td>"Good dancers can do any bounce at any speed"</td><td><strong>Not supported.</strong> Skilled dancers slipped too, at a higher tempo. Session 5</td></tr>
      <tr><td>"You can copyright a dance step"</td><td><strong>Not in the US.</strong> Longer original choreography is different. Session 6</td></tr>
    </table>
  </section>
  <section class="section">
    <div class="not-this">
      <h3>If you wanted something else 🧭</h3>
      <table class="clean">
        <tr><th>If your question is</th><th>Go here instead</th></tr>
        <tr><td>I want someone to teach me to dance</td><td>a local teacher or studio; ask what "hip-hop" means on their timetable</td></tr>
        <tr><td>I have a ticket to a musical or a jazz show</td><td><a href="https://phoebefu6.github.io/learn-jazz-dance-with-phoebe/">Jazz Dance ↗</a></td></tr>
        <tr><td>How do seven people change places without a crash?</td><td><a href="https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/">K-pop Dance ↗</a></td></tr>
        <tr><td>What is that dance everybody does on a phone?</td><td><a href="https://phoebefu6.github.io/learn-tiktok-dance-with-phoebe/">TikTok Dance ↗</a></td></tr>
        <tr><td>I like the arms, the poses and the disco</td><td><a href="https://phoebefu6.github.io/learn-waacking-with-phoebe/">Waacking ↗</a></td></tr>
        <tr><td>Which steps come from Ghana, Nigeria or South Africa?</td><td><a href="https://phoebefu6.github.io/learn-afro-dance-with-phoebe/">Afro Dance ↗</a></td></tr>
        <tr><td>I have to make a dance for a group</td><td><a href="https://phoebefu6.github.io/learn-choreography-with-phoebe/">Choreography ↗</a></td></tr>
        <tr><td>I want gentle movement at home</td><td><a href="https://phoebefu6.github.io/learn-yoga-with-phoebe/">Yoga at Home ↗</a></td></tr>
        <tr><td>My legs give out before the song does</td><td><a href="https://phoebefu6.github.io/learn-strength-at-home-with-phoebe/">Strength at Home ↗</a></td></tr>
        <tr><td>Which muscle does what, and how do joints move?</td><td><a href="https://phoebefu6.github.io/learn-yoga-theory-with-phoebe/courses/05-functional-anatomy.html">Yoga Theory, session 5 ↗</a></td></tr>
        <tr><td><strong>I want to understand what I am watching.</strong></td><td><strong>you are in the right place</strong></td></tr>
      </table>
    </div>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">The whole path at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-hiphop-dance-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/">K-pop Dance ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-choreography-with-phoebe/">Choreography ↗</a></span>
  </footer>
</main>
'''
labels = ["Where it\ncame from", "The beat and\nthe groove", "How the\nbody moves", "Steps and\nkey poses", "The groove\nlab", "In the\ncircle"]
mm = {"title": "Hip-hop\nDance", "centerColor": "#141E8C", "sessions": [
    {"label": labels[k], "href": "courses/" + s[0], "color": s[5],
     "concepts": [{"label": c, "href": "courses/" + s[0]} for c in s[7]]} for k, s in enumerate(S)]}
tail = f'''<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=1, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
(R / "index.html").write_text(head + body + tail)
print("ok")
