from pagelib import *
bx=lambda i:70+190*i
f1 = fig("t2a", 262, "One bar of four beats. Kick drum on beats 1 and 3, snare on beats 2 and 4, hi-hats on every half beat. The crowd claps on 2 and 4.", "ONE BAR: BOOM, BAP, BOOM, BAP",
 [box(bx(i),56,178,120,(TINT,CLAYT)[i%2],(PRI,CLAY)[i%2]) for i in range(4)] + [f'<circle cx="{bx(i)+38}" cy="102" r="24" fill="{PRI}" stroke="{DEEP}"/>' for i in (0,2)] + [box(bx(i)+12,84,54,36,CLAY,CLAYI,6) for i in (1,3)] + [ln(f"M{bx(i)+k} 146 V164",MUT,3) for i in range(4) for k in (38,127)],
 [T("V",bx(i)+150,84,str(i+1),"middle") for i in range(4)] + [T("L",bx(i)+76,107,("kick: boom","snare: bap")[i%2]) for i in range(4)] + [T("S",bx(i)+k+8,160,"hat") for i in range(4) for k in (38,127)] + [T("B",bx(i)+38,200,"clap","middle") for i in (1,3)] + [T("S",70,222,"The low drum pulls you down. The sharp one is where a crowd claps.")],
 "A basic pattern. Real records move the kick around; the snare on 2 and 4 is the part to trust.", "find the snare first, then count from it")
pk=["step_l","clap","step_r","clap","step_l","clap","step_r","clap"]
f2 = fig("t2b", 294, "Eight counts under eight dancers. Two bars of four beats make one eight. Step on 1, 3, 5, 7. Clap on 2, 4, 6, 8.", "TWO BARS MAKE ONE EIGHT",
 [D(n,30+103*i,44,.84,alt=i>3) for i,n in enumerate(pk)] + [ln("M36 222 V230 H438 V222",PRI,2), ln("M448 222 V230 H850 V222",CLAY,2)],
 [T("V",81+103*i,205,str(i+1),"middle") for i in range(8)] + [T("A",237,248,"first bar","middle"), T("B",649,248,"second bar","middle")],
 "Step on the odd numbers, clap on the even ones. Dancers count in eights because phrases usually change there.", "one eight is the dancer's sentence")
def grid(y,sw):
    o=[]
    for b in range(4):
        x=150+170*b
        o+= [f'<circle cx="{x}" cy="{y}" r="11" fill="{PRI}" stroke="{DEEP}"/>', f'<circle cx="{x+(113 if sw else 85)}" cy="{y}" r="7" fill="{CLAY if sw else "#FFFFFF"}" stroke="{CLAY}"/>']
    return o
f3 = fig("t2c", 262, "Straight and swung hi-hats. Straight: the in-between note sits exactly halfway between beats. Swung: it arrives later, about two thirds of the way.", "STRAIGHT AND SWUNG: SAME BEAT, LATER IN-BETWEEN",
 [ln("M140 84 H830",SOFT,2), ln("M140 160 H830",SOFT,2)] + grid(84,0) + grid(160,1),
 [T("L",40,88,"Straight"), T("L",40,164,"Swung")] + [T("A",150+170*b,62,str(b+1),"middle") for b in range(4)] + [T("S",235+170*b,62,"and","middle") for b in range(4)] + [T("B",263+170*b,188,"and","middle") for b in range(4)] + [T("S",150,214,"Say it: straight is \"one and two and\". Swung is \"one, and-two, and-two\".")],
 "Two thirds is the textbook swing. Producers use every amount in between.", "the big dots never move; the small ones lean back")
tempi=[(70,"slow"),(90,"boom bap"),(110,"quicker"),(140,"fast")]
f4 = fig("t2d", 286, "Time between beats at four tempos. 70 bpm is 857 milliseconds. 90 is 667. 110 is 545. 140 is 429.", "WHAT A TEMPO MEANS FOR YOUR KNEES",
 [box(210,52+46*i,60000/b*.6,30,(PRI,CLAY)[i==1],(DEEP,CLAYI)[i==1],6) for i,(b,_) in enumerate(tempi)] + [D("down",760,48,1.05)],
 [T("V",40,74+46*i,f"{b} bpm") for i,(b,_) in enumerate(tempi)] + [T("S",122,73+46*i,w) for i,(_,w) in enumerate(tempi)] + [T("W",224,72+46*i,f"{60000/b:.0f} ms from beat to beat") for i,(b,_) in enumerate(tempi)] + [T("A",210,250,"One full eight at 90 bpm lasts 5.3 seconds.")],
 "Arithmetic: 60,000 divided by the tempo. Boom bap is usually described as about 85 to 95 bpm.", "at 140 your knees have under half a second to sink and rise")
