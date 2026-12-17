from pagelib import *
import math
f1 = fig("t5a", 276, "The study. Nine skilled street dancers and nine people without dance training bent their knees to a beat from 60 to 220 beats a minute, trying to be down on the beat, then up on the beat.", "THE EXPERIMENT: TWO BOUNCES, ONE CLICK, GETTING FASTER",
 [box(40,50,170,150,TINT,PRI)] + [ln("M100 178 L112 84 H138 L150 178 Z",INK,2.4,fill="#FFFFFF"), ln("M125 170 L150 92",CLAY,3), f'<circle cx="144" cy="111" r="7" fill="{CLAY}" stroke="{CLAYI}"/>'] + [ln("M222 124 H262",INK,2.4,arrow=True), D("down",282,44,1), D("tall",400,44,1), box(560,52,284,66,TINT,PRI), box(560,134,284,66,CLAYT,CLAY)],
 [T("S",125,220,"60 to 220 clicks a minute","middle"), T("A",342,220,"down on the click","middle"), T("B",460,220,"up on the click","middle"), T("L",576,78,"9 skilled street dancers"), T("S",576,98,"years of practice"), T("L",576,160,"9 people without dance training"), T("S",576,180,"same task, same clicks")],
 "Miura, Kudo and Nakazawa, Neuroscience Letters, 2013. Eighteen people is a small study.", "a street dance basic, taken into a laboratory")
X=lambda b:150+(b-60)*4.1
f2 = fig("t5b", 270, "Where the up bounce gives way, on average: about 126 beats a minute for non-dancers and 168 for street dancers. Boom bap at 85 to 95 sits well below both.", "WHERE THE UP BOUNCE GAVE WAY",
 [box(X(60),62,X(126)-X(60),40,PRI,DEEP,6), box(X(126),62,X(220)-X(126),40,"#FFFFFF",SOFT,6,dash=True), box(X(60),126,X(168)-X(60),40,CLAY,CLAYI,6), box(X(168),126,X(220)-X(168),40,"#FFFFFF",SOFT,6,dash=True), box(X(85),184,X(95)-X(85),16,SOFT,DEEP,3), ln(f"M{X(60)} 208 H{X(220)}",INK,2)],
 [T("L",40,88,"Non-dancers"), T("L",40,152,"Street dancers"), T("W",X(64),88,"up holds"), T("W",X(64),152,"up holds"), T("A",X(129),88,"slides to down after about 126"), T("B",X(171),152,"after about 168"), T("S",X(98),197,"boom bap")] + [T("S",X(b),226,str(b),"middle") for b in (60,100,140,180,220)],
 "Averages, converted from 2.1 and 2.8 beats a second. Tempo in beats a minute along the bottom.", "the dancers' limit sat about 40 beats a minute higher, and they still had one")
def land(x0,w,r,base,A):
    V=lambda p:-(math.cos(p)+r*math.cos(2*p)); lo,hi=min(V(-math.pi/2+2*math.pi*k/200) for k in range(201)),max(V(-math.pi/2+2*math.pi*k/200) for k in range(201))
    y=lambda p:base-A*(V(p)-lo)/(hi-lo); xs=lambda p:x0+w*(p+math.pi/2)/(2*math.pi)
    return "M"+" L".join(f"{xs(-math.pi/2+2*math.pi*k/90):.1f} {y(-math.pi/2+2*math.pi*k/90):.1f}" for k in range(91)), xs, y
pa,xa,ya=land(50,370,.6,196,110); pb,xb,yb=land(460,370,.16,196,110)
ball=lambda x,y,c,e:f'<circle cx="{x:.1f}" cy="{y-13:.1f}" r="12" fill="{c}" stroke="{e}"/>'
f3 = fig("t5c", 290, "Two landscapes. At a slow tempo there are two valleys, down and up, and a ball can rest in either. At a fast tempo the up valley has gone and the ball rolls to down.", "WHY IT SLIDES: ONE VALLEY DISAPPEARS",
 [ln(pa,PRI,3.6), ln(pb,PRI,3.6), ball(xa(0),ya(0),PRI,DEEP), ball(xa(math.pi),ya(math.pi),CLAY,CLAYI), ball(xb(math.pi*.97),yb(math.pi*.97),CLAYT,CLAY), ball(xb(0),yb(0),CLAY,CLAYI), ln(f"M{xb(math.pi)-28:.0f} {yb(math.pi)-14:.0f} C{xb(2.2):.0f} {yb(2.2)-30:.0f} {xb(1.4):.0f} {yb(1.4)-40:.0f} {xb(.5):.0f} {yb(.5)-28:.0f}",CLAY,2.4,arrow=True)],
 [T("L",50,60,"Slow: two places to rest"), T("L",460,60,"Fast: only one left"), T("A",xa(0),224,"down","middle"), T("B",xa(math.pi),224,"up","middle"), T("A",xb(0),224,"down","middle"), T("B",xb(math.pi),224,"up has gone","middle"), T("S",50,250,"Nobody decides to switch. The ball has nowhere else to sit.")],
 "The Haken-Kelso-Bunz picture of coordination, also used for tapping two fingers. Drawn from its equation.", "that is why trying harder only helps up to a point")
st=[(80,1),(100,1),(120,1),(140,1),(160,0),(180,0),(200,0),(180,0),(160,0),(140,0),(120,0),(100,0),(80,0)]
f4 = fig("t5d", 290, "The DJ speeds up from 80 to 200 and back to 80. The new dancer's up bounce breaks at 160 and does not come back on the way down.", "SPEED UP, SLOW DOWN: THE UP BOUNCE DOES NOT COME BACK BY ITSELF",
 [box(44+62*i,206-(b-60)*.95,54,(b-60)*.95,(CLAYT,PRI)[u],(CLAY,DEEP)[u],5) for i,(b,u) in enumerate(st)] + [ln("M36 208 H852",INK,2)],
 [T("W" if u and b>80 else "L",71+62*i,(224 if b==80 else 200),str(b),"middle") for i,(b,u) in enumerate(st)] + [T("A" if u else "B",71+62*i,206-(b-60)*.95-7,("down","up")[u],"middle") for i,(b,u) in enumerate(st)] + [T("S",44,248,"The order matters: at 140 going up the bounce holds, at 140 coming down it is already lost.")],
 "Computed by the lab below for its new dancer. The study saw the same one-way stickiness in real people.", "if you lose it, stop, breathe and choose up again")
bench='''
  <section class="section" id="bench">
    <div class="section-kicker">
      <span class="klabel">The lab</span>
      <h2>Put a bounce on the beat, or off it</h2>
    </div>
    <p class="lede">Choose a rung, press Play and watch the knees. Tall bars are beats where the dancer was up, short bars are beats where they were down, and a dashed bar is a beat that went against the plan. Then change the tempo, the direction and the practice for yourself.</p>
    <div id="hh-bench"><p class="hh-note">The lab needs JavaScript to run.</p></div>
  </section>
'''
page(5, 'The <span class="accent">groove lab</span>',
 "An interactive hip-hop dance lab: shift a bounce between down on the beat and up on the beat, change the tempo and swing, and find the speed where the up bounce slides to down, based on a 2013 study of street dancers.",
 "Shift a bounce on or off the beat, speed it up, and find the tempo where your body changes its mind.",
 "Shift a bounce on or off the beat, and find the tempo where the body changes its mind.",
 "In session 3 you met two bounces, down and up. At a walking tempo they feel like equal choices. Speed the music up and one of them stops being a choice. Tonight you see it happen, find out why, and learn what practice changes.",
 "Sound on, if you can", "Study, valleys, lab", "your own limit",
 "Rae (constructed) can do an up bounce at home to a slow track. At a practice night the DJ plays something quick and Rae's bounce turns itself upside down. They assume they have no rhythm. Nine trained street dancers did the same thing in a laboratory, only later.",
 "The sound starts at a moderate level; check your volume first. If you bounce along, warm up for a few minutes, stay within a comfortable knee bend and stop if anything hurts.",
 "A clear picture of what down and up do at any tempo, the reason a bounce can flip, and your own comfortable limit measured with a phone.",
 part(1, "the study", "Two bounces under pressure",
  "In 2013 three researchers asked a question that any dance teacher could have asked. Is going up on the beat really harder than going down, and does practice fix it?", f1,
  card("What they found", 3, ['Both groups could keep <strong>down on the beat</strong>. <strong>Up on the beat</strong> was fine at slow tempos. As the clicks got faster it slid, without anyone intending it, into down. For the people without training this happened at about 2.1 beats a second on average. For the street dancers it was about 2.8.', f2.strip(), 'So street dancers are not people without a limit. They are people who moved it, well past the tempo of most hip-hop.'], open_=True),
  card("What eighteen people can tell you", 2, ['It is a small study, in a laboratory, with clicks and not music. The limits are averages, so yours could be higher or lower. And these were skilled dancers compared with non-dancers at one moment; nobody followed a beginner for years to watch their limit move. Practice is the likely reason for the gap. It is not proven by this alone.'], live=False)) +
 part(2, "why a movement flips", "Two valleys, then one",
  "The same thing happens when you wag two index fingers in opposite directions and speed up: at some point they start moving together. Scientists use one simple picture for both.", f3,
  card("Reading the picture", 3, ['Imagine your bounce is a ball. At a slow tempo the ground has two valleys, one called down and one called up. The ball can rest in either. As the tempo rises, the up valley gets shallower until it is gone. A small wobble is then enough, and the ball rolls into down.', 'In this picture a practised dancer has a deeper up valley. It takes more speed to flatten it, but it can still be flattened.']),
  card("Why does down win?", 2, ['Nobody has a complete answer. Landing with your weight on a sound is a very well-practised thing: you do it with every step you take. In a related study people were steadier when the bend, and not the stretch, met the accented click. Dancers describe it more simply. The beat is heavy, so you go with it.'])) + bench +
 part(3, "getting it back, and using it", "Once it is lost",
  "The lab has a button that makes the DJ speed up and then slow down again. What happens on the way back is the most useful thing here for a real dance floor.", f4,
  card("What to do on the night", 3, ['If your bounce flips, slowing down may not bring it back, because down is comfortable at every speed. Stop for two beats. Listen for the snare. Say "up" out loud and start again.', 'Or let it go down. A clean down bounce at 140 is far better than a fight. Good dancers also halve it: bounce on every second beat and a fast track becomes a slow one.'], open_=True),
  card("What the lab cannot show you", 2, ['The dancer on the screen is a single number following an equation, with the two limits set to the averages from the study. How fast it slides, and the exact beat where it slips, are constructed. Swing changes the sound and nothing else: the study did not test it, so neither does the lab.']),
  real("The floor when the tempo jumps.", "A DJ moves from a 95 to a 125 track. Watch the knees in the room. Some people halve the bounce, some switch to down, a few keep riding up, and one person stops to get a drink. Every one of those is a sensible answer.")) +
 demo("Find your own limit", "You need a metronome app or site, and a phone to film your knees from the side. Rae does it in ten minutes. Work up from an easy speed and stop when the bounce flips or your legs have had enough.", "",
  [("Predict with the lab.", "Load rung 2, then raise the tempo five at a time until a dashed bar appears.", "Rae's lab notes", "New dancer, up: clean at 90, 100, 110, 120, 125\nFirst dashed bar at 130"),
   ("Warm up, then set 80.", "March on the spot, circle your hips, bend and stretch gently. Then start the metronome.", "settings", "80 bpm. Film from the side, knees and hips in frame."),
   ("Sixteen beats up.", "Tall on the click, sink between clicks. Then rest for as long as you like.", "one round", "up up up up  up up up up\nup up up up  up up up up   rest"),
   ("Add ten and repeat.", "90, 100, 110. Stop at the first round where you catch yourself going down on the click.", "Rae's result (constructed)", "80 ok   90 ok   100 ok   110 ok\n120 slipped at beat 9"),
   ("Check on the video.", "Your body may have flipped without telling you. Watch the top of your head against the click.", "video check", "110: flipped at beat 13. Did not notice at the time!"),
   ("Write down yours.", "Then try again in a month.", "your limit", "MY UP BOUNCE HOLDS AT ______ bpm, SLIPS AT ______\nFELT EASY UNTIL ______\nDATE ______   AGAIN ON ______")],
  tip("The number is for you only.", "A limit of 100 does not make you a bad dancer, and most boom bap sits under it. Use it to pick practice tracks: ten beats a minute below the point where you slip is a good place to live for a while.")),
 [("One track, two bounces.", "Choose something near 90. Dance the first verse down and the second verse up."), ("Halve it.", "Find a track above 120 and bounce on every second beat."), ("Run the DJ button twice.", "Once as new, once as practised. Where does each break?"), ("Watch for the flip.", "Film a friend, with permission, as a playlist speeds up. Do they notice?")],
 [("What happened to the up bounce as the clicks got faster?", ["It slid into down without anyone intending it", "It got steadier", "It became twice as high", "It moved between the clicks and stayed there"], 0, "That is the main result. The change was unintended, and it went from up to down."),
  ("What was different about the street dancers?", ["They never slipped", "They could only do down", "They did not need a beat", "They slipped at a higher tempo, about 168 and not 126 beats a minute"], 3, "Their limit was higher on average. They still had one."),
  ("You lose your up bounce in a fast track and the music slows again. What should you expect?", ["It always returns by itself", "It may stay down until you choose up again", "Your bounce will stop", "You will speed up"], 1, "Down is comfortable at every tempo, so the body can stay there. Pause, find the snare and restart.")],
 [(1,"Miura, Kudo and Nakazawa 2013, Neuroscience Letters (abstract)","60 to 220 bpm; up slides to down; the dancers' limit was higher; stickiness on the way back"),(1,"Miura et al. 2016, open access","The averages: 2.8 and 2.1 beats a second"),(1,"Etani et al. 2019 (abstract)","Bending on the accented sound was steadier"),(1,"Haken, Kelso and Bunz 1985","The two-valley equation"),(0,"The lab","Constructed model, checked by a second program on 118 settings"),(1,"NHS, How to warm up","At least six minutes")],
 [("Down","Holds at any tempo. The body's favourite."),("Up","Holds when slow, slides when fast."),("126 and 168","Average limits: non-dancers, street dancers."),("One way","Up slides to down. Choose up to get it back."),("Halve it","Too fast? Bounce every second beat."),("Street dancers","Slip later. They still slip.")],
 "You know the history, the beat, the body, the steps and your own limit. Session 6 takes all of it to a real event: how a cypher works, where to stand, and how to give credit.",
 scripts=f'<script src="../assets/dance-poses.js?v={V}"></script>\n<script src="../assets/dance-rig.js?v={V}"></script>\n<script src="../assets/hh-live.js?v={V}"></script>\n')