f5 = fig("t2e", 286, "An upside-down U. The wish to move is low for plain drum patterns, highest for patterns with middling syncopation, and low again for very busy ones.", "PLAIN, JUST RIGHT, TOO BUSY",
 [ln("M90 214 H700",INK,2,arrow=True), ln("M90 214 V52",INK,2,arrow=True), ln("M120 200 C230 60 270 66 380 66 C490 66 540 60 660 200",PRI,4), f'<circle cx="380" cy="66" r="9" fill="{CLAY}" stroke="{CLAYI}"/>', D("stand",100,112,.5,ground=False), D("cheer",350,108,.62,ground=False), D("stand",628,112,.5,alt=True,ground=False)],
 [T("A",395,236,"how many unexpected accents","middle"), T("A",100,46,"wish to move"), T("B",396,56,"the sweet spot"), T("S",190,204,"nothing to do"), T("S",520,204,"nothing to hold"), T("S",724,120,"50 drum patterns,"), T("S",724,138,"120 bpm, rated online")],
 "Drawn to show the shape the study reports. It is not the plotted data. Witek and colleagues, 2014.", "leave the dancer something to fill in")
page(2, 'The beat and <span class="accent">the groove</span>',
 "How to hear hip-hop as a dancer: kick and snare, finding one, counting in eights, swung and straight hats, tempo in milliseconds, and what research says about which rhythms make people want to move.",
 "Kick, snare, eights and swing: how to hear a hip-hop beat the way a dancer does.",
 "How to hear a hip-hop beat the way a dancer does.",
 "Dancers talk about riding the beat, sitting in the pocket, hitting the snare. It sounds like magic and it is mostly listening. Tonight you find the kick and the snare, count an eight, and learn why some rhythms move you more than others.",
 "Headphones help", "Boom bap, eights, swing", "a clap map",
 "Rae (constructed) claps along to a track at their desk and a colleague laughs: Rae is clapping on 1 and 3. Everyone else in the video claps on 2 and 4. Rae has been hearing the kick as the thing to answer. It is the thing that asks.",
 "Everything here can be done sitting down. Use any hip-hop track you like. No songs are played or quoted on the page.",
 "The kick and snare in any track, the count of eight, the difference between straight and swung, and a clap map of one song you chose yourself.",
 part(1, "the drum pattern", "Boom and bap",
  "The classic New York sound is named after its own drums: boom for the low kick, bap for the snare. Once you can hear those two, you can find your place in almost any track.", f1,
  card("Find the snare, then find one", 3, ['Listen for the sharp, dry crack that keeps coming back. Clap with it. You are now on 2 and 4. The low thump just before your first clap is 1.', 'The place where a phrase starts again, often with a new sound or the first word of a line, is also a 1. If your clap feels as though it is answering the drum, you have it right.'], open_=True),
  card("Why a clap on 1 and 3 feels heavy", 2, ['The kick already marks 1 and 3. Clapping there doubles what the low drum says. Clapping on 2 and 4 puts a second voice in the gap, and the music starts to rock between the two. That back and forth is what the body answers with.'])) +
 part(2, "counting, swing and tempo", "Eights, swing and speed",
  "Three small pieces of music theory do most of the work in a dance class.", f2,
  card("Counting came later", 2, ['Street dancers did not traditionally count. They listened, and copied each other. Counts of eight came in from studio dance: Toni Basil, who had trained in ballet, taught The Lockers to dance to counts in the 1970s. Counting is a way to talk about the music. It is not the music, and at a jam nobody will be counting aloud.']),
  card("Swing, in one minute", 3, [f3.strip(), 'In a straight pattern the in-between note lands halfway. In a swung one it arrives late, so each beat seems to lean into the next. New jack swing, the late-1980s sound led by producers such as Teddy Riley, put swing in its name, and a great many of the party steps in session 4 were danced to it.']),
  card("What tempo does to you", 2, [f4.strip(), 'A slower track is not automatically easier. You have longer to fill, so every wobble shows. Session 5 looks at the other end, where the beat arrives so fast that your body starts choosing for you.'], live=False)) +
 part(3, "groove and syncopation", "Why some beats make you move",
  "Groove has two meanings. For a dancer it is the steady movement you keep underneath everything. For a music researcher it is the urge to move that a rhythm gives you. The second one has been measured.", f5,
  card("Not too simple, not too busy", 3, ['Researchers built 50 drum patterns, all at 120 beats a minute, and asked people online how much each one made them want to move. Some were very plain. Some were full of <strong>syncopation</strong>, accents where you do not expect them. The winners were in the middle (Witek and colleagues, 2014).', 'They describe it as an upside-down U. A plain pattern gives you nothing to do. A very complicated one gives you nothing to hold. In between there is a gap, and your body fills it.'], open_=True),
  card("What the study does not say", 2, ['It asked people for ratings; it did not film them dancing. The patterns were made on a computer for the study and were all at one speed. People who enjoy dancing showed the pattern most strongly. Taste, memory and who you are with matter too, and no chart will tell you which song fills the floor at your cousin\'s wedding.'], live=False),
  real("The nod.", "Put on a track you love and do nothing. Wait. At some point your head or your heel will start by itself. Notice exactly which drum it picked. That is your body finding its groove, and it is the same starting point a good dancer uses.")) +
 demo("Make a clap map of one song", "Rae picks one track and maps the first minute. The map shows where the beat sits, where the eights turn over, and where something changes. Dancers do this in their heads. On paper it is easier.", "",
  [("Find the snare.", "Play the first thirty seconds. Clap only when you hear the crack.", "what Rae writes", "SNARE: yes, from about 8 seconds in\nMY CLAP: 2 and 4"),
   ("Count one eight.", "Start on a 1. Say the numbers aloud, and clap on the even ones.", "one eight", "1  CLAP  3  CLAP  5  CLAP  7  CLAP"),
   ("Tap the tempo.", "Count the beats in 15 seconds and multiply by four.", "Rae's track (constructed)", "23 beats in 15 seconds\n23 x 4 = 92 bpm\n60,000 / 92 = 652 ms between beats"),
   ("Decide: straight or swung?", "Listen only to the hi-hats. Do they tick evenly or lean?", "hats", "SWUNG, a little. Head nod feels lazy, in a good way."),
   ("Mark the changes.", "Count eights. Each time something new arrives, write down which eight it was.", "the first minute", "eights 1-2    drums only\neight  3      bass comes in\neights 3-6    first verse\neight  7      drums stop for two beats   <- everyone would shout here"),
   ("Now map yours.", "One song you like, first minute only.", "your clap map", "SONG: ____________________\nSNARE FROM: ______  TEMPO: ____ x 4 = ____ bpm\nHATS: straight / swung\nCHANGES AT EIGHT: ____  ____  ____\nWHERE WOULD A CROWD SHOUT? ____")],
  tip("The shout is on the map.", "When a dancer freezes exactly as the drums stop, the crowd reacts. The dancer did not guess. They knew the track, or heard the change coming at the end of an eight. Your map is how you start to hear it too.")),
 [("Clap through one whole song.", "On 2 and 4. If you lose it, stop, find the snare, start again."), ("Find a swung track and a straight one.", "Play them back to back and say \"one and two and\" over each."), ("Name your middle.", "Pick a song that always makes you move. Is the beat plain, busy, or in between?"), ("Look for the stop.", "Find one place where the drums drop out. Which eight does it come on?")],
 [("Where does the crowd usually clap?", ["On 2 and 4, with the snare", "On 1 and 3, with the kick", "On every half beat", "Only at the end"], 0, "The snare marks 2 and 4. Clapping there answers the kick and gives the music its rock."),
  ("In the 2014 study, which drum patterns made people most want to move?", ["The plainest", "The busiest", "Those with a middling amount of syncopation", "It made no difference"], 2, "Ratings rose and then fell as syncopation increased, an upside-down U."),
  ("You count 24 beats in 15 seconds. What is the tempo?", ["24 bpm", "96 bpm", "60 bpm", "360 bpm"], 1, "24 times four is 96 beats a minute, or 625 milliseconds from beat to beat.")],
 [(1,"Witek et al. 2014, PLOS ONE","50 drum patterns at 120 bpm; medium syncopation rated highest"),(0,"Wikipedia, Boom bap and New jack swing","Kick and snare; Teddy Riley; swung rhythms"),(0,"Wikipedia, Hip-hop dance","Toni Basil and counts of eight"),(0,"Producer guides on boom bap","About 85 to 95 bpm: a convention with many exceptions"),(1,"Arithmetic","Milliseconds per beat = 60,000 divided by bpm"),(0,"Rae's clap map","Constructed")],
 [("Boom","Kick. Low. Marks 1, often 3."),("Bap","Snare. Sharp. 2 and 4. Clap here."),("An eight","Two bars. The dancer's sentence."),("Swing","The in-between note arrives late."),("Tempo","Beats in 15 seconds, times four."),("Groove","The movement you keep underneath everything.")],
 "You can hear it. Session 3 puts it in the body: bounce, rock, and the surprising fact that going down on the beat and going up on it are two different skills.")
