
# Additional scenes adapted from the numbered inserts in the story PDF.

# Extra scene 01.
label extra_airport_carolers:
    narrator "{i}I stared out the windows of the terminal. Dark clouds were gathering over the tarmac like stormtroopers in formation. They mixed with the golden glow of the sunset.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.1.ogg"
    chace "Ugh. Rain. Perfect. Exactly what I need."
    narrator "{i}I checked my phone. 3%% battery. No signal. The screen dimmed.{/i}"
    narrator "{i}My foot caught on the edge of a yellow Caution: Wet Floor sign. I stumbled.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.2.ogg"
    chace "Aww—ugh! Come on! How can this day get any worse?!"
    narrator "{i}A burst of music drew my eyes to the center of the terminal. There, towering over the sea of people and luggage, stood a Christmas tree at least two stories high. It was glowing with strands of golden lights that flickered like stars.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.3.ogg"
    chace "Hm?"
    narrator "{i}Beneath it, a group of performers dressed in matching barong Tagalog had formed a semi-circle. Some held tambourines, others gently swung parol lanterns shaped like stars.{/i}"
    narrator "{i}All of them wore red Santa hats, some topped with tiny glowing lights that blinked in rhythm with the melody.{/i}"
    narrator "{i}Then the song started. It was a Christmas song, unmistakably Filipino.{/i}"
    # The choir cutscene is unavailable. Continue with the written airport encounter.
    narrator "{i}I slowed to a stop, luggage in one hand, letting the music wash over me. For a moment, it didn’t feel like an airport at all. It felt… like stepping into someone’s living room on Christmas Eve.{/i}"
    narrator "{i}I hadn’t heard that song in over twenty years.{/i}"
    narrator "{i}One of the performers—an older woman, maybe in her late forties with gentle eyes and a smile like home—stepped away from the group and approached me with open arms.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at midleft
    show amelia regular at midright
    with dissolve
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 1.ogg"
    amelia "Maligayang Pasko, iho!"
    narrator "{i}She reached for my hand with both of hers, her palms warm and soft, her grip surprisingly firm.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.4.ogg"
    chace "Oh, thank you. Uh… Maligayang Pasko too."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.5.ogg"
    chace "That means Christmas, right? Sorry if I butchered that. I don’t really speak much Tagalog anymore. Not since my family moved to the States."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 2.ogg"
    amelia "You got it just right, iho. It means Merry Christmas. No need to apologize."
    narrator "{i}She gave my hand one last squeeze before letting go.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 3.ogg"
    amelia "You used to live here in the Philippines?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.6.ogg"
    chace "Yeah. First time in a long while."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 4.ogg"
    amelia "My name is Amelia. We’re the Himig Bayanihan choir. We come here every December to welcome balikbayans and guests. You just arrived?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.7.ogg"
    chace "Just landed. Been twenty years."
    narrator "{i}Her eyebrows lifted, just a little.{/i}"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 5.ogg"
    amelia "Aba, grabe. That’s a lifetime. Visiting family?"
    show chace alternate_outfit_pose_1_new_outfit_long_sad
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.8.ogg"
    chace "I’m… visiting my brother. We got separated when we were kids."
    narrator "{i}Before she could respond, a small yelp rang out near the tree.{/i}"
    stanislaw "AHHH!!"
    narrator "{i}A little boy had tripped, scattering a few paper stars across the floor. The rest of the kids burst into giggles and scrambled to help him up.{/i}"
    stanislaw "Help me up, you! Help! Help!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 6.ogg"
    amelia "Ay, naku. These kids. Always full of surprises."
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    narrator "{i}She turned back to me with that same warm smile.{/i}"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 7.ogg"
    amelia "Anyway, I hope you reconnect with him, iho. Christmas has a funny way of bringing people back together."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.9.ogg"
    chace "Thanks. I really hope so."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 8.ogg"
    amelia "Enjoy the music while you can. And keep your heart open. The Philippines has a way of surprising you."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}She gave me one last smile, then hurried back to the group just as they began serenading an older couple near the baggage claim.{/i}"
    hide amelia with dissolve
    narrator "{i}I glanced down to check that my laptop was still tucked safely in my bag—old habit. Then I took a breath, adjusted my grip on the handle, and stepped forward into the waiting crowd.{/i}"
    $ met_amelia_at_airport = True
    return

# Extra scene 02.
label extra_resort_welcome:
    show recep_juan explaining
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 1.ogg"
    recep_juan "There are lots of exciting things to do on our tropical island paradise!"
    narrator "{i}He gestured toward a colorful tourist pamphlet featuring smiling families on banana boats and couples clinking glasses at sunset.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 2.ogg"
    recep_juan "We got banana boat rides, parasailing, island kayaking, and of course, our world-famous white sand beaches! You can even experience authentic Filipino culture through our-"
    narrator "{i}As if on cue, a loud lash of rain whipped against the windows behind us, the sound like a thousand tiny marbles flung from the sky. The lights flickered briefly, and everyone instinctively glanced toward the storm.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 1.ogg"
    joonho "Good thing we got here just in time."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 1.ogg"
    maja "I still can’t believe we sailed through that."
    narrator "{i}The receptionist cleared his throat—a little too loudly.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 3.ogg"
    recep_juan "Ahem. Ahem!"
    narrator "{i}He flipped a laminated notepad that looked like it had seen better days. A tiny Santa Claus sticker in the corner grinned at me through a smear of old tape. He tapped the page with flair.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 4.ogg"
    recep_juan "Sorry… while the weather outside is… a bit moody, there’s still plenty to enjoy right here at Hotel Hernan! Allow me to give you your official indoor welcome!"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 5.ogg"
    recep_juan "First off, we have a fully equipped indoor fitness gym! Treadmills, resistance machines, punching bags… and complimentary sports drinks!"
    show isagani C_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.1.ogg"
    isagani "A gym! Not bad. Gotta stay sharp, rain or shine. Maybe I can go later…"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 2.ogg"
    joonho "Agreed. I could also do with a workout myself."

    show isagani C_normal
    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 2.ogg"
    maja "Maybe we can do some Zumba! We can dance!"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 6.ogg"
    recep_juan "In need of relaxation? Book a private massage, delivered straight to your room! Our certified therapists are trained in Swedish and Shiatsu techniques—"

    show maja C_normal
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 1.ogg"
    liang "Ohhh, I need that. I want a massage so bad I might just melt into the sheets. Ahhh…"
    narrator "{i}The thought almost sounded tempting. My back was already stiff from the boat ride, and my shoes made that awful squelch every time I shifted my weight.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 7.ogg"
    recep_juan "And let’s not forget… 24/7 room service! Featuring curated dishes by our in-house chefs."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 8.ogg"
    recep_juan "We highly recommend the Herbed Bangus Belly on Garlic Pilaf..."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 9.ogg"
    recep_juan "Or our signature Binakol Soup, especially perfect for this kind of weather! It’s warm, gingery, and comforting."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.10.ogg"
    chace "The what? Sorry, I’m not familiar with that."
    show isagani C_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.2.ogg"
    isagani "Binakol is a traditional Filipino soup, Chace. Chicken simmered in coconut water. Kind of like tinola, but sweeter."

    show isagani C_normal
    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 3.ogg"
    maja "Yum!! Tinola!!"
    show recep_juan smiling

    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 10.ogg"
    recep_juan "You bet! Just give us a ring and our robot server will deliver the food to your door."

    show maja C_normal
    narrator "{i}He beamed like a proud parent.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 11.ogg"
    recep_juan "He’s mainly active during mornings, of course. His full name is the Breakfast Efficient B-"

    show recep_juan explaining
    show recep_juan nervous
    play sound thunder
    narrator "{i}A deafening crash of thunder exploded right above the hotel, so loud it felt like the windows themselves rattled.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.11.ogg"
    chace "AHHHH!"
    narrator "{i}I practically jumped out of my soaked sneakers. Liang grabbed Joon-ho’s arm.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 2.ogg"
    liang "WAHHHH!!"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 12.ogg"
    recep_juan "OH HOLY NIGHT!!"
    narrator "{i}My ears were still ringing when Joon-ho, drenched and visibly annoyed, scowled and gestured toward the elevators.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 3.ogg"
    joonho "Can we please go now? For heaven’s sake, we’re soaking wet."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 4.ogg"
    maja "Yeah. We might get real sick if we don’t change into something soon."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 4.ogg"
    joonho "And Liang, let go of me. It’s just thunder, geez. And we’re already inside the hotel."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 3.ogg"
    liang "He he. Sorry, boss. Instinct."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 13.ogg"
    recep_juan "R-Right, sir! Please, don’t let me stop you! Rooms are ready. Elevators to your left!"
    show recep_juan normal
    return

# Extra scene 03.
label extra_sandcastle:
    narrator "{i}The waves shimmered under the late afternoon sun, gentle now after the earlier storm. Salt clung to my lips, and my limbs buzzed with ache that only hours of swimming could bring.{/i}"
    narrator "{i}I floated on my back, catching my breath, when I heard a familiar voice.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 4.ogg"
    liang "Chace!! Chace!!"
    narrator "{i}I cracked one eye open. There he was—half-swimming, half-flailing—dog-paddling toward me.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.12.ogg"
    chace "Liang? What’s up?"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 5.ogg"
    liang "Come with me. We need help."
    narrator "{i}He leaned in, water dripping off his bangs.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 6.ogg"
    liang "Let’s ditch the race monsters. Come on, let’s build a sandcastle!"
    show chace SP1_smile at left with dissolve
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.13.ogg"
    chace "…Oh. That actually sounds fun! I’m in."
    narrator "{i}We swam back toward shore, slicing through the warm, glassy water. The waves lapped gently at our shoulders. The sun, hanging low over the horizon, bathed the beach in that golden, cinematic glow that made everything feel like the last day of summer camp.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.14.ogg"
    chace "This place is ACTUAL heaven."
    narrator "{i}As soon as our feet touched the sand, Liang cupped his hands around his mouth.{/i}"
    show liang S_happy at midleft with dissolve
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 7.ogg"
    liang "Perla! I got Chace!"
    narrator "{i}Perla jogged toward us, sleeves dripping and smile wide.{/i}"
    show perla S_happy at right with dissolve
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 1.ogg"
    perla "Yes! Finally!"
    narrator "{i}We picked a quiet stretch of beach where the sand was fine, cool, and just damp enough for shaping. I knelt, dragging my hand to carve a moat, while Liang started packing sand into a mound.{/i}"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 2.ogg"
    perla "Okay—uh, what’s the plan?"
    show chace SP1_normal
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.15.ogg"
    chace "First, we build a wide base for stability. Then four corner turrets, with ramparts for defense. The turrets will be powered by the water surrounding the kingdom."
    show liang S_normal
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 3.ogg"
    perla "Um… Turrets? Isn’t that a little much?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.16.ogg"
    chace "Of course. This is a kingdom, Perla. Not a sand pile. We need a full defensive perimeter. With battlements. Oh, we need a flag too."
    narrator "{i}I was already sketching a layout in the sand with my finger.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.17.ogg"
    chace "Once we make the flag, we need a war room, and then a throne room. If we find shells, we can use them as windows."
    narrator "{i}Liang leaned to Perla.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 8.ogg"
    liang "Nerd alert, sis… Maybe we should’ve asked Joon-ho for help instead."
    narrator "{i}But when he glanced at me, already wrist-deep in my work, he sighed like he regretted it and started patting sand into one of the towers anyway.{/i}"
    narrator "{i}Still, we fell into rhythm. Digging. Shaping. Laughing. Liang kept declaring surprise pirate attacks every five minutes. Perla argued passionately about the queen’s chambers being too close to the drawbridge.{/i}"
    narrator "{i}I tried to keep the towers symmetrical.{/i}"
    narrator "{i}While we continued to build the sandcastlle, I forgot the hollow ache that gnawed at me whenever I thought about Maja—whatever we were, or weren’t.{/i}"
    narrator "{i}I forgot everything except right now. The golden light. The damp laughter. The castle taking shape beneath our hands.{/i}"
    narrator "{i}Eventually, we stepped back to admire our masterpiece.{/i}"
    narrator "{i}Our sandcastle stood proud and weathered. Little shell flags flapped in the breeze. The moat glistened. A single flip-flop served as a surprisingly functional drawbridge.{/i}"
    show 60 at truecenter zorder 10 with dissolve
    narrator "{i}And right in the center tower—we had pressed a tiny Christmas star made of white shells. A festive holiday crown.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 9.ogg"
    liang "Ta-daaa! A Christmas kingdom by the sea!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 4.ogg"
    perla "It’s done. Wow. It’s beautiful."
    narrator "{i}I wiped a smear of sand from my forehead and smiled.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.18.ogg"
    chace "Not bad for something built out of leftovers from the ocean. Give it a few more minutes and I think it might develop a government of its own."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.19.ogg"
    chace "And Santa Claus would totally come and deliver all the presents to—"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 10.ogg"
    liang "We should totally show the others! I wanna see what they say!"
    narrator "{i}He looked at me, eyes bright and expectant.{/i}"
    hide 60 with dissolve
    menu:
        "Call over Isagani.":
            $ isagani_rel += 1
            narrator "{i}Hmm… maybe Isagani would appreciate it. I mean, the guy lives here—he’s probably seen every sandcastle Boracay has to offer. If anyone could judge ours fairly, it’d be him.{/i}"
            show chace SP1_blush
            narrator "{i}I spotted him up the beach, towel-drying his hair after a swim. His skin glistened under the sun, his muscles flexing with every stretch, every turn, every—{/i}"
            narrator "{i}Chace. Stop.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.20.ogg"
            chace "Ugh. Why does he have to be so… STOP STARING, CHACE. STOP STARING."
            narrator "{i}I cupped my hands around my mouth and called out:{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.21.ogg"
            chace "Isagani! Over here! You gotta see this!"
            narrator "{i}He looked up and squinted toward us, sun behind his head.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.3.ogg"
            isagani "Ha? Oh—wait, coming!"
            narrator "{i}He jogged toward us in slow-mo—okay, it wasn’t slow-mo, but it felt like it. The wind caught his towel just so. His orange board shorts hung a little low on his hips, and when he stretched again—{/i}"
            narrator "{i}I panicked and pretending to be fascinated by absolutely anything else. A nearby crab. A suspicious-looking shell. A seaweed. The clouds. Liang’s feet?{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 11.ogg"
            liang "Bro, what the hell? Are you staring at my feet?"
            narrator "{i}He raised one eyebrow, and he grinned.{/i}"
            show liang S_laugh
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 12.ogg"
            liang "You’re making me blush, Chace."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 13.ogg"
            liang "Look, I know they’re shapely, but at least buy me dinner first."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.22.ogg"
            chace "W-What? I’m not staring at your feet!"
            narrator "{i}Isagani reached us, slightly out of breath, and blinked at the castle.{/i}"
            show liang S_normal
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.4.ogg"
            isagani "Whoa… Ayos ah. You guys built this?"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 14.ogg"
            liang "With blood, sweat, and seashells, baby."
            narrator "{i}I forced myself to meet Isagani’s eyes. Just his eyes. Do not look down.{/i}"
            narrator "{i}I mean it, Chace.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 15.ogg"
            liang "Chace, what’s wrong? You’re blushing redder than Rudolph’s nose."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.23.ogg"
            chace "W-What?! No, I’m not!"
            narrator "{i}Isagani looked confused. Liang laughed, wrapping his arms around both me and Isagani.{/i}"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 5.ogg"
            perla "Hey, our sandcastle is for holiday spirit!"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.24.ogg"
            chace "Y-Yeah! Holiday spirit! Ho ho ho!"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 6.ogg"
            perla "Ho ho ho, indeed! Hey, rate our sandcastle from 1 to 10, Isagani!"
            narrator "{i}Isagani knelt beside one of the walls, eyes wide in playful awe.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.5.ogg"
            isagani "10, Perla. This is amazing. You’ve got… um…"
            narrator "{i}He scratched his head.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.6.ogg"
            isagani "I don’t even know what half this stuff is, but it’s amazing. Panalo, sobra."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 7.ogg"
            perla "My sandal! We tried Liang’s and Chace’s, but mine was the only one that fit the drawbridge perfectly. Fashion meets function."
            show chace SP1_smile
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.25.ogg"
            chace "The turrets, the moat, the battlements—they’re all architectural marvels. And yes, that is a sandal drawbridge. The pinnacle of medieval beach engineering."
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.7.ogg"
            isagani "I don’t really know the terms, but it looks awesome. Kinda makes me want to move in."
            narrator "{i}He gave the castle a little salute. I felt something flicker in my chest—pride, maybe. Or something warmer.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.26.ogg"
            chace "You think the others would want to see it?"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.8.ogg"
            isagani "What? Are you kidding? We should call everyone. This belongs in a museum—or at least a group photo."
            narrator "{i}Isagani cupped his hands and waved everyone over.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.9.ogg"
            isagani "Hey, everyone! Come and see this!"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 8.ogg"
            perla "GUYS! Come see our majestic Christmas castle before the tide eats it!"
        "Call over Maja.":
            $ maja_rel += 1
            narrator "{i}Maybe I should call Maja.{/i}"
            narrator "{i}…But does she even like sandcastles?{/i}"
            narrator "{i}I don’t remember us ever building one together. Not really. Maybe when we were little—before everything got messy with Mom and Dad.{/i}"
            narrator "{i}Was that like… what? Twenty years ago?{/i}"
            narrator "{i}I rubbed a streak of sand off my arm, took a breath, and cupped my hands around my mouth.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.27.ogg"
            chace "Maja! Hey—come check this out!"
            narrator "{i}She turned at the sound of my voice, visibly caught off guard. For a beat, her eyes squinted toward us like she wasn’t sure I was serious.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 5.ogg"
            maja "Kuya? Oh, wait! Teka-"
            narrator "{i}The sun caught in her cotton candy pink hair, still damp from the sea, as she jogged over with a confused smile, sand kicking up around her ankles like tiny explosions of gold.{/i}"
            narrator "{i}She looked like she’d stepped out of a vacation ad and into the middle of our nerdy kingdom.{/i}"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 9.ogg"
            perla "Wow... okay, look at her body. I’m getting jealous."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 16.ogg"
            liang "Huh?"
            narrator "{i}Perla folded her arms across her chest, squinting after Maja like she’d just been personally offended by genetics.{/i}"
            show perla S_sad
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 10.ogg"
            perla "That’s it. I’m going on a diet. No more rice. No more cheese. No more carbs. No more midnight donuts. I’ll start right now."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 17.ogg"
            liang "groaning* Here we go…"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 11.ogg"
            perla "I’ll wake up at 6AM. Warm water with lemon. I’ll bring steamed veggies to lunch. No fried food for a whole week."
            narrator "{i}She nodded to herself, locking eyes on Maja’s toned figure as she slowed to a stop near us.{/i}"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 12.ogg"
            perla "Then I’ll have the perfect body. Just watch."
            narrator "{i}I touched my stomach.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.28.ogg"
            chace "Honestly? Maybe I should join you. We can have a diet squad!"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 13.ogg"
            perla "That’s the spirit! Our official diet squad pact starts tomorrow!"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.29.ogg"
            chace "I thought you said it starts right now."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 14.ogg"
            perla "Did I? Oh I… made a mistake. It starts tomorrow!"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 18.ogg"
            liang "Pfft. Sis, you say that every week. Then one waffle later, you’re all, “Oops, I forgot it started today.” Diet another day."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 19.ogg"
            liang "Besides, can you realllyyyy give up milk tea? You? Perla? Give up milk tea?"
            show perla S_normal
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 15.ogg"
            perla "Ugh you’re right. Never mind. Screw the diet!"
            show chace SP1_shocked
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.30.ogg"
            chace "What?! Our diet squad already disbanded?!"
            narrator "{i}Maja reached us just in time to hear the tail end of it.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 6.ogg"
            maja "Here I am! So why did you call me?"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 20.ogg"
            liang "You swim like a fish, girl!"
            show maja S_smile
            show chace SP1_normal
            narrator "{i}She smiled.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 7.ogg"
            maja "Thanks, Liang! But Isagani’s the real pro. Maybe he can give you and Perla some lessons!"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 16.ogg"
            perla "Me? Swim? Pfft—I'll be sticking to the shallow end, thank you very much."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 21.ogg"
            liang "That’s just ‘cause the last time she tried, she almost drowned. In a 4 ft pool."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 17.ogg"
            perla "Hey! That was one time!"
            narrator "{i}Maja’s eyes finally settled on the sandcastle.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 8.ogg"
            maja "Kuya? Wait…"
            narrator "{i}She stepped closer, hands on her hips, taking in every crumbling turret and seashell window like it was an art installation.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 9.ogg"
            maja "…No way. You guys actually made this?"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 22.ogg"
            liang "Of course! Do you like our Christmas Sandcastle, mademoiselle?"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 18.ogg"
            perla "Kingdom standards only! No sand piles here. No sand piles here."
            narrator "{i}I watched her crouch beside me, her eyes scanning the details with something almost childlike in them.{/i}"
            narrator "{i}Her fingers gently touched a crooked tower I’d carved earlier.{/i}"
            show maja S_happy
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 10.ogg"
            maja "This is so cute, kuya… Did you make that tiny star? Aww."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.31.ogg"
            chace "It's festive architecture. Very serious work."
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 11.ogg"
            maja "Gani should see this! Joon-ho too!"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 23.ogg"
            liang "You’re right! Everyone, come here!"
            narrator "{i}The wind picked up a little, teasing Maja’s hair across her cheek as she smiled wide, her knees tucked in the sand beside mine.{/i}"
        "Call over Joon-ho.":
            $ joonho_rel += 1
            narrator "{i}Maybe Joon-ho appreciates sandcastles more. He is a daredevil. Went around the world. Maybe he can appreciate a good sandcastle.{/i}"
            narrator "{i}I nudged Liang and leaned in.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.32.ogg"
            chace "Let’s grab Joon-ho. I wanna see what the White Devil thinks of our royal masterpiece."
            narrator "{i}Liang perked up instantly, mischief already bubbling in his grin.{/i}"
            show liang S_laugh
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 24.ogg"
            liang "Hehe sure! I just hope he isn’t following your sister around like at the buffet last night."
            narrator "{i}He cupped his hands dramatically and yelled across the sand.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 25.ogg"
            liang "YO, JOONIEEEE POOO! GET OVER HERE!"
            narrator "{i}Across the beach, Joon-ho was reclined under a resort umbrella, black shades on, drink in hand. At Liang’s shout, he flinched, slowly turned his head, and shot us a glare sharp enough to cut glass.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 5.ogg"
            joonho "Don’t. Call. Me. That."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 26.ogg"
            liang "Hahaha! Love you too, boss!"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 19.ogg"
            perla "Joon-ho! Can you please check our sandcastle?"
            narrator "{i}With a heavy sigh, Joon-ho stood and strolled over, kicking sand casually with each step. His damp white hair was swept back from a recent swim.{/i}"
            narrator "{i}He stopped when he reached the castle.{/i}"
            narrator "{i}And for a moment, he just… stared.{/i}"
            show liang S_normal
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 6.ogg"
            joonho "Huh."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.33.ogg"
            chace "Huh?"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 7.ogg"
            joonho "This is… actually kind of legit."
            narrator "{i}He crouched down next to one of the corner turrets and ran a finger along the grooves in the shell-lined rampart, inspecting the structure like it might come alive.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 8.ogg"
            joonho "You even added a functional moat? Damn. Haven’t seen a layout this clean since—God, was it Morocco? Or that festival in Mykonos where they built a sand replica of Atlantis."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 27.ogg"
            liang "…Wait, seriously?"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 9.ogg"
            joonho "You even did a little festive star on top. The guy in Mykonos would be proud."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 28.ogg"
            liang "Really? You’re a sandcastle critic now, boss?"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.34.ogg"
            chace "That was my idea! A seasonal castle with a monarchy!"
            narrator "{i}Then I dropped to my knees beside him and gestured with both hands.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.35.ogg"
            chace "You actually know this stuff, Joon-ho?"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 10.ogg"
            joonho "You travel enough, take enough “required” city tours, this stuff sticks. Especially the Atlantis one."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 29.ogg"
            liang "Yeah, we’ve been on so many tours. Some are amazing. Others… less so."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 20.ogg"
            perla "Wait, you never said anything about boring city tours, Liang."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.36.ogg"
            chace "Yeah. Which ones were boring?"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 11.ogg"
            joonho "Look, if there’s a country we haven’t streamed from twice, it was boring."
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 12.ogg"
            joonho "Anyway, this? This is top-tier work. You really thought this one through… and bonus points for the star."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 21.ogg"
            perla "You know what? Let’s call everyone!"
            narrator "{i}She clapped her hands with dramatic flair.{/i}"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 22.ogg"
            perla "Guys! Come here! You have to see this!"
        "Ask Liang what he thinks.":
            $ liang_rel += 2
            narrator "{i}I turned to Liang, brushing a bit of sand from my forearm.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.37.ogg"
            chace "You know what? Since it was me, you, and Perla who built this thing… it’s our opinion that really matters, right?"
            narrator "{i}Liang straightened up with a grin.{/i}"
            show liang S_happy
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 30.ogg"
            liang "Damn right it does. And, okay, no joke, it’s amazing. I can’t believe I made this with you, Chace!"
            narrator "{i}He turned back to admire the castle, hands on his hips like a proud dad at a science fair. But as he leaned forward to re-adjust one of the shell turrets, his speedo—already alarmingly bold—rode way up in ways I was definitely not emotionally prepared for.{/i}"
            narrator "{i}My eyes darted down. Reflex. Mistake.{/i}"
            show chace SP1_shocked
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.38.ogg"
            chace "WOAH! Liang! Hey! Your speedo!"
            narrator "{i}He glanced over his shoulder with the smuggest smile known to mankind and winked.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 31.ogg"
            liang "Like my speedo? It’s limited edition."
            narrator "{i}He stood up, brushing sand from his thighs.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 32.ogg"
            liang "You should’ve worn one too. We could’ve been twinning—Speedo Bros."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.39.ogg"
            chace "Yeaaaah, no thanks. I don’t have the confidence to wear a speedo. I’m more of a shorts kinda guy."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 23.ogg"
            perla "Chace, what are you talking about? You look fine!"
            show chace SP2_blush
            narrator "{i}I flushed, scratching the back of my neck.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.40.ogg"
            chace "I mean… I don’t have the kind of body people follow on the beach. Not like Isagani."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 33.ogg"
            liang "Me too! I’m basically one strong gust away from being mistaken for a coat rack."
            narrator "{i}He grinned wider, nudging me.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 34.ogg"
            liang "Tell you what—what if I got you a custom speedo… with the face of the Reflection Link protagonist printed on it?"
            show chace SP2_shocked
            narrator "{i}My jaw dropped.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.41.ogg"
            chace "Reflection Link?! Are you kidding me?!"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 35.ogg"
            liang "Full print. Double-sided. Extra tight."
            narrator "{i}I trailed off, already picturing it.{/i}"
            narrator "{i}Liang just snickered.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 36.ogg"
            liang "You’re such a nerd. I love it. Joonie’s gonna lose it when he sees us in matching speedos."
            show chace SP2_shy
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.42.ogg"
            chace "Ehhh… maybe after I do, like, a hundred crunches. Daily. For a year."
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 24.ogg"
            perla "Umm… That’s a little overkill, don’t you think?"
            narrator "{i}He shaded his eyes with one hand, gazing toward the others laughing in the distance.{/i}"
            show chace SP1_normal
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 37.ogg"
            liang "Anyway—this castle needs an audience."
            narrator "{i}He cupped both hands around his mouth like a kid calling home for dinner.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 38.ogg"
            liang "HEY! MAJA! BOSSMAAAN! ISAGANI! GET OVER HERE! WE BUILT A KINGDOM!!"
            narrator "{i}I watched him holler across the beach in his too-proud speedo.{/i}"
    show maja S_headband
    show liang S_normal
    show chace SP1_normal
    narrator "{i}Everyone had gathered now—Isagani, Maja, Joon-ho, Liang, Perla and I.{/i}"
    narrator "{i}They stood in a half-circle around the sandcastle like it was a monument. Phones came out. Photos were taken. Liang did a mock bow while Perla curtsied dramatically, hands covered in sand.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 39.ogg"
    liang "Thank you, thank you! Your applause is appreciated. The architects are very moved by your support!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 13.ogg"
    joonho "I doubt you did that much, Liang. I’m pretty sure Chace did 90%% of the work."
    show liang S_shocked
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 40.ogg"
    liang "WHAAAT?! That’s slander!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.43.ogg"
    chace "Liang helped… a bit."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 41.ogg"
    liang "Yeah! Tell em’, Chace!"
    show liang S_normal
    show maja S_happy
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 12.ogg"
    maja "I can’t get over how amazing this is! It’s like something from a fairytale. Look at the little towers!"
    show chace SP1_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.10.ogg"
    isagani "Yeah! It almost looks just as better as the other sandcastles here!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 25.ogg"
    perla "We actually built something amazing, huh?"
    narrator "{i}I looked at the castle—its towers perfectly shaped, the coconut-husk drawbridge slightly askew, the tiny festive star we’d made.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.44.ogg"
    chace "This… this is our magnum opus."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 42.ogg"
    liang "I wanna thank the sand. And gravity. And all the pirates I defeated along the way."

    show maja S_headband
    show chace SP1_normal
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 26.ogg"
    perla "We should name it. Something royal."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.45.ogg"
    chace "What about Castle Hernan? In honor of the hotel?"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 14.ogg"
    joonho "Seriously? In honor of a business? That’s the best you could come up with?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 13.ogg"
    maja "Ooh! That sounds amazing! Castle Hernan sounds fancy, kuya!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.11.ogg"
    isagani "Wait! What about Kastilyong Pasko?"
    show chace SP1_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.46.ogg"
    chace "Ooh… Kastilyong Pasko. I love that. You’re a genius, Isagani! How did you think of that?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.12.ogg"
    isagani "Umm… Kastilyong Pasko is literally the Tagalog of Christmas Castle. I’m not a genius. Really."
    narrator "{i}Haha.{/i}"

    show chace SP1_normal
    show maja S_smile
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 14.ogg"
    maja "This is soooo fab! I need to take a pic of this moment!"
    show perla S_sad
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 27.ogg"
    perla "Wait… Oh no…"
    narrator "{i}She squinted out to sea.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 15.ogg"
    joonho "Huh?"
    narrator "{i}FOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOM!!!{/i}"
    show chace SP1_shocked
    narrator "{i}A MASSIVE wave slammed into the shore behind us. We turned just in time to see a wall of white foam surging like an angry sea god. It engulfed our beloved castle with the roar of doom.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.47.ogg"
    chace "NOOOOOOO!!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 28.ogg"
    perla "MY QUEEN’S CHAMBERS!!"
    show liang S_angry
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 43.ogg"
    liang "DEFEND THE RAMPARTS!! AHHHHHHH!!"
    narrator "{i}Too late. The wave crashed over everything—moat, turrets, festive star and all. The sandcastle stood no chance. When the water receded, all that was left was a lumpy, soggy crater and a single sad shell spinning like a top.{/i}"
    narrator "{i}There was a beat of silence.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 44.ogg"
    liang "NOOOOOOOOO!!!!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.48.ogg"
    chace "NOOOOOOOOOOO!!!!"
    narrator "{i}Then Joon-ho slowly clapped.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 16.ogg"
    joonho "Truly… a masterclass in temporary architecture."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.13.ogg"
    isagani "You know, you guys could’ve built it farther from the water. Just sayin’."
    show maja S_sad
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 15.ogg"
    maja "Aww, don’t cry, kuya. You can always build another one!"
    show chace SP1_sad
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.49.ogg"
    chace "Nooo!! She was perfect… *crying*"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 45.ogg"
    liang "crying* Our beautiful Christmas castle… Gone… It was the best castle I ever loved…"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 29.ogg"
    perla "Okay, okay—aren’t you guys being a bit too dramatic?"
    show perla S_normal
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 17.ogg"
    joonho "I’m going for a swim. Perla, you in?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.14.ogg"
    isagani "I can teach you how to float like a jellyfish!"
    show maja S_happy
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 16.ogg"
    maja "Come on, guys! The ocean’s still here! Kuya, I’ll race you!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.50.ogg"
    chace "Wait—what—?"
    show chace SP1_shocked
    narrator "{i}Too late. Maja grabbed my hand and took off laughing, dragging me toward the water. The others followed, kicking up sand.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.15.ogg"
    isagani "YEAAAHHH!! BORACAY , BABY!!"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 18.ogg"
    maja "Wooohoooo!!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 18.ogg"
    joonho "And you. Liang. Up. Now."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 46.ogg"
    liang "No… *crying* NOOOOOO!!!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 19.ogg"
    joonho "groans* Oh, brother…"
    show maja S_headband
    show liang S_normal
    show chace SP1_normal
    narrator "{i}We swam for what felt like hours.{/i}"
    narrator "{i}There were splash fights. A LOT of splash fights. Synchronized underwater posing competitions.{/i}"
    narrator "{i}Liang tried to surf the waves and failed miserably.{/i}"
    narrator "{i}Perla discovered she was weirdly good at floating on her back without moving.{/i}"
    narrator "{i}Isagani gave everyone piggyback rides like an aquatic jeepney as he paraded us around the shallows, making engine noises.{/i}"
    narrator "{i}Joon-ho? He backstroked through all of it with effortless calm, sunglasses still on, trailing behind Maja.{/i}"
    narrator "{i}Why was he following her? I don’t know.{/i}"
    narrator "{i}Maja kept stopping mid-swim to snap selfies of any Christmas decoration she could spot—beachside wreaths, sand-snowmen, even a coconut tree strung up with tinsel. She made it look like a tropical winter wonderland.{/i}"
    narrator "{i}She still loved Christmas. After everything… she never stopped loving it.{/i}"
    narrator "{i}And me?{/i}"
    narrator "{i}I just floated. Arms outstretched. Letting the tide cradle me like a hammock made of light.{/i}"
    narrator "{i}The sky stretched out in a deep, endless blue above me. The ocean shimmered gold where the sun kissed its surface. In the distance, the silhouettes of palm trees swayed gently in the breeze. Laughter echoed from the shore.{/i}"
    narrator "{i}It was beautiful. Stunning. Boracay was heaven on earth.{/i}"
    narrator "{i}Better than any beach I’d ever been to in the States. No contest.{/i}"
    narrator "{i}And best of all—I was here with my sister.{/i}"
    narrator "{i}Maja.{/i}"
    narrator "{i}We still had more days together. More laughs. More moments. I had more days before I leave the country on the 26th.{/i}"
    narrator "{i}We laughed until our sides ached, until the sun began its descent, casting the sea in molten amber and fire. The warmth lingered on our skin, the breeze tousled our hair, and for a little while… the world was perfect.{/i}"
    narrator "{i}The ocean was warm, the sky was glowing, and for a while, it didn’t matter that our castle was gone.{/i}"
    $ built_kastilyong_pasko = True
    return

# Extra scene 04.
label extra_rainy_hotel_evening:
    stop music fadeout 1.0
    scene bg hotel_lounge with dissolve
    play music thunderstorm
    show white at left with dissolve
    narrator "{i}Ring, ring.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 20.ogg"
    joonho "Not you again…"
    narrator "The call connected."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 21.ogg"
    joonho "Hello, hyung. What’s up?"
    min_jae "Joon-ho, for the last time. You need to come back--"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 22.ogg"
    joonho "sighs* This again? We already talked about this, hyung."
    min_jae "You know I’m only looking out for you."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 23.ogg"
    joonho "Not now. I’ll call you after Christmas. Alright?"
    min_jae "You’re seriously planning to spend Christmas there? The 29th is coming up and—"
    narrator "The call ended."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 24.ogg"
    joonho "groans softly, pockets his phone*"
    show keef at center
    show bebot normal at right
    with dissolve
    show white C_sad
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 1.ogg"
    keef "Hey, Joon-ho. Everything alright? You look… troubled."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 1.ogg"
    bebot "Greetings, Mr. White Devil, sir. A statistically average yet pleasant stormy afternoon to you!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 25.ogg"
    joonho "Oh—Keef. Bebot. Yeah, I’m alright. Just… family stuff. What about you two? Carrying all that for Liang’s party?"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 2.ogg"
    keef "Yeah. Just doing my part. These go up in the lounge."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 3.ogg"
    keef "Liang and Perla needed a hand with the decorations. Figured I’d pitch in where I can."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 2.ogg"
    bebot "I am assisting. My joy protocol is set to \"moderate.\" Liang says Christmas aesthetics are… vital."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 4.ogg"
    keef "Yeah. Very vital."
    show bebot talking
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 3.ogg"
    bebot "If you want, Mr. White Devil, I think I can assist with the family problem. Suggested solution: drown out your problems with an ice bucket of water poured on your head."
    show bebot normal
    show keef C_thinking
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 5.ogg"
    keef "I… don’t think that’ll work, Bebot. Come, let’s carry these."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 26.ogg"
    joonho "Here—let me take a couple. No reason you two should carry everything."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 6.ogg"
    keef "Great. Thanks, Joon-ho."
    scene bg hotelRoom_lightsOn
    show chace CP1_normal at left
    show isagani C_normal at right
    with dissolve
    narrator "{i}The rain kept battering the windows, steady and relentless, like a thousand fingers tapping the glass.{/i}"
    narrator "{i}Isagani had gone back to his workout—now doing crunches with military precision. I flopped back onto the bed, pulled the blankets up to my chest, and grabbed the remote.{/i}"
    narrator "{i}The TV flickered to life. A church choir filled the screen, singing in perfect harmony{/i}"
    voice "voice/VOICE LINES EXTRA/Choir Lines/Choir Line 1.ogg"
    choir "Gloria… in excelsis Deo…"
    narrator "{i}A warm female anchor with perfectly curled hair and a bright smile appeared on-screen.{/i}"
    voice "voice/VOICE LINES EXTRA/Reporter Lines/Reporter Line 1.ogg"
    reporter "Mabuhay News! Coming to you live from San Roque Parish in Quezon City!"
    voice "voice/VOICE LINES EXTRA/Reporter Lines/Reporter Line 2.ogg"
    reporter "Christmas is here! Preparations for Simbang Gabi are already in full swing across the country—even though it’s only December 15, churches are starting to fill with early birds. Oh my goodness, would you look at that?"
    narrator "{i}The camera cut to a busy scene outside San Roque Church. Lights twinkled in the drizzle, casting soft reflections across the puddles. A woman in her 60s, clutching a colorful umbrella, stood with her husband beside her, both wrapped in plastic ponchos.{/i}"
    voice "voice/VOICE LINES EXTRA/Reporter Lines/Reporter Line 3.ogg"
    reporter "We’re here with Aling Clarita, one of the sopranos from the San Roque Church choir. Ma’am, how are you preparing for Simbang Gabi this year?"
    voice "voice/VOICE LINES EXTRA/Clarita Lines/Clarita Line 1.ogg"
    clarita "Ay, kahit malakas ang ulan, tuloy pa rin. I’ve been singing in the choir since I was seventeen. Kahit retired na ako, I never miss Simbang Gabi."
    narrator "{i}Her husband, holding a thermos, chuckled softly.{/i}"
    narrator "{i}Clarita’s Husband: We bring salabat every morning. Hot ginger tea. It keeps her voice golden, even though we need to wake up at 3 A.M.{/i}"
    voice "voice/VOICE LINES EXTRA/Clarita Lines/Clarita Line 2.ogg"
    clarita "We leave the house at two-thirty. We ride the jeepney. Sometimes the rain is heavy like now, but we work things out."
    voice "voice/VOICE LINES EXTRA/Reporter Lines/Reporter Line 4.ogg"
    reporter "And you plan to attend all nine nights again this year?"
    voice "voice/VOICE LINES EXTRA/Clarita Lines/Clarita Line 3.ogg"
    clarita "Oo, siyempre. I offer every song and every mass for our family. That’s Christmas for us. A promise we keep."
    voice "voice/VOICE LINES EXTRA/Choir Lines/Choir Line 2.ogg"
    choir "Angels we have heard on high, sweetly singing o’er the plains…"
    narrator "{i}I blinked at the screen, the music swelling in the background. Even through the hotel’s small TV speakers, it still sounded… beautiful.{/i}"
    narrator "{i}Across the room, Isagani counted aloud between breaths.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.16.ogg"
    isagani "Thirty-one… thirty-two… thirty-three…"
    narrator "{i}I glanced over.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.51.ogg"
    chace "Hey Isagani… do people really go to church a lot here?"
    narrator "{i}He paused mid-sit-up, grabbed a towel from the nearby chair, and wiped the sweat from his face.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.17.ogg"
    isagani "A lot. Especially for Simbang Gabi. It’s a big deal—nine nights of pre-dawn mass leading up to Christmas Eve."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.52.ogg"
    chace "Like… actually early? How early we talking?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.18.ogg"
    isagani "Like 4 a.m. early. Sometimes even earlier, depending on the parish. Why? You thinking of going?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.53.ogg"
    chace "Ugh. I’ll pass. I can barely wake up for brunch. Why would anyone get up that early just for church?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.19.ogg"
    isagani "It’s more than just tradition. For some people, it’s a vow. A wish you’re praying will come true. Father Alon used to say that if you complete all nine, your deepest hope gets heard."
    narrator "{i}He tossed the towel over his shoulder.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.20.ogg"
    isagani "But I know that it’s not for everyone. Maybe you can join the Midnight Mass instead. It’s on the 24th. The church here in Boracay has singers and-"
    narrator "{i}Just then, my phone buzzed against the bedside table. The screen lit up.{/i}"
    narrator "{i}I picked it up.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.54.ogg"
    chace "Hello?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 19.ogg"
    maja "Hey, kuya! I’m with Liang and his family. We're setting up their decorations now—fairy lights, parol, everything!"
    show isagani C_smile

    narrator "{i}Isagani grinned and waved toward the phone.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.21.ogg"
    isagani "Tell Maja I said hi!"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 20.ogg"
    maja "Hi, Gani! Sorry, I might not make it to dinner tonight—it’s turning into a whole project here."

    show isagani C_normal
    show chace CP1_smile

    narrator "{i}I laughed, settling deeper into the blanket.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.55.ogg"
    chace "Don’t worry about it. I’d just get in the way anyway. I suck at designing. I’m the kind of guy who puts the star on the wrong side of the tree."

    show chace CP1_normal
    narrator "{i}She laughed softly.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 21.ogg"
    maja "It sucks though. I really wanted to show you the nightlife here! They’ve got karaoke, lights, firedancers.."
    show chace CP1_happy
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.56.ogg"
    chace "Wait, firedancers? As in, real fire?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 22.ogg"
    maja "Yup! There are a bunch here in Boracay! Tell him, Gani!"
    narrator "{i}I turned to Isagani, who was doing squats.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.22.ogg"
    isagani "Oh? Yeah. They’ve got whole performances by the beach. Flaming poi, spinning staffs, even fire-breathing. It’s wild."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.57.ogg"
    chace "Okay, I saw this one video—this guy was dual-wielding flaming poi while doing flips and spinning like a human torch. You’re telling me that’s happening down the road from here?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.23.ogg"
    isagani "Probably not in this storm. But yeah, it happens often."
    show chace CP1_normal
    narrator "{i}In the background, Liang’s voice called out, muffled.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 47.ogg"
    liang "Maja, can you help Perla put some lights here?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 23.ogg"
    maja "Ah—gotta go! Liang’s yelling about some lights again. See you, Kuya!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.24.ogg"
    isagani "Hey. Don’t burn the place down with all those fairy lights, alright?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 24.ogg"
    maja "As if, Gani!"
    narrator "{i}We hung up.{/i}"
    narrator "{i}Outside, the storm kept roaring—wind lashing the windows, rain pounding like a thousand drums. But inside, the room felt calm. Warm. Safe. The kind of quiet that only storms and thick blankets bring.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.25.ogg"
    isagani "So… what now?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.58.ogg"
    chace "I’ll probably play some video games. Something cozy."
    return

# Extra scene 05.
label extra_wave_club_encore:
    narrator "{i}The crowd was still buzzing, the warmth of firelight dancing across their faces.{/i}"
    voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 1.ogg"
    male_tourist "Encore! Encore!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 1.ogg"
    female_tourist_1 "Please!! Pretty pleaaaseeee! I wasn’t looking!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 1.ogg"
    female_tourist_2 "That’s because you were too busy drooling over the shirtless guy and filming him instead of watching the fire!"
    voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 1.ogg"
    male_tourist_2 "One more! Burn it up again, fire dude!"
    narrator "{i}Cheers erupted. Phones lifted. Someone started a chant.{/i}"
    allChara "Isa pa! Isa pa! Isa pa!"
    narrator "{i}Isagani looked around, his skin glowing under the embers, sweat glistening across his collarbone. He still held the durian shake in one hand, which he finally set aside with a small grimace.{/i}"
    narrator "{i}He caught Liang’s eye—just a look—and stepped back into the center with that usual confident grin tugging at his lips.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 25.ogg"
    maja "Wow… Gani looks amazing."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.26.ogg"
    isagani "You want more?"
    voice "voice/VOICE LINES EXTRA/Female Tourist 3 Extra Lines/Female Tourist 3 Extra Line 1.ogg"
    female_tourist_3 "Yes!! Yes!!"
    narrator "{i}A fresh wave of cheers exploded like fireworks.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.27.ogg"
    isagani "Alright, alright! But this time… I need a volunteer."
    narrator "{i}Hands shot up. Mostly women. Some bouncing on their heels like overcaffeinated bunnies.{/i}"
    voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 2.ogg"
    female_tourist_1 "Me!! Me!! Oh dear gods, please pick me!!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 2.ogg"
    female_tourist_2 "Hey! Not so fast! I raised my hand first!!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 3 Extra Lines/Female Tourist 3 Extra Line 2.ogg"
    female_tourist_3 "He’s obviously going to pick me. You can all start crying now."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 48.ogg"
    liang "Ho-ho-ho. Merry Christmas to our brother Isagani."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 27.ogg"
    joonho "I mean… didn’t think he’d go full heartthrob. Kinda proud of the guy."
    narrator "{i}Isagani stood tall in the firelight, eyes scanning the crowd. The way it lit the angles of his jaw, the way he smirked at all the noise—he looked like something out of a movie.{/i}"
    narrator "{i}I swallowed hard before I could stop myself. My chest felt tight.{/i}"
    narrator "{i}It was stupid. So stupid. It’s not like I—{/i}"
    narrator "{i}Whatever. Calm yourself down, Chace.{/i}"
    narrator "{i}Maja nudged me from behind, her grin way too knowing.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 26.ogg"
    maja "Kuya Chace, go! Volunteer!"
    show chace SP1_shy
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.59.ogg"
    chace "Me?! No, I—I’m good back here. I’m part of the… moral support team."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 27.ogg"
    maja "Come on! Don’t be shy! Look, he’s scanning the crowd! He might be waiting for you."
    narrator "{i}I shrank slightly, stuffing both hands into the pockets of my swim trunks.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 49.ogg"
    liang "Chace, I think he’s lookin’ for someone specific, bro. Someone special. Better make a move before someone else does."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.60.ogg"
    chace "I… I’m not interested, Liang. I’m sure one of the screaming girls will get it."
    narrator "{i}It came out too fast. Too sharp. My voice cracked just slightly, that thin edge of something bitter slipping through. I hated how it sounded. I bit my tongue.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 50.ogg"
    liang "Dude. You’re, like… what’s the slang word in America? Joon-ho?"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 28.ogg"
    joonho "Jelly."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 51.ogg"
    liang "Yes! That’s it! You’re acting jelly, Chace."
    show chace SP1_angry
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.61.ogg"
    chace "I am SO NOT jelly, Liang!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 52.ogg"
    liang "Jelly jelly! Did someone call for peanut butter? Because someone’s jelly!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 29.ogg"
    joonho "Liang, stop teasing Chace."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 30.ogg"
    perla "Well if you’re not gonna do it, I will! Someone from the team has to represent!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 53.ogg"
    liang "Sis, read the room."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 31.ogg"
    perla "What? Why not, I need to represent our—oh…"
    narrator "{i}Perla blinked. Then slowly turned to look at me. Understanding bloomed on her face.{/i}"
    show perla S_wink
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 32.ogg"
    perla "Ohhh…. Chace, you need to volunteer."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 30.ogg"
    joonho "Yep. Speak now or forever sulk inside your hotel room."
    narrator "{i}He took a slow sip of the durian shake, winced instantly.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 31.ogg"
    joonho "Bleh. That’s a hate crime."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 28.ogg"
    maja "Kuya. Come on. Just raise your hand."
    show perla S_normal
    show chace SP1_shy
    narrator "{i}I looked up. Isagani was still searching the crowd… and for just a second, I could’ve sworn—he looked right at me.{/i}"
    narrator "{i}My pulse skipped. My heart slammed so hard it felt like a drumline.{/i}"
    narrator "{i}I could stay hidden. Let it pass. Let some tourist with a selfie stick claim the moment.{/i}"
    narrator "{i}Or—{/i}"
    narrator "{i}I could raise my hand.{/i}"
    show chace SP1_normal
    menu:
        "Volunteer.":
            $ isagani_rel += 1
            voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 3.ogg"
            female_tourist_1 "PICK ME!! PLEASE!! PLEASE!!"
            voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 3.ogg"
            female_tourist_2 "ME!! ME!!"
            voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 2.ogg"
            male_tourist "Choose my wife!! She loves danger!!"
            voice "voice/VOICE LINES EXTRA/Female Tourist 3 Extra Lines/Female Tourist 3 Extra Line 3.ogg"
            female_tourist_3 "IGNORE THEM—LOOK AT ME!! I’M YOUR DESTINY!!"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 32.ogg"
            joonho "Chace. He’s looking here now. Raise your hand."
            narrator "{i}I took a breath. Deep. Stupid. My hand went up before I could stop it.{/i}"
            narrator "{i}What am I doing. WHAT am I doing.{/i}"
            narrator "{i}The crowd didn’t notice me right away. But he did.{/i}"
            narrator "{i}Isagani’s eyes locked onto mine. He grinned.{/i}"
            narrator "{i}He held out a hand. I stood, legs full of static. Walked toward him. My ears burned.{/i}"
            narrator "{i}He guided me gently to a stool in the center of the circle. The crowd whooped and clapped, the firelight blazing brighter now.{/i}"
            show liang S_happy
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 54.ogg"
            liang "HE PICKED CHAAAAAACE!!"
            show maja S_happy
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 29.ogg"
            maja "YAAASSS KUYA CHACEEEE!!"
            voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 33.ogg"
            perla "AHHH!!! OMG!!!"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 33.ogg"
            joonho "groans* Can the three of you be quiet? They’re all looking at us."
            voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 2.ogg"
            male_tourist_2 "Aww. That’s too bad."
            voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 4.ogg"
            female_tourist_1 "NOOO!!!"
            voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 4.ogg"
            female_tourist_2 "Wait… he’s picking a guy? AHHHH!! OMG!! I LOVE IT!!"
            show liang S_normal
            show maja S_headband
            narrator "{i}I sat, heart racing. Isagani leaned close for a second, whispering just for me.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.28.ogg"
            isagani "You’re safe. Just trust me."
            show 61 at truecenter zorder 10 with dissolve
            narrator "{i}He stepped back. Torches lit. He started slow with graceful, measured spins. Then picked up speed. The flames whipped around him like dancing dragons.{/i}"
            narrator "{i}Then he stepped in close. Very close.{/i}"
            narrator "{i}A flame arced past my face—close enough to feel the heat kiss my cheek.{/i}"
            narrator "{i}I didn’t flinch. Couldn’t. My body refused to move.{/i}"
            narrator "{i}He circled me, fire surrounding us. His eyes never left mine.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.62.ogg"
            chace "Wow…"
            narrator "{i}I felt my face flush, my breath shaky.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.29.ogg"
            isagani "Still breathing?"
            narrator "{i}I nodded. Barely.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.63.ogg"
            chace "Y-Yeah…"
            narrator "{i}God help me. I’m so far gone.{/i}"
            narrator "{i}He kept dancing—longer this time. Showing off. Or maybe… performing for me.{/i}"
            narrator "{i}And then, finally, he stopped. The flames vanished with one last spinning flourish. Applause thundered.{/i}"
            hide 61 with dissolve
            show chace SP1_blush
            narrator "{i}He stepped forward again. Gently reached for my hand. I stood like in a trance until he led me back to my seat.{/i}"
            show maja S_happy
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 30.ogg"
            maja "KUYA CHACE. KUYA CHACEEEE."
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 55.ogg"
            liang "Did you enjoy it, Chace?! You look like you had fun!!"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 34.ogg"
            joonho "Will you all lower your voices? Some of the girls are glaring at us."
            narrator "{i}I sat down, dazed. My hands were shaking.{/i}"
            narrator "{i}And for one perfect moment—Isagani looked over his shoulder, still grinning.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.30.ogg"
            isagani "Thank you, Chace."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.64.ogg"
            chace "Thanks, Isagani."
            narrator "{i}He returned to the center, and the party continued.{/i}"
        "Don’t volunteer.":
            narrator "{i}I hesitated.{/i}"
            narrator "{i}Too long.{/i}"
            narrator "{i}A loud squeal came from the right side of the crowd as a girl jumped up and waved both arms.{/i}"
            voice "voice/VOICE LINES EXTRA/Female Tourist 3 Extra Lines/Female Tourist 3 Extra Line 4.ogg"
            female_tourist_3 "OH MY GOD ME ME ME YESSS!!!"
            narrator "{i}Isagani smiled. Warm. Polite. He nodded and gestured for her to come forward. The crowd erupted again.{/i}"
            narrator "{i}She rushed up, practically skipping, giggling nonstop. Sat in the center like she’d just won the lottery.{/i}"
            show chace SP1_sad
            narrator "{i}I stayed frozen where I was.{/i}"
            narrator "{i}He began the dance. The fire came alive again. His movements were as perfect as before—mesmerizing, wild, controlled.{/i}"
            voice "voice/VOICE LINES EXTRA/Female Tourist 3 Extra Lines/Female Tourist 3 Extra Line 5.ogg"
            female_tourist_3 "AHHH!!"
            voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 3.ogg"
            male_tourist "What a lucky girl."
            voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 3.ogg"
            male_tourist_2 "She’s so lucky to have such a view!"
            voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 5.ogg"
            female_tourist_1 "That should’ve been me! Pft!"
            voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 5.ogg"
            female_tourist_2 "Awww no fair!! Why does she get to have all the fun!"
            narrator "{i}Every time the flame whipped near her face, I imagined how it would’ve felt—if it were me. The warmth.{/i}"
            narrator "{i}His eyes locked on mine. That closeness.{/i}"
            narrator "{i}Joon-ho shrugged and looked at me.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 35.ogg"
            joonho "Regrets always come at the end, Chace."
            narrator "{i}Maja leaned in with a soft whisper.{/i}"
            show maja S_sad
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 31.ogg"
            maja "Kuya… I think he was hoping it’d be you."
            narrator "{i}My stomach twisted.{/i}"
            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 56.ogg"
            liang "Perla, do you think they sell JELLY sandwiches here?"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 32.ogg"
            maja "Pft—hahaha."
            narrator "{i}I groaned as Isagani finished the performance with a bright smile, the girl practically swooning. Everyone applauded.{/i}"
            show chace SP1_smile
            narrator "{i}And I did too. Quietly. Smiling. Pretending.{/i}"
            narrator "{i}Maybe next time I’ll be braver.{/i}"
    show maja S_headband
    show chace SP1_normal
    narrator "{i}The waves rolled in, dark and gentle, glowing faintly under the moonlight. The sky above was clear, stars scattered like silver dust.{/i}"
    voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 4.ogg"
    male_tourist_2 "THAT WAS INSAAAAANE!!!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 6.ogg"
    female_tourist_2 "MARRY ME, FIRE GOD!!"
    narrator "{i}The crowd was still buzzing when a new figure swaggered into the sound booth. It was a mascot. Of a squid.{/i}"
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show dj_lolzky regular at truecenter zorder 10
    with dissolve
    narrator "{i}His “tentacles” bobbed as he grabbed the mic.{/i}"
    dj_lolzky "BORACAY! ARE YOU ALIVE TONIGHT?!"
    narrator "{i}The beach erupted.{/i}"
    dj_lolzky "That’s what I’m talking about!!"
    narrator "{i}He pumped a tentacle into the air, lights flashing as bass thumped softly beneath his voice.{/i}"
    dj_lolzky "MERRY CHRISTMAS, everyone!! The fire may be out, but it’s time to HEAT UP THE DANCE FLOOR."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 34.ogg"
    perla "Wow!"
    dj_lolzky "PARTY! PARTY! PARTY!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 35.ogg"
    perla "Woo! Party! Party! Liang, let’s cheer!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 57.ogg"
    liang "Party! Party!"
    dj_lolzky "It’s time to turn UP! DJ LOLZKYYYY PUSITOY’s in the house—let’s make this Christmas beach party PUSIT-tively LEGENDARYYYY!!"
    hide white_overlay
    hide dj_lolzky
    with dissolve
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 36.ogg"
    joonho "Lolzky, huh? Weird name."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 58.ogg"
    liang "And Pusitoy!! I love it!! Look at that weird cute squid mascot hyping everyone up!!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 36.ogg"
    perla "Just so you know, Chace. Pusit is like, Tagalog for squid."
    narrator "{i}I nodded at Perla as the crowd screamed all over again, hands flying up as colored lights strobed across the beach. Tourists rushed back toward the sand, dancing, yelling about nonsense.{/i}"
    voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 4.ogg"
    male_tourist "Boracay is amazing!!"
    voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 5.ogg"
    male_tourist_2 "I know, man!! Even though I got lots of sunburn earlier, it was all worth it!!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 6.ogg"
    female_tourist_1 "Look at me!! I’m the dancing queen!!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 7.ogg"
    female_tourist_2 "Wait. Is the fire guy single? I-I’m just asking for a friend!"
    narrator "{i}Back by the edge of the circle, Isagani jogged out of the center, still glowing with heat and adrenaline.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.31.ogg"
    isagani "WHEW. That was a full cardio workout, bro!"
    narrator "{i}He high-fived Liang with a loud smack.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 59.ogg"
    liang "WOOHOO!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.32.ogg"
    isagani "Literally. My hair almost caught fire twice."
    narrator "{i}Without breaking stride, Isagani tossed his towel toward Joon-ho—who caught it with one hand and an unamused look.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 37.ogg"
    joonho "I didn’t think you were that popular with the ladies."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 37.ogg"
    perla "Me too!! You had a lot of fangirls back there, Isagani!"
    narrator "{i}He kept moving, playfully bumping shoulders with Maja and saluting Perla.{/i}"
    narrator "{i}And then, for just a second, his gaze drifted back—back to where I was sitting.{/i}"
    narrator "{i}My heart thudded harder. I didn’t move. I wasn’t sure I could.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.65.ogg"
    chace "You were amazing, Isagani. I-"
    narrator "{i}A phone buzzed faintly under the music. Coming from the seat next to me.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.66.ogg"
    chace "Joon-ho, I think your phone’s ringing?"
    narrator "{i}He glanced at it… then hit decline without a word. Weird.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 38.ogg"
    joonho "Don’t worry about it. It’s nothing."
    dj_lolzky "Did somebody say, OBSIDI4N?! Time to play their biggest tracks!"
    voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 5.ogg"
    male_tourist "Yeah!! I’d love that!!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 1 Extra Lines/Female Tourist 1 Extra Line 7.ogg"
    female_tourist_1 "Yes please!! OMG!!"
    dj_lolzky "Let’s play some Burnt Sky!! This one’s for those whose hearts were BROKEN!! The dance floor is yours!!"
    narrator "{i}The crowd started dancing.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 33.ogg"
    maja "So, kuya. Will you be joining us more now that your project is done?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.33.ogg"
    isagani "Or is Derek gonna yank you back to your cave?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.67.ogg"
    chace "Yeah! The Jenkins-Harper project is up and running so I’m officially free until Christmas. In fact, I’m free the entire night."
    dj_lolzky "PARTY!! PARTY!! PARTY!!"
    narrator "{i}The crowd continued dancing. I looked at Liang, who tapped me in my shoulder. Perla smiled at me as she danced.{/i}"
    return

# Extra scene 06.
label extra_poolside_eggnog:
    narrator "{i}We finished our iced teas. I watched Maja, Perla, Liang, and Isagani burst into giggles, kicking off their sandals and sprinting back toward the glowing pool like kids on summer break.{/i}"
    narrator "{i}The water of the pool rippled with color, reflecting the holiday lights like scattered stars.{/i}"
    narrator "{i}And for the first time in a week… I felt it.{/i}"
    narrator "{i}Finally. The Jenkins-Harper project was done. The pressure, the deadlines—gone. I could actually be here. I could spend the holidays with my sister.{/i}"
    narrator "{i}My thoughts drifted back to the States. Cold Decembers. Mom’s scratchy Christmas sweaters. Dad cursing under his breath as he fumbled with the stereo, only to play the same playlist we’d heard every year since I was little.{/i}"
    narrator "{i}And always—always—eggnog. Three mugs, extra nutmeg. The way they’d toast it with me.{/i}"
    narrator "{i}I found myself walking toward Bebot, who was still near the gazebo, currently locked in what appeared to be an enthusiastic one-sided conversation with Keef.{/i}"
    show bebot normal at right with dissolve
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 4.ogg"
    bebot "What does Santa use to sort out the good robots from the bad robots?"
    narrator "{i}Keef blinked, confused.{/i}"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 7.ogg"
    keef "What do you call them?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 5.ogg"
    bebot "The naughty byte list!"
    narrator "{i}Silence.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 6.ogg"
    bebot "Ho! Ho! Ho!"
    narrator "{i}Keef gave a half-smile that looked more like a grimace.{/i}"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 8.ogg"
    keef "…Right. Good one. A-Amazing joke."
    show bebot happy

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 7.ogg"
    bebot "Customer satisfaction is noted! Joke was effective! Thank you so much!"
    narrator "{i}Bebot's screen flickered briefly—probably recalibrating its humor settings.{/i}"

    show bebot normal
    narrator "{i}I stepped in, giving Keef a nod. He raised his now-empty iced tea in greeting.{/i}"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 9.ogg"
    keef "Hey. That iced tea hit the spot. I already finished mine."
    show chace SP1_normal at left with dissolve
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.68.ogg"
    chace "Hey Keef. I finished mine as well."
    narrator "{i}I took the glass from him, added mine, and handed both to Bebot, who accepted them with a cheerful beep.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.69.ogg"
    chace "Hey, Bebot. Got a question for you."
    narrator "{i}The bot’s head swiveled smoothly toward me, its LED eyes glowing a warm amber.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 8.ogg"
    bebot "Query acknowledged. How can I assist you, valued guest?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 9.ogg"
    bebot "I detect both you and Mr. Keef have finished your iced teas. Efficient hydration cycle complete!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.70.ogg"
    chace "Bebot, do you guys serve eggnog?"
    narrator "{i}Bebot paused. A soft whirring sound filled the gap—its processors probably flipping through seasonal menus.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 10.ogg"
    bebot "Holiday beverage request detected. Eggnog is available upon request from the bar lounge."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 11.ogg"
    bebot "Both traditional and non-alcoholic variants included. Would you like me to place an order?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.71.ogg"
    chace "Yeah. Two, please. One for me… and one for Maja."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 12.ogg"
    bebot "Understood! Two eggnogs. Placing the order now—on Mr. White Devil’s tab!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.72.ogg"
    chace "Wait—no, put it on my tab."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 13.ogg"
    bebot "Tab reassigned! Two eggnogs coming right up. It is my pleasure to serve!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 10.ogg"
    keef "Eggnog, huh? Man, that takes me back. Haven’t had that in years. Not since moving out here."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 11.ogg"
    keef "Used to be a tradition for me and my old folks back in Germany."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 12.ogg"
    keef "We used to have Schneewittchenkuchen—Snow White Cake. Cherry, chocolate, whipped cream—super sweet, totally worth the sugar crash."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.73.ogg"
    chace "Sounds awesome. Back in the States, we always had this weird family tradition—mom’d make these cinnamon rolls shaped like snowmen. Always fell apart, but we pretended they didn’t."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 14.ogg"
    bebot "Fascinating input, valued guest! Holiday customs vary greatly between nations, enhancing the global richness of the Christmas experience here in Hernan Resorts! Book your room now and get 20%% off!"
    show keef C_sad
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 13.ogg"
    keef "I hope I get to taste eggnog again. It’s been years. Kinda miss that nutmeg punch. Maybe soon."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.74.ogg"
    chace "Oh, would you want one, Mr. Keef? I can grab you a glass. My treat."
    show keef C_surprised
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 14.ogg"
    keef "Really, Chace? That’s… really kind of you, man."
    show keef C_normal
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 15.ogg"
    bebot "Would you like to adjust your order, sir?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.75.ogg"
    chace "Yeah. Make that three eggnogs, please."
    narrator "{i}Bebot beeped affirmatively, its LED eyes blinking like tiny Christmas lights.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 16.ogg"
    bebot "Order update confirmed! Three festive beverages in progress."
    narrator "{i}Then the idea hit me. I looked out toward the pool, where the others were still laughing, splashing, wrapped in glowing reflections of fairy lights.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.34.ogg"
    isagani "Here’s another one, Maja!"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 34.ogg"
    maja "Ah! Hey, Gani! Hahaha! Stop splashing!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.76.ogg"
    chace "Actually… scratch that. Let’s go big. Can I order eggnogs for our whole group? One for me, Maja, Isagani, Liang, Joon-ho, Perla and Mr. Keef."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 15.ogg"
    keef "Whoa, you sure? That’s a lot of nog."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.77.ogg"
    chace "It’s Christmas. Go big or go home, right?"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 16.ogg"
    keef "Can’t argue with that."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 17.ogg"
    bebot "Mass beverage upgrade detected! Requesting expanded service capacity. Initiating “Operation MegaNog.”"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 18.ogg"
    bebot "Stand by. Calling Receptionist Juan for beverage scaling protocol."
    narrator "{i}A cheerful jingle rang out as Bebot’s internal comms activated:{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 19.ogg"
    bebot "Calling… Calling… Establishing link with Holiday Beverage Supervisor…"
    show recep_juan smiling at midleft with dissolve
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 14.ogg"
    recep_juan "Hello. Hernan Resorts. This is Juan at the front desk. How may I help you?"
    narrator "{i}He popped up from behind the lobby bar in an oversized elf hat, a string of tinsel wrapped around his headset.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 15.ogg"
    recep_juan "Oh… You want a mass eggnog order?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.78.ogg"
    chace "Yeah. Oh I also have a request. Can you make the eggnog a little… Christmassy?"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 16.ogg"
    recep_juan "Christmassy, you say, sir? Say no more—Christmas is my middle name!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 20.ogg"
    bebot "Request acknowledged. Deployment in progress. Estimated delivery time: 30 minutes."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 21.ogg"
    bebot "Please note that delivery time is an estimate only and is not guaranteed due to potential order traffic. We thank you for your patience."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 17.ogg"
    keef "Man, I love this hotel."
    hide recep_juan with dissolve
    narrator "{i}After almost half an hour, Bebot returned, wheeling in a silver tray stacked high with frosty glasses—{/i}"
    narrator "{i}each filled with creamy, golden eggnog. A tiny bell jingled from his santa hat, and a faint trail of cinnamon-scented mist followed him like a perfume.{/i}"
    show bebot happy

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 22.ogg"
    bebot "Mission successful! Behold! Your holiday refreshments, enhanced with optimal visual Christmas aesthetics and seasonal charm!"
    narrator "{i}Each glass was cold to the touch, dusted generously with nutmeg, and topped with a swirl of whipped cream. Tiny candy cane stirrers hooked over the rims, and holly-shaped sugar decorations floated gently on top. A red satin ribbon had been tied around each glass stem.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.79.ogg"
    chace "Guys! Come here! I have a surprise for you!"

    show bebot normal
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 35.ogg"
    maja "OMG! It’s beautiful, kuya! What’s this?"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 38.ogg"
    perla "I don’t think I’ve ever seen a drink like this. This smells different from milktea."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.35.ogg"
    isagani "Bebot, did you make these yourself?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 23.ogg"
    bebot "Negative! I merely facilitated their timely construction through coordinated kitchen subroutines. Credit where credit is due - to Receptionist Juan and Mixology Assistant Hans."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.80.ogg"
    chace "It’s called eggnog. It’s a holiday tradition back in the States. Usually served cold or sometimes warm and made with milk, cream, sugar, and eggs. My parents used to add a lot of nutmeg."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.36.ogg"
    isagani "Really? You really put eggs in those drinks?"
    narrator "{i}Joon-ho wandered over last, lazily munching on something wrapped in paper.{/i}"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 18.ogg"
    keef "Wait… *sniffs* Is that… kimchi?"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 39.ogg"
    joonho "Yep. Want some, Keef?"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 19.ogg"
    keef "N-No thanks. Fermented cabbage isn’t really my thing."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 40.ogg"
    joonho "Nothing says “Merry Christmas” like a fermented cabbage kick to the teeth."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 60.ogg"
    liang "I dunno, boss. This is Boracay. We’re celebrating a Filipino beach Christmas—anything goes."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 37.ogg"
    maja "Wait, don’t get one yet, Gani! This drink is soooo festive. I need to take a pic of it and upload it to all my socials!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.37.ogg"
    isagani "Hurry up, Maja. I’m getting thirsty."
    narrator "{i}They all took a glass from Bebot’s tray, fingers brushing the cool glass. The cold creaminess met their lips, mingling with the bite of nutmeg and the soft sweetness of the holiday spices.{/i}"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 39.ogg"
    perla "Okay, this is amazing."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.38.ogg"
    isagani "No way. I thought eggnog was supposed to taste gross—like that durian shake earlier!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 61.ogg"
    liang "Hey! I already apologized for that!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 41.ogg"
    joonho "The eggnog is kind of comforting, actually."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 38.ogg"
    maja "I love it so much, kuya!! Thank you!!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.81.ogg"
    chace "Careful, Maja. You might spill it."
    show chace SP1_smile

    show keef C_smile
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 20.ogg"
    keef "Thanks, Chace. Really. This takes me back to my old place… way before I ever moved here."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.82.ogg"
    chace "Don’t mention it, Mr. Keef. Just glad we can share eggnog here."

    show chace SP1_normal
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 24.ogg"
    bebot "Ho! Ho! Ho! Merry Christmas! Ho! Ho! Ho!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.39.ogg"
    isagani "Merry Christmas, Bebot! Ho! Ho! Ho!"
    show keef C_normal
    hide bebot
    hide chace
    with dissolve
    return

# Extra scene 07.
label extra_crystal_cove_ride:
    narrator "{i}The laughter from the beach still echoed faintly behind me as I made my way back to our cottage. My skin was warm and sun-drenched, a thin layer of salt drying on my arms. I grabbed a cold milk tea from our cooler.{/i}"
    narrator "{i}The coolness was a quiet relief.{/i}"
    narrator "{i}Down the shaded path beside the cottage, I spotted Father Alon beneath a gently swaying palm tree—{/i}"
    narrator "{i}shirtless, damp from the sea, muscles gleaming in the light like something out of a tourist calendar. His muscles are making me a little jealous.{/i}"
    narrator "{i}Noel stood beside him, mid-gesture, arms animated as usual.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 1.ogg"
    noel "—the altar lights might flicker again if we don’t get the power stabilized before midnight. You know how temperamental the sockets are."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 9.ogg"
    amelia "Really? Oh no. That could be bad. Shouldn’t we do something about that, Father?"
    narrator "{i}I turned and caught sight of her.{/i}"
    show amelia regular at Position(xcenter=0.19, yalign=1.5, yoffset=60, zoom=0.9) with dissolve
    if met_amelia_at_airport:
        narrator "{i}Amelia. I’d seen her before. She was part of the choir that sang when I first arrived from the States.{/i}"
    narrator "{i}She wore a simple sundress now, with a scarf on her shoulders.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 1.ogg"
    alon "If I had a peso for every time those lights misbehaved, we’d have enough to build a second chapel. We’ll make it work. Midnight Mass won’t be canceled by a few stubborn wires."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 2.ogg"
    noel "I just don’t want it to short-circuit in the middle of “Gloria in Excelsis.”"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 2.ogg"
    alon "If they do, we keep singing. Candlelight and voices—that’s how the first Christmas was. No LEDs. No ceiling fans."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 3.ogg"
    alon "Sometimes God is testing us, by making us look for the silver lining even in the most dire of situations."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 4.ogg"
    alon "Romans 8:28. We know that all things work together for the good of those who love God."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 3.ogg"
    noel "Oh come on, Father. We can’t have no electricity during a mass. Think of the Christmas lights!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 10.ogg"
    amelia "Well… I agree with Father Alon. And besides, I think the flicker makes it feel more… nostalgic. Like we’re part of something older."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 5.ogg"
    alon "Precisely, Amelia."
    narrator "{i}Father Alon chuckled softly, folding his arms.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 6.ogg"
    alon "Are you still set on leading “O Holy Night” tonight for the Simbang Gabi?"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 11.ogg"
    amelia "If my voice holds out, Father. I’ve been drinking ginger tea and honey all day."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 12.ogg"
    amelia "But by the grace of God, I know I’m ready."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 4.ogg"
    noel "It’s a shame you wouldn’t be the lead singer for the Midnight Mass though."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 13.ogg"
    amelia "Eh. Let Luningning have the spotlight. She’s a very talented soul. She deserves it."
    voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 6.ogg"
    male_tourist "Miss Amelia!!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 14.ogg"
    amelia "Ah—speaking of souls, I think one’s calling me."
    narrator "{i}They turned to see a flustered male tourist in bright floral shorts waving at her from another cottage.{/i}"
    voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 7.ogg"
    male_tourist "Uh, Miss? Quick question—should I try the sisig or the adobo first? Or both?"
    voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 6.ogg"
    male_tourist_2 "We can’t decide! Please help us!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 15.ogg"
    amelia "groans* Duty calls."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 5.ogg"
    noel "Hahaha! Looks like you got your hands full."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 16.ogg"
    amelia "I know. They’ve been like that ever since we got here."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 7.ogg"
    alon "We understand, Amelia. We can talk later tonight. Please take care of the guests."
    narrator "{i}She gave a small bow.{/i}"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 17.ogg"
    amelia "Thank you, Father."
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 18.ogg"
    amelia "I’ll see you both tonight. Save me a seat near the front, Father."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 8.ogg"
    alon "Always. And Noel—make sure that tourist doesn’t try to bring food inside the chapel."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 6.ogg"
    noel "Um… Okay, Father. No promises, though."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 9.ogg"
    alon "sighs* Figures. Let’s just pray and hope for the best."
    narrator "{i}The woman walked off, gravel crunching beneath her sandals, her voice already lifting in friendly chatter as she guided the tourist.{/i}"
    hide amelia with dissolve
    narrator "{i}Noel turned to me.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 7.ogg"
    noel "Hey, Chace! Didn’t see you there!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.83.ogg"
    chace "Hey, Noel. Hello, Father Alon. Who was that, by the way?"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 10.ogg"
    alon "That’s Amelia. She used to be one of our choir’s lead singers."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 8.ogg"
    noel "She left a few years ago to sing full-time with her parents’ group—the Himig Bayanihan choir. But every Simbang Gabi, she comes back at least once to sing with us."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 11.ogg"
    alon "And Easter Sunday. She devotes the whole of Holy Week to the Lord... as we all should."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.84.ogg"
    chace "I saw Ms. Amelia at the airport. Their choir was performing when I arrived. Singing to arriving passengers."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 9.ogg"
    noel "Oh really? They do that every year. Mostly for OFWs coming home for Christmas. A way to welcome them back with warm music!"
    narrator "{i}Father Alon’s expression shifted. A thoughtful weight settled over him. He looked at me, then down, then back again.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 12.ogg"
    alon "Chace… About Mat— Sorry."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 13.ogg"
    alon "I mean... Maja. I wanted to talk about—"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.85.ogg"
    chace "Yes, Father?"
    narrator "{i}I looked up. His voice was steady, but there was a hesitation behind his eyes. Like he was choosing his words carefully.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 39.ogg"
    maja "IT’S HERE! IT’S HERE! OMG! OMG!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.40.ogg"
    isagani "CHAAAACE!! FATHER ALON!! NOEL!! THE BANANA BOAT’S HERE! THEY SAID WE ONLY GOT THIRTY MINUTES!!"
    narrator "{i}I turned just in time to see Isagani jogging barefoot down the path, hair still wet, eyes wide with excitement.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.86.ogg"
    chace "Banana boat? Oh you mean the boat that is shaped like a banana?"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 14.ogg"
    alon "Yes, Chace. It’s a long, inflatable yellow raft. They pull it behind a speedboat so you can bounce around and scream like you’re on a roller coaster."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 10.ogg"
    noel "BANANA BOAT!! YES!! LET’S GOOOO!"
    narrator "{i}Father Alon gave my shoulder a firm, fatherly pat.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 15.ogg"
    alon "We’ll talk after. Let’s enjoy the ride, son. Just don’t let Isagani convince you to stand up on it."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 11.ogg"
    noel "Seriously. I’ve seen people fly off like rag dolls!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.87.ogg"
    chace "Come on. I’ve never seen anyone actually fly off one. It’s easy. You just hang on."
    narrator "{i}We broke into a jog, laughter trailing behind us again. Milk tea in hand, salt in the air.{/i}"
    narrator "{i}We followed Isagani down the sandy slope. The golden sun sparkled off the water like shattered glass, and the breeze smelled like salt and store bought sunscreen.{/i}"
    narrator "{i}Isagani had a net bag slung over his shoulder and was already tossing us life jackets.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.41.ogg"
    isagani "Alright! Life jackets on, people! Safety first or no ride!"
    narrator "{i}He tossed one to Noel, who fumbled dramatically, then struck a heroic pose. Another went flying toward Joon-ho, who caught it without looking.{/i}"
    narrator "{i}I slipped mine on, buckled it shut—and then I saw it.{/i}"
    show bg banana_boat with dissolve
    show chace SP1_shocked
    narrator "{i}I stopped in my tracks.{/i}"
    narrator "{i}No. Absolutely not.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.88.ogg"
    chace "...That’s the banana boat?"
    narrator "{i}It obviously wasn’t a banana boat.{/i}"
    narrator "{i}It was a giant, inflatable roulette disc, half-submerged in the shallows like some neon cartoon-colored monstrosity someone dreamed up in a fever.{/i}"
    narrator "{i}The giant thing spun freely, the surf gently nudging it into lazy, unpredictable turns. It looked less like a water ride and more like a boss fight arena.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 16.ogg"
    alon "A bit… unusual for a banana boat."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.89.ogg"
    chace "T-THAT IS NOT A BANANA BOAT!!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 42.ogg"
    joonho "Look closer, Chace."
    narrator "{i}He jabbed a finger toward the pattern on the inflatable disc—tiny cartoon bananas printed between the handles, saying hello. Winking.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 43.ogg"
    joonho "See? Bananas. Banana boat."
    show chace SP1_scared
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.90.ogg"
    chace "T-that’s not how this works!! Just because it has banana print on it doesn’t make it a banana boat! That thing looks like a spinning death trap!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 44.ogg"
    joonho "A regular banana boat is boring. This is more fun."
    show maja S_smile
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 40.ogg"
    maja "Come on, Kuya Chace! It’ll be fun! Look—life vests, safety first! Please? For me?"
    narrator "{i}Her eyes sparkled. I groaned.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.91.ogg"
    chace "Ugh. F-Fine. Mr. Keef, you in?"
    show chace SP1_normal
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 21.ogg"
    keef "I don’t know, man. My upper-middle-age bones weren’t built for... whatever that thing is."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 12.ogg"
    noel "You survived the 2000s, Mr. Keef. You can survive this."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 22.ogg"
    keef "Noel, let the old father sit this one out."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 13.ogg"
    noel "What are you talking about, Mr. Keef? I’m a father too, y’know. If I can do it, so can you!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 23.ogg"
    keef "Noel, I might be old enough to be your father. We’re not the same."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 17.ogg"
    alon "I feel your pain. I fear I’m no longer in my prime years as well."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 18.ogg"
    alon "Although, I believe that every challenge is an opportunity to test one's physical limits, which, I remind you, God granted us for His glory."
    narrator "{i}Meanwhile, a buff islander in board shorts was already helping Liang and Perla into the outer handles.{/i}"
    narrator "{i}Perla was squealing. Liang was psyching himself up like he was about to fight in a street tournament.{/i}"
    ride_driver "Please take care. Mind your steps."
    show liang S_happy
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 62.ogg"
    liang "THIS IS BORACAY!!"
    show perla S_sad
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 40.ogg"
    perla "I can’t believe I let you talk me into doing this, Liang. Ugh. My husband never lets me ride any of these."
    narrator "{i}One by one, we climbed aboard the Floating Roulette of Doom, everyone grabbing a handle.{/i}"
    show perla S_normal
    show liang S_normal
    narrator "{i}Isagani took the spot near Father Alon. I took a spot beside Maja, who was practically vibrating with joy.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.42.ogg"
    isagani "I’ve never ridden anything like this before! This is going to be so EPIC!"
    show maja S_happy
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 41.ogg"
    maja "This is going to be SO much fun! Hold on tight, Kuya!"
    show chace SP1_scared
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.92.ogg"
    chace "I’m just so nervous. God, help me."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 42.ogg"
    maja "Me too. But I heard from some vlogs that this makes your heart race in the best way!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.93.ogg"
    chace "Really? This your first time?"
    show chace SP1_normal
    narrator "{i}She squeezed my arm, eyes glinting.{/i}"
    show maja S_smile
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 43.ogg"
    maja "Yup! First time ever on a banana boat! And I get to enjoy it while sitting next to you, Kuya. That’s a win-win for me."
    show chace SP1_smile
    narrator "{i}I tried to smile despite the dread brewing in my stomach.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.94.ogg"
    chace "Maja, this isn’t technically a banana boat, but… I’m happy you’re happy."
    show maja S_blush
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 44.ogg"
    maja "Joon-ho made all of this happen. He’s such a wonderful person, don’t you think?"
    narrator "{i}I smiled and nodded. Her energy was contagious. I was about to say something when a shadow loomed over me.{/i}"
    show chace SP1_normal
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 45.ogg"
    joonho "...Hey. Uh, Chace..."
    narrator "{i}He stood above me, fidgeting with his vest, looking anywhere but directly at me.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.95.ogg"
    chace "Yeah? What’s up?"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 46.ogg"
    joonho "Mind switching spots with me?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.96.ogg"
    chace "Huh? Oh—sure no prob. Do you wanna sit next to Maja?"
    show maja S_headband
    narrator "{i}A silence hung in the air. Maja tilted her head, curious.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 47.ogg"
    joonho "...Forget it."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.97.ogg"
    chace "What? No, I mean if you want my spot, it’s the least I can do, and—"
    narrator "{i}A loud voice cut through the moment.{/i}"
    ride_driver "Alright, listen up! Safety rules! Do NOT stand while we’re moving. Hold the handles at ALL times."
    narrator "{i}ALL times, okay?{/i}"
    ride_driver "If you fall, don’t panic—we’ll circle back immediately. No diving, no wrestling, and please… don’t try to surf the inflatable."
    ride_driver "Any questions?"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 19.ogg"
    alon "Will this be safe? This is actually the first time I’ve seen a banana boat that spins. A first for everything, I suppose."
    ride_driver "This isn’t a banana boat, Father. Might have given that away."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 20.ogg"
    alon "I thought we would be riding a calming banana boat. What in heaven’s name is this?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.98.ogg"
    chace "SEE?! I TOLD YOU THIS WASN’T A BANANA BOAT!!"
    narrator "{i}A few chuckles bubbled up from the group. I froze as the driver tightened the rope connected to the speedboat.{/i}"
    ride_driver "Alright! Everyone ready? This thing’s going to SPIN. Do NOT let go!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 48.ogg"
    joonho "Let’s do this."
    narrator "{i}He exhaled—and without another word, sat down beside me. I looked at Isagani, smiling at me while he was sitting beside Father Alon.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.43.ogg"
    isagani "Just hang tight, Chace. Also, remember. Don’t lock your arms. Stay loose. The ones who lock up are always the first to fly."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.99.ogg"
    chace "Y-Yeah, Isagani. G-Got it."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 63.ogg"
    liang "WE ARE READYYYY!!"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 14.ogg"
    noel "FULLY READY!!"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 45.ogg"
    maja "ALWAYS READYYYY!! LET’S GOOOOO!!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 24.ogg"
    keef "groans* I hope I don’t regret this. If I drown, bury me with my guitar."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 41.ogg"
    perla "At least we’re next to each other, Keef. Misery loves company."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.100.ogg"
    chace "Me too… I can’t believe I let this happen…"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 21.ogg"
    alon "Let’s all just pray we don’t all fall. Just grip the handles tight and you’ll be alright."
    narrator "{i}The rope went taut.{/i}"
    narrator "{i}A heartbeat. A silence.{/i}"
    ride_driver "Let’s go!!"
    narrator "{i}And then—{/i}"
    narrator "{i}The engine ROARED.{/i}"
    narrator "{i}It began.{/i}"
    narrator "{i}Oh God.{/i}"
    narrator "{i}The disc jolted, then began to rotate, slow at first—then faster. Faster.{/i}"
    narrator "{i}It was spinning. SPINNING.{/i}"
    narrator "{i}The sea blurred into sky and back again—blue on blue, slapping my vision in a whirl of motion sickness and adrenaline.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.101.ogg"
    chace "THIS IS BLASPHEMY!! THIS IS MADNESS!!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 64.ogg"
    liang "Madness? This is BORACAY!!"
    narrator "{i}Wind screamed past my ears like a hurricane. Salt sprayed into my mouth. The inflatable groaned beneath us, tilting, tilting—threatening betrayal at any second.{/i}"
    menu:
        "Hold on with everything you’ve got.":
            narrator "{i}My fingers clenched around the rubber handle like it was my last link here on Earth.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.102.ogg"
            chace "Okay. I’ve got this. I’ve got this."
        "Let go dramatically.":
            narrator "{i}I let go.{/i}"
            narrator "{i}On purpose. Maybe.{/i}"
            jump extra_crystal_cove_fall
    narrator "{i}Then I glanced to my left—{/i}"
    narrator "{i}Maja.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 46.ogg"
    maja "Calm down, kuya. Haha! You look terrified!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.103.ogg"
    chace "W-Why would I not be? I DON’T WANNA DIE!!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.44.ogg"
    isagani "Wooo! Chace, don’t worry! We’re all wearing life vests! It’s all good!"
    narrator "{i}I looked at Maja beside me.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.104.ogg"
    chace "Maja, just hang tight, alright? We need to—"
    narrator "{i}She was airborne.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 47.ogg"
    maja "AAAHHHH!!"
    narrator "{i}She cartwheeled off the edge like a glamorous water ballerina, arms flailing, disappearing into the ocean with a SPLUNK!{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.105.ogg"
    chace "NO!!!! MAJA!!! NO!!!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 49.ogg"
    joonho "Don’t be melodramatic, Chace. Seriously. She’s fine."
    narrator "{i}I didn’t even have time to process it before: WHOOSH.{/i}"
    narrator "{i}Keef was flying off the boat.{/i}"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 25.ogg"
    keef "AHHH!!!"
    narrator "{i}And then Perla.{/i}"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 42.ogg"
    perla "AHHH!! WHY DID I TRUST YOU, LIANGGGG—!!!"
    narrator "{i}She tumbled over sideways like a ragdoll tossed from a Ferris wheel.{/i}"
    narrator "{i}And then Liang flipped backwards—on purpose, I swear—arms up like an Olympic diver, yelling:{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 65.ogg"
    liang "FIVE STARS!! WAAAAHOOOOO!!"
    narrator "{i}SPLASH. SPLASH. SPLASH. SPLASH.{/i}"
    narrator "{i}I was next. I could feel it in my soul.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 50.ogg"
    joonho "Well, that’s four out."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 22.ogg"
    alon "That was… rather quick! Four people were thrown aboard already?!"
    narrator "{i}I looked sideways at Joon-ho. Still seated. Still stoic. Somehow unbothered, like this was a light jog.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.106.ogg"
    chace "Why are you not screaming?!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 51.ogg"
    joonho "Huh? Why would I? I’ve seen worse."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.45.ogg"
    isagani "Chace… You’re shaking."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 15.ogg"
    noel "Chill, man! Look at us! Still hanging on like champs!"
    narrator "{i}The boat turned again.{/i}"
    narrator "{i}The disc tilted and continued to spin.{/i}"
    narrator "{i}Harder. Faster.{/i}"
    ride_driver "Don’t worry! I’ll go back for the ones dropped! Hang on tight! Next turn’s a SHARP one! Don’t lean into the turn! Shift your weight the other way!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.46.ogg"
    isagani "We got this! No one’s falling off this time, right?!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.107.ogg"
    chace "AHHH!!! Speak for yourself, Isagani!! AHHHH!!"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 16.ogg"
    noel "No way, bro! We’re solid! This thing is our destiny now!"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 52.ogg"
    joonho "Pft. As if anyone will fall now."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 23.ogg"
    alon "If I fall, may the Lord receive me as He did Peter—though I’d prefer to skip the walking-on-water trial."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 17.ogg"
    noel "We got you, Father! Manifest those miracles, let’s go!!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.47.ogg"
    isagani "That’s the spirit, Noel!!"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 24.ogg"
    alon "Just hold on tight, sons. Make sure to shift your weight like I taught you."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.48.ogg"
    isagani "Got it, Father."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 25.ogg"
    alon "That’s my boy."
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 53.ogg"
    joonho "Make sure to focus on balance, everyone."
    narrator "{i}My brain was spinning as fast as the raft. My heart tried to beat its way out of my chest.{/i}"
    ride_driver "Here it comes!!"
    narrator "{i}Then—{/i}"
    narrator "{i}The driver spun the wheel hard.{/i}"
    narrator "{i}Whip-crack turn.{/i}"
    narrator "{i}The disc tilted, dragging us sideways like a record gone rogue.{/i}"
    menu:
        "Lean into the turn. Hold steady.":
            narrator "{i}I leaned into the turn. I held steady.{/i}"
            narrator "{i}Except—{/i}"
            narrator "{i}WHAM.{/i}"
            narrator "{i}The disc over-tilted. And my center of gravity vanished.{/i}"
            jump extra_crystal_cove_fall
        "Shift your weight away. Adjust your balance.":
            narrator "{i}I shifted my weight away from the turn, counterbalanced.{/i}"
            narrator "{i}My body slid half off the edge, but I hooked my ankle through the strap, pressed my shoulder against the vinyl, and held on.{/i}"
            voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 18.ogg"
            noel "AHHHH!!!"
            voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 26.ogg"
            alon "AHHHH!!"
            narrator "{i}The raft snapped back flat. I didn’t fly.{/i}"
            voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.49.ogg"
            isagani "WOOO!! Hahaha."
            narrator "{i}I looked up at the sky, feeling my heartbeat in my teeth, water in my ears, and victory in my lungs.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 54.ogg"
            joonho "Wait. Where’s Noel?"
            narrator "{i}Somewhere far behind us, I heard a spluttering cough and then—{/i}"
            voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 19.ogg"
            noel "Hahahaha! I’m okay!"
    narrator "{i}The driver leaned forward and cranked the wheel again—{/i}"
    narrator "{i}Hard.{/i}"
    narrator "{i}The disc tilted. Spun. WHIPPED.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.50.ogg"
    isagani "HANG ON, CHACE!"
    narrator "{i}Wind screamed past my ears. The horizon tilted. My arms trembled.{/i}"
    narrator "{i}The waves blurred into white streaks.{/i}"
    menu:
        "Lock my arms. Tight grip. Hold for dear life.":
            narrator "{i}I clamped down on the rubber handle with everything I had.{/i}"
            narrator "{i}White-knuckled. Legs braced. Teeth clenched.{/i}"
            narrator "{i}I was determined. Unmoving. A rock in the storm.{/i}"
            narrator "{i}But the disc jerked, and my body couldn’t follow. The sudden torque whipped me sideways{/i}"
            jump extra_crystal_cove_fall
        "Stay loose. Let my body move with the spinning. Focus on balance.":
            $ joonho_rel += 1
            $ isagani_rel += 1
            $ noel_rel += 1
            $ keef_rel += 1
            $ maja_rel += 1
            $ liang_rel += 1
            narrator "{i}I loosened my death grip—just a little—and let my body flow with the motion.{/i}"
            narrator "{i}Instead of fighting the spin, I moved with it, shifting my weight as the disc turned.{/i}"
            narrator "{i}My grip was still there, but my shoulders stayed relaxed. My legs counterbalanced the tilt, instinctively.{/i}"
    narrator "{i}And then—it stopped.{/i}"
    narrator "{i}Suddenly. Almost rudely. The once-screaming disc went still.{/i}"
    show chace SP1_shocked
    narrator "{i}We were left dizzy, soaked, and clinging to the sides like survivors of a shipwreck.{/i}"
    ride_driver "Is everyone alright?"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 55.ogg"
    joonho "We’re all still here."
    show chace SP1_smile
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.51.ogg"
    isagani "WOO!! NOBODY FELL! THAT’S WHAT I’M TALKING ABOUT! UNBREAKABLE, BABY!"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 27.ogg"
    alon "sighs* Isagani, my boy. That was… intense. My grip strength was definitely put to the test."
    narrator "{i}Father Alon, looking only mildly winded, patted Joon-ho and Isagani on their backs—clapping them with his big palms.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 28.ogg"
    alon "This makes me feel so young. I can feel the adrenaline, Joon-ho my boy. It’s better than my morning coffee!"
    ride_driver "Alright! We’ll go back for the others now—hold on."
    narrator "{i}The motor kicked back to life, jerking the disc into motion once more—thankfully, at a slow crawl.{/i}"
    narrator "{i}We drifted up to the splash zone.{/i}"
    narrator "{i}Floating in the water like a scattered deck of soaked playing cards were Maja, who had looped her arms around Noel’s neck, laughing.{/i}"
    narrator "{i}Keef, floating belly-up like an ancient sea creature. Perla, hanging onto a rope with one sandal gone.{/i}"
    narrator "{i}Liang, who was clinging to his sister.{/i}"
    narrator "{i}They climbed back aboard one by one—slippery, soaked, and still laughing.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.52.ogg"
    isagani "Are you guys alright?"
    show maja S_happy
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 48.ogg"
    maja "Hahaha! That was so fun!"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 20.ogg"
    noel "Maja, did you SEE me fly?! I did a double twist mid-air! Hahaha!"
    show perla S_sad
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 43.ogg"
    perla "Ugh. I nearly drank seawater!"
    show liang S_laugh
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 66.ogg"
    liang "WOO! I flipped three times! I’m basically an Olympic gymnast now! Take that, Joony!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 26.ogg"
    keef "I think I’m getting too old for this. Next time I’ll be staying on the shore. *chuckles*"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 67.ogg"
    liang "So who’s still on board, huh? Who survived the Wheel of Death?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 49.ogg"
    maja "Definitely not me! Hahaha!"
    narrator "{i}He pointed with a dripping finger.{/i}"
    show liang S_normal
    show maja S_headband
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 56.ogg"
    joonho "Me, Chace, Father Alon and then Isagani."
    show perla S_normal
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 44.ogg"
    perla "As expected of the White Devil."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 21.ogg"
    noel "Isagani and Father Alon? Of course. Have you SEEN their biceps?"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 29.ogg"
    alon "Did somebody say biceps, Noel my boy?"
    show chace SP1_blush
    narrator "{i}Both of them flexed subtly. I blushed, trying not to look at Isagani’s.{/i}"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 30.ogg"
    alon "The body is a temple. One must honor it—as we honor the Lord."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.53.ogg"
    isagani "Amen to that, Father."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 27.ogg"
    keef "But Chace though? No offense, but I didn’t see that coming."
    show chace SP1_angry
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.108.ogg"
    chace "Hey! What’s that supposed to mean?!"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 50.ogg"
    maja "Well, kuya... you do have those adorable noodle arms."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.109.ogg"
    chace "They're wiry!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.54.ogg"
    isagani "You hung in there, Chace. That’s what matters. Besides, they’re cute."
    show chace SP1_blush
    narrator "{i}My face burned hotter than the sun.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.110.ogg"
    chace "Um.. t-t-thanks… h-hehe…"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 57.ogg"
    joonho "You okay? You’re turning red."
    jump extra_crystal_cove_shore

label extra_crystal_cove_fall:
    narrator "{i}WHOOSH—{/i}"
    narrator "{i}The world flipped. I felt my body twist midair like a sock caught in a ceiling fan.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.111.ogg"
    chace "AHHHHH!!!"
    narrator "{i}SPLASH!{/i}"
    narrator "{i}Cold water punched me in the chest. For a second, all I saw were bubbles and light breaking through the waves like shards of glass.{/i}"
    narrator "{i}And just as suddenly, I bobbed back to the surface—thanks to the life vest strapped to my chest.{/i}"
    narrator "{i}Gasping, hair in my eyes, arms flailing for a second before instinct kicked in.{/i}"
    narrator "{i}I was floating. I was fine.{/i}"
    narrator "{i}I splashed the water out of my eyes and turned, just in time to see the Floating Roulette of Doom still spinning wildly in the distance, like some cursed playground ride gone berserk.{/i}"
    show chace SP1_laugh
    narrator "{i}I started laughing.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.112.ogg"
    chace "Hahaha! Oh man! That was fun."
    narrator "{i}The saltwater stung my lips, but I didn't care. The sun was hot on my face. The sea rocked me gently.{/i}"
    narrator "{i}And somewhere far away, I could hear Maja shouting gleefully across the waves.{/i}"
    show maja S_happy
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 51.ogg"
    maja "Kuya!! That was awesome!!"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.113.ogg"
    chace "We’re never trusting the White Devil’s idea of fun again!!"
    narrator "{i}After a few minutes, we were all picked up by the boat.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.55.ogg"
    isagani "Are you guys alright?"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.114.ogg"
    chace "Y-Yeah. I flew so hard I saw my whole life flash before my eyes..."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 52.ogg"
    maja "Hahaha! Did you see me and kuya fly, Gani?"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 22.ogg"
    noel "You guys looked like popcorn flying! Did you see me fly too?"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 31.ogg"
    alon "I haven't held on that tight since my seminary days at Carmelite Missionaries. Lord, test me not with circular inflatables ever again."
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 32.ogg"
    alon "But to be fair, I’ve never felt so young again. I can feel the adrenaline, Joon-ho my boy. It’s better than my morning coffee!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 28.ogg"
    keef "I swear I left my soul somewhere."

label extra_crystal_cove_shore:
    show perla S_sad
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 45.ogg"
    perla "Honestly, I just want this ride to be over."
    narrator "{i}Joon-ho turned to the driver.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 58.ogg"
    joonho "How much time do we have left?"
    ride_driver "Fifteen more minutes left, sir."
    show chace SP1_shocked
    show maja S_headband
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.115.ogg"
    chace "...Fifteen MINUTES?!"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 33.ogg"
    alon "Praise the Lord!"
    narrator "{i}Suddenly—VRRRMMM!!{/i}"
    show chace SP1_scared
    narrator "{i}The engine ROARED back to life. The rope yanked. The disc tilted.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 23.ogg"
    noel "YEAAAHHH!!"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 53.ogg"
    maja "AHHH!!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.56.ogg"
    isagani "EXTREEMEEE, BABY!!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 29.ogg"
    keef "Holy—"
    voice "voice/VOICE LINES EXTRA/Father Alon Extra Lines/Father Alon Extra Line 34.ogg"
    alon "EVERYONE GRAB A HANDLE!!"
    allChara "AHHHHH!!!"
    narrator "{i}The boat spun us around a few more times—one final, chaotic blur of wind, waves, and wild screaming—{/i}"
    narrator "{i}before finally slowing down and gliding back toward the shore. Drenched and dizzy, we stumbled off the inflatable.{/i}"
    show bg crystal_cove_beach with dissolve
    show chace SP1_smile
    show perla S_normal
    narrator "{i}But the fun wasn’t over.{/i}"
    narrator "{i}We kicked off our life jackets and dove straight back into the water. We swam, floated, and splashed around, letting the sea rinse off the adrenaline.{/i}"
    show chace SP1_normal
    narrator "{i}For a while, everything felt still.{/i}"
    $ rode_crystal_cove = True
    return

# Extra scene 08.
label extra_merry_go_round:
    narrator "{i}We continued to wrap.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 68.ogg"
    liang "Brother Isagani, can you pass me more tape? I just ran out."
    show isagani xmas_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.57.ogg"
    isagani "Here—heads up!"
    show liang santa_happy

    narrator "{i}He tossed it underhand. The roll of tape sailed over a stack of books and nearly hit a Santa hat before Liang caught it with a grin.{/i}"
    show chace xmas_angry

    narrator "{i}Meanwhile, I was elbow-deep in a snowdrift of shredded wrapping paper, tape dispenser clenched between my teeth, struggling to fold a gift box that refused to cooperate.{/i}"
    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 54.ogg"
    maja "Kuya! Look at this!"
    narrator "{i}I turned—and there she was, half-kneeling among the loads of presents, cradling something in her hands.{/i}"
    narrator "{i}It was small. Delicate. A miniature merry-go-round, painted in soft reds and golds. Tiny reindeer figures circled a fir tree at the center, and flecks of fake snow clung to the glass dome like winter breath.{/i}"
    show maja xmas_shy

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 55.ogg"
    maja "I think it’s broken—wait, no—!"
    narrator "{i}She flicked a switch at the base.{/i}"
    narrator "{i}The toy began to spin. Slowly at first. The reindeer started bobbing up and down, and then—faint, but clear—a soft, chiming melody floated out. A music box version of Toyland.{/i}"
    show maja xmas_happy

    narrator "{i}Her face lit up like it used to when we were kids. Not just smiling. Glowing.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 56.ogg"
    maja "Oh my god, it’s so beautiful…"
    narrator "{i}I made my way over to her, shifting through the mound of finished presents piled high like a fortress wall. Glittery gift bags peeked out from underneath Christmas-themed wrapping—red with gold stars, silver snowflakes, cartoon Santas grinning from all sides.{/i}"
    narrator "{i}The room smelled faintly of tape, peppermint lotion, and warm cardboard.{/i}"
    narrator "{i}I scooted closer, clearing space beside her.{/i}"
    show chace xmas_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.116.ogg"
    chace "A merry-go-round."
    show maja xmas_sad

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 57.ogg"
    maja "Remember when we used to look at Christmas toys like this? Back when… y’know."
    show chace xmas_sad

    narrator "{i}I nodded. Something caught in my throat, thick and sudden. I didn’t need her to finish the sentence.{/i}"
    narrator "{i}I remembered.{/i}"
    narrator "{i}Standing outside toy store windows with her, our faces pressed to the glass. The displays inside—{/i}"
    narrator "{i}miniature trains, spinning angels, mechanical snowmen—felt like magic we couldn’t touch.{/i}"
    narrator "{i}We didn’t have much back then. A few pesos from caroling, some donated food from church. Toys like these? They were dreams behind glass.{/i}"
    narrator "{i}I didn’t even realize I was holding my breath until Maja nudged my arm gently, her fingers brushing mine.{/i}"
    show maja xmas_normal

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 58.ogg"
    maja "Kuya? You okay?"
    show chace xmas_shy

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.117.ogg"
    chace "Y-Yeah. I’m fine. It’s a wonderful toy."
    narrator "{i}Isagani plopped down beside us, a red ribbon still tangled in his hair like a holiday halo.{/i}"
    show isagani xmas_happy

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.58.ogg"
    isagani "Whoa, that’s adorable. Looks like something out of a snow globe."
    narrator "{i}Liang peeked over our shoulders with a comical gasp.{/i}"
    show liang santa_shocked

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 69.ogg"
    liang "Is that a music box merry-go-round? Holy night, that’s amazing!"
    narrator "{i}Then Joon-ho quietly knelt beside me, peering down at the spinning reindeer.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 59.ogg"
    joonho "Does it still work?"
    narrator "{i}I nodded again, not trusting my voice.{/i}"
    narrator "{i}We all stared, caught in a rare, shared stillness. Just… listening.{/i}"
    show white xmas_smile

    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 60.ogg"
    joonho "Makes you feel like a kid again. Just for a second."
    show isagani xmas_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.59.ogg"
    isagani "Reminds me of yesterday. Of the spinning inflatable. When we-"
    show chace xmas_angry

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.118.ogg"
    chace "Ugh. Don’t remind me, Isagani. I hated it. Keef and I almost puked."
    show white xmas_smile

    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 61.ogg"
    joonho "Well, it’s better than building sandcastles. That’s for sure."
    show liang santa_laughing

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 70.ogg"
    liang "Hey! We had a blast building those sandcastles! Remember those, brother Isagani?"
    show isagani xmas_happy

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.60.ogg"
    isagani "Of course! How can I forget the Kastilyong Pasko! Drowned by a strong wave."
    show chace xmas_smile

    show white xmas_normal

    show maja xmas_sad

    narrator "{i}We all chuckled. But Maja wasn’t laughing. She was holding the merry-go-round close—her arms curled around it like it was fragile. Precious.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 59.ogg"
    maja "I wish we could keep it. It’s like holding Christmas in your hands."
    narrator "{i}Her fingers lingered at the base a second longer than they needed to. Her eyes kept flicking—once to the toy, once to the gift pile, and back again. She tried to set it down casually, but I saw the hesitation in her hands.{/i}"
    narrator "{i}Liang clapped his hands.{/i}"
    show liang santa_happy

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 71.ogg"
    liang "Alright, alright—moment’s over, elves! We’ve still got more wrapping to do. Santa’s Workshop waits for no one!"
    show white xmas_normal

    show isagani xmas_normal

    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 62.ogg"
    joonho "Let’s go. The sooner we wrap, the sooner we rest."
    show liang santa_normal

    show chace xmas_normal

    narrator "{i}Ring, ring.{/i}"
    narrator "{i}The ringtone broke through the room like a crack in the snow globe’s glass.{/i}"
    show chace xmas_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.119.ogg"
    chace "Oh. Joon-ho, looks like your phone’s ringing. Shouldn’t you—"
    narrator "{i}Before I could finish, he declined the call with one swift tap. No glance at the screen. No explanation.{/i}"
    show white xmas_angry

    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 63.ogg"
    joonho "It’s nothing. Let’s get back to it."
    show liang santa_shocked

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 72.ogg"
    liang "I-It’s just nothing! Come on, elves! Chop chop!"
    show isagani xmas_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.61.ogg"
    isagani "If you say so. Let’s continue wrapping some presents, Joon-ho brother! I’ll help you with the ribbons."
    narrator "{i}He threw a hand around Joon-ho’s shoulder. Joon-ho didn’t react.{/i}"
    show isagani xmas_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.62.ogg"
    isagani "What about you, Chace? Need a hand?"
    show chace xmas_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.120.ogg"
    chace "Don’t worry, Isagani. Maja’s helping me. Thanks for offering, though."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.63.ogg"
    isagani "Oh really? Great. Then I’ll stick with Joon-ho."
    show chace xmas_normal

    show isagani xmas_normal

    show white xmas_normal

    show liang santa_normal

    narrator "{i}Maja hesitated. She looked down at the merry-go-round one last time. Then, with almost reverent care, she set it gently on top of a pile of presents.{/i}"
    narrator "{i}I watched her. Part of me wanted to grab the toy and give it to her. Just give her this one thing. But… it wasn’t mine to give. It belonged to the kids. Joon-ho had bought it for them, all of them.{/i}"
    narrator "{i}Should I convince her to ask Joon-ho for it? It’s just one toy. There are hundreds of other toys around.{/i}"
    narrator "{i}Sacks of them surround us.{/i}"
    narrator "{i}Or should I just try to take her mind off of the toy? I mean, it’s just a toy, right?{/i}"
    menu:
        "Take Maja’s mind off of the toy. Let the kids have it.":
            narrator "{i}I scooted closer, nudging her gently with my shoulder.{/i}"
            show chace xmas_smile

            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.121.ogg"
            chace "Hey… you still remember how we used to make our own toys out of bottle caps and twigs?"
            show maja xmas_smile

            narrator "{i}She smiled at me.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 60.ogg"
            maja "We even made a cardboard oven once."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.122.ogg"
            chace "Yeah. You “cooked” bottle caps in it and fed them to me."
            show maja xmas_happy

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 61.ogg"
            maja "Haha! You hated it, kuya. You said it tasted like rubber."
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.123.ogg"
            chace "And steel, Maja. Rubber and steel."

            show chace xmas_normal

            show maja xmas_normal
        "Convince Maja to ask Joon-ho for the toy.":
            $ maja_rel += 1
            $ joonho_rel += 1
            $ majho_rel += 1
            $ merry_unlocked = True
            narrator "{i}She was still staring at the merry-go-round, fingers hovering just above the base like she was afraid touching it again would make it vanish.{/i}"
            narrator "{i}I leaned in, lowering my voice to something just above a whisper.{/i}"
            show chace xmas_smile

            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.124.ogg"
            chace "Hey. You really like it, huh?"
            narrator "{i}She gave a small nod, almost embarrassed.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.125.ogg"
            chace "Maybe you should ask Joon-ho. It’s just one toy. I’m sure he won’t mind."
            show maja xmas_shy

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 62.ogg"
            maja "What? No! It’s supposed to be for the kids!"
            narrator "{i}I nodded.{/i}"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.126.ogg"
            chace "I mean… sure. But you’ve been staring at it for ten minutes straight. Come on. Look around. He brought, like, ten sacks of toys. Maybe fifteen. One merry-go-round won’t break Santa Liang’s budget."
            show maja xmas_annoyed

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 63.ogg"
            maja "Hey, I haven’t been staring that long!"
            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.127.ogg"
            chace "Go on. Just ask. Worst case? He says no. Best case? You get to keep it."
            show maja xmas_sad

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 64.ogg"
            maja "Joon-ho already did so much. I mean, he’s the one paying for most of this trip. The hotel, the food… I don’t wanna seem ungrateful."
            show chace xmas_smile

            voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.128.ogg"
            chace "You’re not. You’re just asking. That’s all."
            show chace xmas_normal

            narrator "{i}She hesitated, then stood up and brushed the creases from her Christmas skirt. Took a breath. Walked across the room.{/i}"
            show white xmas_angry

            narrator "{i}Joon-ho was crouched near Isagani, laser-focused on a tangled mess of ribbon. His brow was furrowed in that usual permanent scowl of concentration.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 64.ogg"
            joonho "Hey, brother Isagani, do you think this ribbon works better with the snowman print or the reindeer?"
            show maja xmas_shy
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 65.ogg"
            maja "Um… Joon-ho?"
            narrator "{i}His head didn’t jerk up. Just a slow turn{/i}"
            show white xmas_normal

            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 65.ogg"
            joonho "Yeah, Maja?"
            narrator "{i}She fiddled with her fingers.{/i}"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 66.ogg"
            maja "That music box. The merry-go-round one. I know everything’s meant for the kids, and I don’t want to take anything from them but… I was wondering…"
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 67.ogg"
            maja "I was wondering… Could I maybe, um—keep it?"
            narrator "{i}The room stilled. Isagani blinked and looked between them.{/i}"
            narrator "{i}Joon-ho didn’t answer right away.{/i}"
            narrator "{i}He stared at her. Blinked once. Then twice.{/i}"
            narrator "{i}Then— He stood up too fast and hit his knee on the frame of the bed.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 66.ogg"
            joonho "Gh—!"
            show maja xmas_sad

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 68.ogg"
            maja "Oh my goodness! Are you okay, Joon-ho?"
            show white xmas_shy
            narrator "{i}He nodded. Then stood there—rigid as a marble statue, eyes anywhere but on her.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 67.ogg"
            joonho "It’s yours."
            show maja xmas_happy

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 69.ogg"
            maja "Really, Joon-ho?!"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 68.ogg"
            joonho "Yeah. Sure. You can… you can have it. Whatever. I mean."
            narrator "{i}He crossed the room. Grabbed the merry-go-round from the shelf where it had been waiting. The little red-and-gold toy was still softly humming, the tiny reindeer still bobbling in their endless loop.{/i}"
            narrator "{i}He stood in front of her, both hands wrapped around the delicate base. Rain tapped against the window behind him, soft and steady—drawing silvery veins across the glass.{/i}"
            narrator "{i}The light of the reindeer caught in the curves of the toy, reflecting off Joon-ho’s arms—tense, but steady.{/i}"
            show white xmas_blush
            show 62 at truecenter zorder 10 with dissolve
            narrator "{i}He held it out to her.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 69.ogg"
            joonho "Here. It’s yours. Take it."
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 70.ogg"
            maja "Are you sure, Joon-ho? What about the kids? They might-"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 70.ogg"
            joonho "They’ll be fine… Honestly, I might’ve bought too much anyway."
            narrator "{i}The music box’s tune filled the air again. “Toyland,” faint and dreamy. It mixed with the sound of the downpout of rain and the soft hum of the airconditioning system.{/i}"
            play sound thunder
            narrator "{i}The storm growled outside, low and long.{/i}"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 71.ogg"
            joonho "You can have it. W-whatever."
            narrator "{i}Her fingers touched his as she took the toy. He flinched slightly, but didn’t move away.{/i}"
            narrator "{i}She smiled at him.{/i}"
            hide 62 with dissolve
            show maja xmas_smile
            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 71.ogg"
            maja "Thank you so much, Joon-ho."
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 72.ogg"
            joonho "D-don’t worry about it."
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 73.ogg"
            joonho "You, um… like the toy?"
            show maja xmas_happy

            voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 72.ogg"
            maja "Of course! Just listen to its sound! It’s just so cuteee! Very Christmassy! It reminds me why I love Christmas so much!"
            voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 74.ogg"
            joonho "That’s cool. Me too.. Umm… I like *coughs* Christmas as well…"
            narrator "{i}He turned before she could say more. Went back to his pile of wrapping like nothing happened.{/i}"
            show liang santa_shocked

            voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 73.ogg"
            liang "Huh? Well, that was awkward. You alright, boss?"
            show white xmas_normal
            show maja xmas_normal
    narrator "{i}Liang clapped his hands again, dragging a fresh roll of shiny red wrapping paper like it was a medieval scroll.{/i}"
    show liang santa_laughing

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 74.ogg"
    liang "Alright, enough dawdling! Back to work, my little elves! Santa’s workshop stops for no one—not even cute moments and accidental love confessions!"
    narrator "{i}He winked dramatically in Joon-ho’s direction. Joon-ho didn’t look up.{/i}"
    show isagani xmas_angry

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.64.ogg"
    isagani "Liang, I swear—how many more gifts do we need to wrap?"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 75.ogg"
    liang "HO HO HO! Enough to keep you busy 'til next Christmas, Gani-boy the red nosed reindeer!"
    narrator "{i}Groans echoed around the room, followed by the rustle of more paper, the squeak of scissors, and the soft crinkle of tape being yanked too hard.{/i}"
    show chace xmas_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.129.ogg"
    chace "AHHH!"
    narrator "{i}Isagani’s head jerked up from where he and Joon-ho were huddled over a box.{/i}"
    show isagani xmas_sad

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.65.ogg"
    isagani "Chace?! Are you okay?"
    show chace xmas_shy

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.130.ogg"
    chace "Y-Yeah I’m fine… Almost cut my finger, though. Paper cut. *nervous chuckle*"
    show liang santa_normal

    play sound thunder
    show chace xmas_sad

    narrator "{i}Outside, the rain had picked up—harder now, urgent. I turned toward the window.{/i}"
    narrator "{i}The beach was swallowed by grey. The waves had grown wild and angry, crashing against the shore in heaving rolls of foam and fury.{/i}"
    narrator "{i}The coconut trees bent under the weight of the storm, their silhouettes sharp against the slate sky, shaking violently like they were trying to tear themselves from the ground.{/i}"
    narrator "{i}I hoped that this will end soon…{/i}"
    show chace xmas_smile

    show isagani xmas_smile

    narrator "{i}I looked up—and there was Isagani, watching me from across the room. He smiled at me. I smiled back.{/i}"
    narrator "{i}Just a flicker.{/i}"

    show chace xmas_normal
    show isagani xmas_normal
    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 73.ogg"
    maja "Kuya? Can you pass me the candy cane wrappers?"
    narrator "{i}I blinked out of the window’s grip. Turned back toward the others, the safety of fluorescent light and messy bedsheets with scattered gift wrappers and towers of ribbon.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.131.ogg"
    chace "Sure. Coming, Maja."
    narrator "{i}I stepped over a pile of plushies and ducked past a stack of gift boxes, candy cane wrappers in hand.{/i}"
    narrator "{i}Behind me, the storm kept pounding.{/i}"
    show chace xmas_normal

    show isagani xmas_normal

    show maja xmas_normal

    show white xmas_normal

    show liang santa_normal

    return

# Extra scene 09.
label extra_christmas_jokes:
    narrator "{i}The storm roared louder, hurling wind and water against the hotel windows. Some of the kids screamed—not scared, but excited, like the typhoon was just another part of the holiday games.{/i}"
    show chace cosplay_smile

    narrator "{i}I felt happy. I wasn’t able to do stuff like this back at the States. I’ve never helped kids before. It felt nice, being a part of their holidays. To do this before Christmas.{/i}"
    narrator "{i}I looked over to where Isagani was still showing off to Father Alon and the kids, flexing dramatically like a local superhero.{/i}"
    narrator "{i}He caught me watching. He gave me a cheeky salute with a candy cane.{/i}"
    show chace cosplay_blush

    narrator "{i}I swallowed back a smile. Calm down, Chace. You’re not in a shoujo anime.{/i}"
    narrator "{i}Just then, the receptionist emerged from the hallway with an umbrella under one arm and a giant tupperware in the other.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 17.ogg"
    recep_juan "Hello, everyone! I hope you’re all having a wonderful rainy day!"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 18.ogg"
    recep_juan "Do you guys want more pancit? We still have some in the back!"
    show chace cosplay_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.132.ogg"
    chace "Oh—thank you, but I think I’m good for now."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 19.ogg"
    recep_juan "Oh, are you sure? We have more in the back you know! Our chef is over there, handing over some pancit."
    narrator "{i}He waved at the older guy giving pancit to the little kids.{/i}"
    voice "voice/VOICE LINES EXTRA/Chef Extra Lines/Chef Extra Line 1.ogg"
    chef "Hey! All of you better eat, okay?"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 20.ogg"
    recep_juan "Don’t be too rough on them!"
    voice "voice/VOICE LINES EXTRA/Chef Extra Lines/Chef Extra Line 2.ogg"
    chef "Yeah yeah. Don’t worry!"
    narrator "{i}He then went to another group of kids. The receptionist then turned to Bebot.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 21.ogg"
    recep_juan "Oh I see that you’re enjoying Bebot’s jokes!"
    show chace cosplay_shy

    narrator "{i}I scratched my head. Noel stifled a laugh.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 24.ogg"
    noel "Yeah. Very much. *dryly*"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 22.ogg"
    recep_juan "You’d be pleased to hear that Bebot has a special Christmas Joke Mode. We had that installed from Hotel Hernan branch in Makati last year ."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 30.ogg"
    keef "Oh. You don’t say."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 23.ogg"
    recep_juan "Bebot, activate Christmas Joke Mode. Now."
    show bebot happy

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 25.ogg"
    bebot "Precisely! Initializing festive humor program. Activating Christmas Joke Mode. Ho ho ho!"
    narrator "{i}It’s screen showed an animated gif of a snowman’s face.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 26.ogg"
    bebot "Why did the parol glow brighter than the Christmas tree? Because it had a light personality!"

    show bebot normal
    show chace cosplay_normal

    show perla cosplay_annoyed

    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 25.ogg"
    noel "…That’s not even a pun."
    menu:
        "I’ve had enough.":
            jump extra_christmas_jokes_stop
        "Continue, Bebot.":
            pass
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 27.ogg"
    bebot "Why did the two turtle doves break up? Because one of them flew to Singapore for hawker food and never came back."
    show perla cosplay_surprised

    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 46.ogg"
    perla "Huh? What’s hawker food?"
    show chace cosplay_happy

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.133.ogg"
    chace "Oh! It’s basically like Southeast Asian street food! Super cheap but super good. You’ve got stalls lined up with things like Hainanese—"
    show chace cosplay_shy

    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 26.ogg"
    noel "Chace, let the poor thing continue."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 28.ogg"
    bebot "Affirmative. Initiating Joke Number Three."
    narrator "{i}The robot does a stiff, squeaky spin—arms flaring out like it’s about to perform a ballet. Instead, it freezes dramatically.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 24.ogg"
    recep_juan "Um… It’s just loading. Please wait, valued guests."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 29.ogg"
    bebot "What did the three French hens say when they joined a K-pop group?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 30.ogg"
    bebot "We’re not chicks anymore… we’re CHIC."
    play sound thunder
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 25.ogg"
    recep_juan "…"
    show chace cosplay_angry

    show perla cosplay_rolled_eyes

    narrator "{i}Yikes.{/i}"
    menu:
        "I’ve had enough.":
            jump extra_christmas_jokes_stop
        "Continue, Bebot.":
            pass
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 31.ogg"
    bebot "Knock knock."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 31.ogg"
    keef "Um… who’s there?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 32.ogg"
    bebot "Four calling birds"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 32.ogg"
    keef "Four calling birds who?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 33.ogg"
    bebot "Four calling birds because they have unlimited calls to all networks!"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 26.ogg"
    recep_juan "…"
    show chace cosplay_normal

    show perla cosplay_normal

    narrator "{i}Noel scratched his head, his Svante cosplay cape fluttering as he looked from me, and Perla to Keef, searching for a lifeline.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 27.ogg"
    noel "Should we, uh... get going, guys?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 34.ogg"
    bebot "Initiating joke number five! Are we feeling the holiday cheer?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 35.ogg"
    bebot "Why did the five golden rings get confiscated at airport security? Because they were too extra for budget airlines."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 27.ogg"
    recep_juan "Umm… Next joke, Bebot! Please."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 36.ogg"
    bebot "Certainly! Let’s fast forward to the sixth joke!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 37.ogg"
    bebot "What did the six geese a-laying do in Manila traffic? They laid down... in defeat."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 28.ogg"
    noel "Manila? We haven’t even been to Manila."
    show chace cosplay_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.134.ogg"
    chace "Really? You guys haven’t been to Manla?"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 33.ogg"
    keef "I have. But it’s been years. A decade, I think. I remember it being... noisy. And sticky."
    show perla cosplay_happy

    show chace cosplay_smile

    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 47.ogg"
    perla "Well, I’m happy you’ve stayed here, Keef. As for me, I’ve never gone. I’m a province girl, through and through."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 48.ogg"
    perla "I was born here. That’s why me and Jejomar are raising our family here."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 34.ogg"
    keef "That’s admirable, Perla. You really hold it down. The city could learn something from you and your husband."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 29.ogg"
    noel "Yeah, seriously, starting a family here is the best thing ever! Because you—"
    show perla cosplay_surprised

    show chace cosplay_shocked

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 38.ogg"
    bebot "Dear guest, please do not interrupt while I’m telling the funny joke."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 30.ogg"
    noel "Oh… sorry? I guess. Geez, you’re more demanding than my wife."
    narrator "{i}The energetic receptionist, Juan, adjusted his Christmas elf hat, the puffball bobbing as he chuckled nervously.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 28.ogg"
    recep_juan "chuckling nervously* Haha… Bebot gets a little sensitive about his comedy programming. He's part of Hotel Hernan’s hospitality AI upgrade. Very... passionate about his craft."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 39.ogg"
    bebot "Hospitality is my protocol. Laughter is my mission."
    menu:
        "I’ve had enough.":
            jump extra_christmas_jokes_stop
        "Continue, Bebot.":
            pass
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 40.ogg"
    bebot "Knock knock. Knock knock!"
    show chace cosplay_smile

    show perla cosplay_normal

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.135.ogg"
    chace "You know what? Sure. Let’s roll with it. Who’s there, Bebot?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 41.ogg"
    bebot "Seven silver swans a-swimming."
    show chace cosplay_shy

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.136.ogg"
    chace "That sounds like a mouthful. Seven silver swans a-swimming who?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 42.ogg"
    bebot "Seven silver swans a-swimming here in the tropical beaches of Boracay! Courtesy of Hernan Resorts! Experience Christmas magic with sand between your toes! Book your room now and get 20%% off!"
    show chace cosplay_shocked

    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 35.ogg"
    keef "…Was that a joke or a statement?"
    narrator "{i}Bebot swung it’s robotic arms in delight.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 43.ogg"
    bebot "Why did the eight maids a-milking quit their job?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 44.ogg"
    bebot "Because the carabao unionized and relocated overseas to become OFWs!"
    show chace cosplay_angry

    show perla cosplay_rolled_eyes

    narrator "{i}Silence.{/i}"
    menu:
        "I’ve had enough.":
            jump extra_christmas_jokes_stop
        "Continue, Bebot.":
            pass
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 45.ogg"
    bebot "What were the nine ladies dancing to?"
    show perla cosplay_normal

    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 49.ogg"
    perla "What were they dancing to, Bebot?"
    narrator "{i}There was a long pause. Bebot’s LED screen froze—an animatronic Santa hat glitch-looped on his display.{/i}"
    narrator "{i}The room grew still, the storm tapping against the windows like an impatient audience.{/i}"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 46.ogg"
    bebot "They were dancing to... INSERT TRENDING FEMALE ARTIST HERE’s new hit... INSERT TRENDING SONG TITLE HERE."
    show perla cosplay_surprised

    show chace cosplay_shocked

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 47.ogg"
    bebot "ERROR. Connection to internet: lost. Unable to retrieve the trending songs list. Reconnecting…"
    narrator "{i}Reconnecting…{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 31.ogg"
    noel "groans*"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 29.ogg"
    recep_juan "Oh! Oh dear, there’s probably a connection issue. I’ll get the Wi-Fi reset. Bebot gets a little dramatic when he's offline. Let’s keep the show going, ha ha!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 48.ogg"
    bebot "Precisely! Continuing laughter protocol! HO! HO! HO!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 36.ogg"
    keef "Just get it over with, man."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 49.ogg"
    bebot "Why were ten lords a-leaping banned from the mall?"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 32.ogg"
    noel "Why?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 50.ogg"
    bebot "Because they wouldn’t stop leaping to conclusions… at the food court."
    show chace cosplay_normal

    show perla cosplay_annoyed

    narrator "{i}A long silence followed. Someone coughed in the background. A child sneezed in the distance.{/i}"
    princess "ACHOOO!!"
    stanislaw "Bless you, Princess."
    princess "Hmph. I’m fine. Let’s continue playing!"
    stanislaw "Guys, the game is on! RUN!! Princess is IT!"
    menu:
        "I’ve had enough.":
            jump extra_christmas_jokes_stop
        "Continue, Bebot.":
            $ noel_rel += 1
            $ keef_rel += 1
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 51.ogg"
    bebot "On the eleventh day of Christmas my true love robot gave to meeee!"
    show chace cosplay_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.137.ogg"
    chace "Well, technically robots can’t feel love unless they’re—"
    show chace cosplay_shy

    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 33.ogg"
    noel "Chace, please, just let him finish."
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 52.ogg"
    bebot "Eleven pipers piping in a jeepney! With the help of a bluetooth speaker!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 37.ogg"
    keef "Let’s just keep it moving, Bebot. What’s the next joke?"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 53.ogg"
    bebot "On the twelfth day of Christmas my true love robot gave to meeee!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 54.ogg"
    bebot "Twelve drummers drumming! But they got rejected from the barangay parade! I wonder why!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 55.ogg"
    bebot "They had no permit. And their drums were tupperware."
    show chace cosplay_angry

    show perla cosplay_rolled_eyes

    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 34.ogg"
    noel "…"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 50.ogg"
    perla "…"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 38.ogg"
    keef "…"
    show bebot happy

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 56.ogg"
    bebot "THAT CONCLUDES MY HOLIDAY HUMOR PACKAGE!—VERSION 12.0! MAY YOUR TWELVE DAYS OF CHRISTMAS BE FILLED WITH JOY , JOKES AND FUN TIMES WITH FAMILY!"
    narrator "{i}Bebot did a robotic twirl, ending in a stiff jazz-hands pose—his LED eyes blinking in sync like fairy lights.{/i}"
    narrator "{i}The receptionist burst into an enthusiastic jig, the bell on his hat chiming as he spun once before striking a star-shaped pose with both hands in the air.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 30.ogg"
    recep_juan "MERRY CHRISTMAS!!"
    show chace cosplay_happy

    show perla cosplay_happy

    narrator "{i}We clapped. Loudly. Partly out of politeness. Mostly because it was finally over.{/i}"

    show bebot normal
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 35.ogg"
    noel "YEY!!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 51.ogg"
    perla "HOORAY!!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 39.ogg"
    keef "Wonderful. Absolutely wonderful. A life-altering experience. I’ve never experienced anything quite like that. And I hope I never do again."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 31.ogg"
    recep_juan "I’m so glad you enjoyed it! I thought you all hated it! I got nervous since all of you weren’t laughing!"
    show chace cosplay_happy2

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.138.ogg"
    chace "WOO!! BEBOT YOU’RE A COMEDY ICON!! ENCORE! EN—"
    show chace cosplay_shocked

    narrator "{i}Noel grabbed my sleeve.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 36.ogg"
    noel "Don’t ask for an encore, Chace."
    jump extra_christmas_jokes_finish

label extra_christmas_jokes_stop:
    show chace cosplay_normal

    show perla cosplay_normal

    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 57.ogg"
    bebot "Christmas Joke Mode deactivated. Returning to default operational settings."
    narrator "{i}A short mechanical whir. Then silence.{/i}"
    narrator "{i}Noel tried not to laugh, but a snort escaped.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 37.ogg"
    noel "Praise the storm gods… it’s over."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 40.ogg"
    keef "Honestly, thank you, Chace."

label extra_christmas_jokes_finish:
    narrator "{i}The receptionist let out a very jolly belly laugh as he backed towards the hallway. The bell on his hat chiming once again.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 32.ogg"
    recep_juan "Alright, sirs and mams. I gotta go check the sound system. I better go make sure everything’s up and running."
    narrator "{i}He gave a wave, the bell on his hat giving one last festive chime before he disappeared around the corner.{/i}"
    show perla cosplay_surprised

    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 52.ogg"
    perla "Wow. Look at him go!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 58.ogg"
    bebot "To replenish serotonin levels, would you like more juice? Now distributing: assorted juice boxes."
    narrator "{i}A metal panel on Bebot’s chest popped open, revealing a tray of tiny, colorful juice boxes.{/i}"
    narrator "{i}We each took one. No questions asked.{/i}"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 41.ogg"
    keef "Anyway, I might head back now. I need to get back to my kids."
    show perla cosplay_normal

    show chace cosplay_smile

    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 53.ogg"
    perla "Take my juice, Keef. And please take care going home. The storm is still nasty."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 38.ogg"
    noel "Sooo… Perla. Want to hear another one of Bebot’s jokes while we drink juice and eat some more pancit?"
    show chace cosplay_normal

    show perla cosplay_normal

    return

# Extra scene 10.
label extra_puto_bumbong:
    show 63 at truecenter zorder 10 with dissolve
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.139.ogg"
    chace "Thank you!"
    maja_and_perla "Thank you!"
    voice "voice/VOICE LINES EXTRA/Vendor Extra Lines/Vendor Extra Line 1.ogg"
    vendor "No, thank you! Please enjoy! Merry Christmas!"
    narrator "{i}Around us, the church courtyard was alive with twinkling light. Parol lanterns in every color spun lazily in the wind, hung from lampposts and trees. A glowing LED Santa waved from the belfry, his animated face occasionally glitching.{/i}"
    narrator "{i}I turned and found Isagani beside me, already peeling open the styrofoam lid on his own puto bumbong.{/i}"
    narrator "{i}He looked tired but content, eyes heavy-lidded from the midnight Mass, the corners of his mouth lifting as he caught me watching.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.66.ogg"
    isagani "yawns* Take a bite, Chace. It’s delicious!"
    narrator "{i}I did. I took a bite.{/i}"
    narrator "{i}The soft violet rice was warm, almost sticky, but in the perfect way—chewy with just enough give. The brown sugar melted like caramel over my tongue, and the coconut shavings gave it a bit of texture.{/i}"
    narrator "{i}Familiar and foreign all at once.{/i}"
    narrator "{i}He watched me like he was waiting for my verdict.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.140.ogg"
    chace "Wow! This is amazing, Isagani!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.67.ogg"
    isagani "That’s the taste of Christmas here in the Philippines."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.141.ogg"
    chace "You really eat this every Christmas? Like, every Christmas?"
    narrator "{i}He nodded, gently tapping his fork against the side of his container. The steam from the rice curled into the cold air, catching the golden glow of the nearby parol.{/i}"
    hide 63 with dissolve
    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    with dissolve
    show isagani alternate_costume_pose_2_polo_2_smile

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.68.ogg"
    isagani "Yep. Puto bumbong after Simbang Gabi and the Midnight Mass. Always. It’s a tradition that just… makes it feel real, y’know?"
    narrator "{i}He tilted his container slightly, revealing a small portion drizzled with deep red syrup.{/i}"
    show isagani alternate_costume_pose_2_polo_2_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.69.ogg"
    isagani "Here. Wanna try the strawberry one?"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing

    narrator "{i}I blinked, heat rising in my cheeks at the way he smiled when he asked.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.142.ogg"
    chace "Definitely."

    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}He scooped up a piece with his spoon, then looked at me and lifted it toward my mouth.{/i}"
    narrator "{i}I froze for half a second. His hand was steady. His eyes met mine and didn’t flinch.{/i}"
    narrator "{i}The sounds of the crowd faded behind us—the vendors calling out for bibingka, the bells of the chapel still chiming faintly, kids giggling near the nativity display.{/i}"
    narrator "{i}I leaned forward and took the bite.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    narrator "{i}The strawberry syrup was bright and sweet—tangy in the best way, cutting through the richness of the rice. My lips curled into a smile before I could help it.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.143.ogg"
    chace "That’s so good, Isagani!!"
    show isagani alternate_costume_pose_2_polo_2_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.70.ogg"
    isagani "Right? It’s one of my favorite flavors."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}We stood shoulder to shoulder, steam curling up from our food into the crisp night air. A gentle breeze swept across the courtyard, carrying the scent of burnt sugar and banana leaves.{/i}"
    narrator "{i}I continued eating. It was so delicious.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.144.ogg"
    chace "Strawberry syrup just… fits. Why don’t they serve it like this all the time?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.71.ogg"
    isagani "Some do. But there’s also mango, chocolate, even ube. You’ll see it more in the provinces. But here, it’s mostly the classic version after Mass."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.72.ogg"
    isagani "You know, here in the Philippines, puto bumbong is a food that is directly related to Christmas. Since it’s always eaten after Simbang Gabi."
    narrator "{i}He gave a small chuckle and looked down at his container.{/i}"
    show isagani alternate_costume_pose_2_polo_2_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.73.ogg"
    isagani "Father Alon used to make this for us. Me, Maja, the other orphans. Every Simbang Gabi. He’d always surprise us with something new—like strawberry or peanut butter."
    narrator "{i}Maja twirled beside us, her pink ponytail and white ribbon bouncing with the motion. Her white Midnight Mass dress fluttered in the breeze like a little choir robe.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 74.ogg"
    maja "I remember that, Gani! I’d always race to the kitchen for seconds! I really wanted rainbow sprinkles on mine!"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 39.ogg"
    noel "Same here. The smell of banana leaves steaming in the courtyard? Yum! Yum!"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 76.ogg"
    liang "Wait, wait, wait—how come mine doesn’t have strawberry?"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 75.ogg"
    joonho "Mine does. Want a bite of mine, Liang? I don’t mind."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 77.ogg"
    liang "No, Joony! I want my own!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 54.ogg"
    perla "Geez, Liang. Relax. What about you, Keef? You got strawberry?"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 42.ogg"
    keef "Nah. Got chocolate. Honestly, I prefer this over strawberry."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 75.ogg"
    maja "Why pick one when you can have both? I love strawberry chocolate!"
    narrator "{i}Liang pouted and faced the vendor.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 78.ogg"
    liang "Sir? Can I have some strawberry on mine?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.74.ogg"
    isagani "Boss, hindi ata nalagyan ng strawberry ang kanya. Pwede palagyan na lang?"
    voice "voice/VOICE LINES EXTRA/Vendor Extra Lines/Vendor Extra Line 2.ogg"
    vendor "Oh! Ay, pasensya na po! Sorry, I must’ve missed that. Hold on—let me fix yours!"
    narrator "{i}The vendor quickly grabbed the bottle of syrup and carefully drizzled a generous amount over Liang’s still-steaming puto bumbong, adding an extra flourish with a proud smile.{/i}"
    voice "voice/VOICE LINES EXTRA/Vendor Extra Lines/Vendor Extra Line 3.ogg"
    vendor "Here you go, sir! Enjoy! Merry Christmas!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.75.ogg"
    isagani "Salamat po! Here you go, Liang."
    narrator "{i}I took another bite of mine as the cool breeze brushed past. Lights shimmered above us like constellations. Steam curled between us in soft white spirals. Isagani was still close—shoulder to shoulder—and I could still taste the strawberry from his spoon.{/i}"
    show maja choir_outfit_quire_normal_face at right with dissolve
    show maja choir_outfit_quire_smile_face

    narrator "{i}Maja trotted toward us, the hem of her white dress catching the breeze, her ribbon fluttering behind her like a comet tail. She wrapped her arms around me without warning, nearly squishing the styrofoam container in my hands.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 76.ogg"
    maja "Thank you, kuya. For being here tonight. It means a lot."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.145.ogg"
    chace "Of course, Maja. I wouldn’t want to be anywhere else."

    show maja choir_outfit_quire_normal_face
    narrator "{i}Quick footsteps and chattering voices caught my attention. A family hurried past, bags swinging, coats rustling.{/i}"
    little_b1 "Hurry up, mom! We don’t wanna be late!"
    little_g2 "Come on! Santa’s coming!"
    woman_2 "Kids, what did Father Alon teach us about patience?"
    voice "voice/VOICE LINES EXTRA/Man 2 Extra Lines/Man 2 Extra Line 1.ogg"
    man_2 "Haha. Calm down, honey. You look so cute angry. Our kids are just excited."
    little_g2 "Come on, dad! Come on!"
    woman_2 "I am not angry, alright?"
    voice "voice/VOICE LINES EXTRA/Man 2 Extra Lines/Man 2 Extra Line 2.ogg"
    man_2 "Kids, Santa ain’t going anywhere. Let’s go. Maybe your mother and I can treat you to some ice cream because you attended the Midnight Mass."
    show chace alternate_outfit_pose_1_new_outfit_long_sad

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.146.ogg"
    chace "…"
    little_b1 "Ice cream? We get to eat ice cream? Yayyy!!"
    narrator "{i}My breath hitched before I could hide it. Maja tilted her head, eyes searching mine.{/i}"
    show maja choir_outfit_quire_sad_face

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 77.ogg"
    maja "Kuya? Are you okay? You look a little spaced out."
    narrator "{i}I swallowed, eyes following that happy family disappearing into the glow of streetlights.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.147.ogg"
    chace "Just.. seeing that family reminded me of mom and dad. We would always spend Christmas and New Years together back in the States."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 78.ogg"
    maja "How do you spend Christmas there at the States, kuya?"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.148.ogg"
    chace "Dad bought a holiday home in Minnesota. We’d spend the holidays there every year. Both Christmas and New Year. It’s always a white Christmas. It felt… magical, I guess."
    narrator "{i}I looked up. The Christmas lights surrounding the church were a brilliant, magical glow against the night sky.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.149.ogg"
    chace "I used to think snow made Christmas magical. But being here with you…it’s just as magical. I—"
    show maja choir_outfit_quire_confused_face

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 79.ogg"
    maja "I’m confused, kuya. Minnesota? Is that a country? I thought you said you lived in the US?"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.76.ogg"
    isagani "It’s a basketball team, Maja. Don’t worry about it. You don’t watch basketball so you wouldn’t know."
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.150.ogg"
    chace "Oh, um. Minnesota is a state in the US. The US is made up of fifty states. Like how the Philippines is made up of different islands."
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 80.ogg"
    maja "Oh, so it’s like a city?"
    narrator "{i}I rubbed the back of my neck.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.151.ogg"
    chace "N-Not exactly, no. A city is inside a state. Like… Boracay is an island, but within the Aklan province. Minnesota is like the whole province."
    narrator "{i}Maja’s eyes widened dramatically.{/i}"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 81.ogg"
    maja "OMG! I totally didn’t know that."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 79.ogg"
    liang "Girl, you need to brush up on your geography. Myself included too."
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 43.ogg"
    keef "Me too. I didn’t know that."
    show isagani alternate_costume_pose_2_polo_2_blush

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.77.ogg"
    isagani "Me three. I honestly thought Minnesota was like, a basketball team. I didn’t know it was a place in the US."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 40.ogg"
    noel "Bro! Same here! Haha! All this time I thought it was a brand."
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 55.ogg"
    perla "I swear I saw it in a cereal or something. I didn’t know it was a State."
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.152.ogg"
    chace "S-Seriously? You guys didn’t know that?"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 41.ogg"
    noel "Bro, most of us came from public school, okay?"
    show maja choir_outfit_quire_smile_face

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 82.ogg"
    maja "Anyway, kuya. I’m so happy you’re here."
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    narrator "{i}Her voice was soft, sincere. She smiled, almost shyly, then turned toward Noel, lips parting like she was about to say something—{/i}"

    show maja choir_outfit_quire_normal_face
    voice "voice/VOICE LINES EXTRA/Taho Vendor Lines/Taho Vendor Line 1.ogg"
    taho_vendor "TAHOOOO! STRAWBERRY TAHO! AND CANDY CANES! MERRY CHRISTMAS!"
    narrator "{i}Maja’s eyes lit up.{/i}"
    show maja choir_outfit_quire_happy_face

    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 83.ogg"
    maja "Oh my gosh!! Strawberry taho!!"
    narrator "{i}And just like that, she bolted across the courtyard like a kid on Christmas morning—because, well, it was.{/i}"
    narrator "{i}Her dress swayed behind her like snow in motion, and the ribbon on her head bounced with each hurried step.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 76.ogg"
    joonho "Hey, watch yourself! You might trip! Come back here!"
    narrator "{i}He groaned as he jogged after her, muttering something under his breath.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 80.ogg"
    liang "Joony! Boss! Hey! Your food! Ugh…"
    narrator "{i}Liang was hot on his heels. Then Perla, Noel, and Keef, all pulled into Maja’s chaotic gravity like ornaments caught in a whirlwind.{/i}"
    show isagani alternate_costume_pose_2_polo_2_smile

    narrator "{i}That left just me and Isagani. He stood beside me quietly, chuckling to himself.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.153.ogg"
    chace "I remember... she was always like that. When we were kids. Time sure does fly."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.78.ogg"
    isagani "Yeah. She was the same at the orphanage. Always running toward anything sugary, yelling like it was the best day of her life."
    narrator "{i}He paused, looking toward the others.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.79.ogg"
    isagani "Some things never really change, huh? I’m glad you came. That you got to be here tonight for Maja. With her. After all these years."

    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}I didn’t say anything right away.{/i}"
    narrator "{i}The church bells had stopped ringing. The voices around the taho vendor were faint now, half-muted by the distance. Above us, the sky had cleared, black and deep and dusted with stars. Parol lanterns blinked around the plaza like paper stars trying to echo the real ones.{/i}"
    narrator "{i}It was beautiful.{/i}"
    narrator "{i}But all I could think about was tomorrow.{/i}"
    narrator "{i}I swallowed the knot in my throat and stared down at the half-eaten puto bumbong inside the container.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sad
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.154.ogg"
    chace "My flight’s tomorrow."
    narrator "{i}Isagani didn’t respond at first.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.155.ogg"
    chace "Early morning. The 26th. So this is it. This is… goodbye, Isagani."
    narrator "{i}I looked at him.{/i}"
    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}His face was calm, bathed in the soft golden glow of the lights overhead. He just stared at the ground.{/i}"
    narrator "{i}I tried to smile. I really did.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.156.ogg"
    chace "Hey… thank you. For tonight. For making this whole trip something I’ll actually remember. You. Maja. Joony. Liang. Perla. Keef. All of you."
    narrator "{i}C’mon, Chace. Don’t cry. Don’t cry.{/i}"
    narrator "{i}Isagani turned toward me slowly, and for the first time tonight, his smile faltered.{/i}"
    narrator "{i}Without a word, he stepped closer and gently slipped his arm around me.{/i}"
    show isagani alternate_costume_pose_2_polo_2_smile
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.80.ogg"
    isagani "I’ll be here, Chace. Me and Maja… we’re not going anywhere."
    narrator "{i}I nodded, my throat tightening.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.157.ogg"
    chace "What about the others? Do you think Joon-ho and Liang will stay?"
    narrator "{i}He sighed softly, eyes following the group at the taho cart.{/i}"
    show isagani alternate_costume_pose_2_polo_2_normal
    show isagani alternate_costume_pose_2_polo_2_normal

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.81.ogg"
    isagani "I don’t know about Joon-ho and Liang. Honestly? I don’t think they’ll stay."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.82.ogg"
    isagani "Joon-ho… he’s busy. The White Devil thing. International shoots. Brand deals. He loves the Philippines, sure, but I can tell… he’s already got one foot out."
    narrator "{i}I looked down. To the parols.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.158.ogg"
    chace "Yeah. I noticed that he’s been having these calls that he’s been declining. Probably about work."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.83.ogg"
    isagani "You noticed that too, huh? And Liang? He goes whereever he goes."
    narrator "{i}He turned back to face me, voice lowering just enough that I could hear the weight behind it.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.84.ogg"
    isagani "But Perla? Keef? Noel? They’ll stay. They’re... rooted here. Just like me."
    narrator "{i}I met his eyes again. There was something in them—something soft.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.159.ogg"
    chace "Thank you, Isagani. For everything. For making this one of the best Christmas experience I’ve ever had."
    narrator "{i}He lowered his gaze, almost like it stung.{/i}"
    narrator "{i}Was it something I said?{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.160.ogg"
    chace "I mean it. I got to reconnect with Maja. I met you. Met the White Devil and his cameraman. Perla. Keef. Noel. Father Alon. Even Bebot."
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}I smiled, but it trembled a little.{/i}"
    narrator "{i}He opened his mouth like he wanted to say something.{/i}"
    show isagani alternate_costume_pose_2_polo_2_blush
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.85.ogg"
    isagani "I… I want to be your ev— I…"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.161.ogg"
    chace "What is it, Isagani?"
    narrator "{i}His eyes flicked to mine. Shining, just barely.{/i}"
    narrator "{i}His eyes flicked up to meet mine.{/i}"
    narrator "{i}Soft. Honest. Shining, just barely, like he was holding back something too fragile to say out loud.{/i}"
    narrator "{i}A beat passed. Another. And then he leaned in—slowly.{/i}"
    narrator "{i}So did I.{/i}"
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    narrator "{i}The world narrowed to the space between us. The breeze calmed. The smell of warm rice and coconut faded. The glow of the parol lights haloed his face, and for the briefest, breathless second—{/i}"
    narrator "{i}It felt like we were the only two people alive.{/i}"
    narrator "{i}But then—{/i}"
    narrator "{i}A song played.{/i}"
    narrator "{i}“Hark the herald angels sing, Glory to the newborn King…”{/i}"
    narrator "{i}The voices floated out from inside the church—soft and celestial, echoing through the stone arches and into the courtyard like a lullaby from heaven.{/i}"
    narrator "{i}We both froze. Still close. Too close.{/i}"
    narrator "{i}My breath caught in my throat as I pulled back slightly. He did the same. His hand brushed mine as it fell back to his side. My fingers itched from the contact.{/i}"
    show amelia regular at center with dissolve
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 19.ogg"
    amelia "Merry Christmas, everyone! We are still accepting donations for the church choir!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 20.ogg"
    amelia "All proceeds will go toward repairing the church roofs damaged by yesterday’s flooding. Thank you, and God bless you all!"
    voice "voice/VOICE LINES EXTRA/Male Tourist 1 Extra Lines/Male Tourist 1 Extra Line 8.ogg"
    male_tourist "We should give."
    voice "voice/VOICE LINES EXTRA/Male Tourist 2 Extra Lines/Male Tourist 2 Extra Line 7.ogg"
    male_tourist_2 "Yeah, we should, friend."
    female_tourist_1 "Yes!"
    voice "voice/VOICE LINES EXTRA/Woman 1 Extra Lines/Woman 1 Line.ogg"
    woman_1 "Here’s my share! Please use it for the church!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 21.ogg"
    amelia "Thank you! Thank you for your kind donations! Merry Christmas!"
    male_1 "Merry Christmas to you too! You and your choir are amazing!"
    male_2 "May the Lord bless all of your kind souls! Happy holidays to you and your family!"
    voice "voice/VOICE LINES EXTRA/Amelia Lines/Amelia Line 22.ogg"
    amelia "Happy holidays to you and your family as well! We’ll make sure every peso donated goes to the renovation. Thank you very much!"
    voice "voice/VOICE LINES EXTRA/Female Tourist 2 Extra Lines/Female Tourist 2 Extra Line 8.ogg"
    female_tourist_2 "Such lovely souls… Bravo!"
    narrator "{i}The sound of clapping and rustling pesos and coins being dropped into baskets filled the air. The choir’s voices rose higher, harmonizing beautifully against the church walls, glowing beneath the golden light of a giant parol that spun gently above them.{/i}"
    hide amelia with dissolve
    narrator "{i}Isagani and I looked at each other again.{/i}"
    narrator "{i}But this time, it was awkward. Shy. Like we were both caught mid-thought.{/i}"
    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
    narrator "{i}I scratched the back of my head, pretending to adjust my hair.{/i}"
    if met_amelia_at_airport:
        voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.162.ogg"
        chace "S-sorry. That was… uh—anyway. That’s Amelia. The one who just spoke. I met her at the airport when I landed."
        voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.86.ogg"
        isagani "Oh, so you know her. She was one of the church’s soloists before she moved away. Beautiful voice. She used to sing Ave Maria during regular masses when we were kids."
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}I chuckled, glad for the release in tension.{/i}"
    voice "voice/VOICE LINES EXTRA/Taho Vendor Lines/Taho Vendor Line 2.ogg"
    taho_vendor "Thank you for buying! Merry Christmas!"
    voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 44.ogg"
    keef "Merry Christmas, sir."
    hide chace
    hide isagani
    hide maja
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve
    narrator "{i}The others returned, laughing, voices layered over one another, arms full of warm strawberry taho. Maja skipped ahead, her white dress trailing behind her Joon-ho carried three cups. He handed one to Isagani, then passed another to me.{/i}"
    show white alternate_pose_1_sando_smile_v2

    show perla alternate_outfit_pose_2_normal_new_pose_shirt_happy

    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 77.ogg"
    joonho "Here you go, brothers. Figured you’d want to have one."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.163.ogg"
    chace "Wow. Thank you Joon-ho. These look amazing!"
    narrator "{i}Ring, ring.{/i}"
    narrator "{i}A loud ringtone cut through, shrill and persistent.{/i}"
    show white alternate_pose_1_sando_annoyed_v2

    narrator "{i}Joon-ho stopped mid-step. His whole body went stiff. He slowly pulled the phone from his pocket, glared at the screen and sighed.{/i}"
    voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 78.ogg"
    joonho "sighs* Really? Now?"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 42.ogg"
    noel "Dude. Don’t you wanna answer that?"
    voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 84.ogg"
    maja "Maybe it’s your family, Joon-ho. They might want to greet you a Merry Christmas."
    narrator "{i}Joon-ho didn’t even blink. He jabbed the decline button with one sharp thumb, shoving the phone back into his pocket.{/i}"
    narrator "{i}The moment grew thick with silence.{/i}"
    narrator "{i}Liang quickly jumped in with exaggerated energy, waving his arms frantically.{/i}"
    show liang alternate_pose_1_shirt_happy

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 81.ogg"
    liang "Hey, everyone! Let’s look at Chace! Let’s see if he likes the strawberry taho!"
    narrator "{i}I took a sip. The warm, silky tofu hit my tongue first—soft as a cloud—then came the strawberry syrup, tangy and vibrant, like a fruit-infused hug. The sweet sago pearls danced at the bottom.{/i}"
    narrator "{i}Isagani gave a knowing laugh beside me, already halfway through his.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.87.ogg"
    isagani "We take our taho very seriously here, Chace."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.164.ogg"
    chace "Wow!! It’s amazing!!"
    show perla alternate_outfit_pose_2_normal_new_pose_shirt_happy

    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 56.ogg"
    perla "Strawberry taho is THE best, Chace. Don’t ever forget it."
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 43.ogg"
    noel "Eh. Ube taho is the best, but strawberry comes in a close second."
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.88.ogg"
    isagani "Technically, both are just spin-offs. The OG is classic arnibal—brown sugar syrup."
    if rode_crystal_cove:
        show keef P_sad

        voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 45.ogg"
        keef "Please don’t use the word spin. My head still hurts from that ‘banana boat’ nightmare."
        voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 46.ogg"
        keef "Come to think of it, even my elbows hurt from hearing that word."
        voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 47.ogg"
        keef "Never again…"
        voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.165.ogg"
        chace "Keef’s right. That wasn’t even a banana boat. That was a spinning inflatable death trap."
        voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.89.ogg"
        isagani "Hahaha! It’s not a death trap, Chace."
        show white alternate_pose_1_sando_smile_v2

        voice "voice/VOICE LINES EXTRA/Joon-ho Extra Lines/Joon-ho Extra Line 79.ogg"
        joonho "Maja and Isagani looked like they were having the time of their lives. You want another go, Chace? I’ll stream it this time, even though I’m on hiatus."
        show perla alternate_outfit_pose_2_normal_new_pose_shirt_rolled_eyes

        voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 57.ogg"
        perla "HARD pass. I’m not letting Liang sweet-talk me onto another one of those ever again. I went flying!"
        show liang alternate_pose_1_shirt_shocked

        voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 82.ogg"
        liang "What?! I thought you enjoyed it, sis!"
        voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 48.ogg"
        keef "I’ll sit this one out too. My old joints haven’t forgiven me."
    if built_kastilyong_pasko:
        show perla alternate_outfit_pose_2_normal_new_pose_shirt_sad

        voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 58.ogg"
        perla "We should’ve just stuck to building sandcastles. Like we did a week ago."
        show keef P_thinking

        voice "voice/VOICE LINES EXTRA/Keef Extra Lines/Keef Extra Line 49.ogg"
        keef "I’d prefer that, honestly. I’m at the point in my life where I’d prefer simpler stuff like that."
        voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 44.ogg"
        noel "You guys built a sandcastle?"
        voice "voice/VOICE LINES EXTRA/Maja Extra Lines/Maja Extra Line 85.ogg"
        maja "Liang, Perla and kuya did. They named it Kastilyong Pasko! Too bad we weren’t able to take a pic of it though. I could have uploaded it to my socials."
    if rode_crystal_cove:
        voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 45.ogg"
        noel "Well, I just find sandcastles to be a little boring. Father Alon, Isagani and I had the time of our lives at the banana boat! Isn’t that right, brother Isagani?"
        voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.90.ogg"
        isagani "Hell yeah, brother! The adrenaline rush is sick!"
    show liang alternate_pose_1_shirt_happy

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 83.ogg"
    liang "Guys, we still haven’t finished our puto bumbong. We need to finish it."
    narrator "{i}Noel took his plastic spoon and put a scoop inside his mouth.{/i}"
    voice "voice/VOICE LINES EXTRA/Noel Extra Lines/Noel Extra Line 46.ogg"
    noel "Yum, yum, yum!"
    return

# Extra scene 11.
label extra_liang_troupe_photo:
    narrator "{i}He pulled away with a sniff, then shoved something into my hands.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 84.ogg"
    liang "Here. For you. Don’t lose it, alright?"
    narrator "{i}I looked down.{/i}"
    narrator "{i}It was a printed photo.{/i}"
    narrator "{i}At the center was Liang. Dressed in a ridiculous, candy-cane-striped trench coat, a deerstalker hat with tiny jingle bells stitched to the flaps, and a peppermint pipe tucked between his lips. His expression was deadly serious—eyebrows furrowed like he was solving a mystery.{/i}"
    narrator "{i}Wait… He reminded me of…{/i}"
    show chace CP1_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.166.ogg"
    chace "You were… a detective?!"
    show liang C_happy

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 85.ogg"
    liang "Elementary, my dear Chace. I was Sir Cinnamon Clove, The Yuletide Sleuth."
    narrator "{i}I looked at the photo again.{/i}"
    narrator "{i}Behind him stood other people who seemed to be the ensemble. A girl in a snowman suit holding a magnifying glass, a man dressed as Santa with a monocle, a reindeer with a clipboard and someone in a full-body gingerbread outfit holding cue cards upside-down.{/i}"
    narrator "{i}Printed on the bottom in cheesy comic sans font: “Merry Mysteries with SIR CINAMMON CLOVE & THE JOLLY BAKER STREET BUNCH!”{/i}"
    narrator "{i}I snorted. Loud.{/i}"
    show chace CP1_shy

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.167.ogg"
    chace "…Is that a crime-solving reindeer?"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 86.ogg"
    liang "Hey, hey, don’t disrespect Rudolph the Reasoning Reindeer. He was the emotional core of the second act."
    show liang C_normal

    narrator "{i}He laughed, then his voice softened.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 87.ogg"
    liang "That was my troupe. The Jolly Baker Street Bunch. We were a Filipino-Chinese Christmas performance group—silly detective mysteries, caroling intermissions, the works."
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.168.ogg"
    chace "Oh… so this was the Filipino-Chinese Christmas troupe Perla mentioned."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 88.ogg"
    liang "She already told you, huh?"
    narrator "{i}He smiled at me.{/i}"
    show chace CP1_sad

    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 89.ogg"
    liang "We never really made it big. A few schools, a few churches, a mall show. By the end… people stopped showing up. Sponsors pulled out. Some of the cast left to find stable work."
    narrator "{i}He paused.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 90.ogg"
    liang "You know… It didn’t… it didn’t work out."
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 91.ogg"
    liang "We closed after our last performance on December 23, 2016. My mom… she’d been our costume designer, our backstage manager, even our ticket seller… But when the troupe failed, we were already in deep. All our savings had gone into sets and props."
    narrator "{i}He glanced at me, then away again.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 92.ogg"
    liang "When she got sick… we didn’t have enough left to cover her meds. We tried, Chace. We really did. But…"
    narrator "{i}His voice broke just slightly. He cleared his throat and pressed on.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 93.ogg"
    liang "She passed a few months later."
    narrator "{i}The photo in my hands suddenly felt heavier. I looked at it again—Sir Cinnamon Clove and his chaotic, lovable crew. A troupe built on joy, family, and imagination. A memory frozen in time.{/i}"
    show chace CP1_sad
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.169.ogg"
    chace "I’m… really sorry to hear that, Liang…"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 94.ogg"
    liang "It’s not your fault. Of course Perla and I were gutted. But I had to move on. I started working wherever I could. That’s when I met Joon-ho—when he was still a small time streamer. It paid the bills."
    narrator "{i}Got my mind off things.{/i}"
    narrator "{i}He paused, a wry smile tugging at the edge of his mouth.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 95.ogg"
    liang "And somewhere along the way, I told myself I’d never perform again. No more stages. No more costumes. That part of me was done."
    narrator "{i}Then he looked at me.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 96.ogg"
    liang "But that silly little ‘Dragon’s Heart’ play we did the other night? With you, and Isagani, and the gang watching and laughing and clapping?"
    narrator "{i}He tapped the photo.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 97.ogg"
    liang "It reminded me why I loved it. The goofiness. The energy. That magic moment when everyone’s together for one silly story. For a second… it felt like I was back with them—my first found family ."
    show chace CP1_smile

    narrator "{i}I met his eyes. There was no hint of irony in his voice, no trace of his usual clowning. I smiled at him, and he smiled back.{/i}"
    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.170.ogg"
    chace "You didn’t lose that, Liang. You just found a new stage. And a new troupe."

    show chace CP1_normal
    show liang C_happy

    narrator "{i}He blinked once, and then his grin cracked wide open.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 98.ogg"
    liang "HAHAHA! Awww, Chace, you’re so sweet—you’re gonna make me cry!"
    narrator "{i}He sniffed dramatically and fanned his face.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 99.ogg"
    liang "I could kiss you! Come to daddy!"
    show chace CP1_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.171.ogg"
    chace "W-What?!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 100.ogg"
    liang "COME HERE!! Wait—wait—I need permission from the newest boyfie!"
    narrator "{i}He swiveled around and raised his voice.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 101.ogg"
    liang "Oh, brother Isagani! Can I kiss Chace? Just on the cheek!"
    narrator "{i}Isagani, who was mid-laugh with Perla near the buffet’s hot chocolate station, turned around, holding a plate.{/i}"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.91.ogg"
    isagani "Go ahead! But only on the left cheek—save the right one for me!"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 102.ogg"
    liang "AIIGHT!! COME HERE, CHACE! COME TO PAPA!"
    show chace CP1_scared

    show isagani C_happy

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.172.ogg"
    chace "H-HELL NO, LIANG! AHHH—"
    noel "HAHAHA! Such sweet friends!"
    keef "You guys are cheesier than this quezo de bola."
    maja "Liang, why are you trying to kiss kuya? Hahaha!"
    voice "voice/VOICE LINES EXTRA/Perla Extra Lines/Perla Extra Line 59.ogg"
    perla "Liang, stop it. You’re embarrassing me. Ugh. So, Isagani about the chocolate. Which—"
    show chace CP1_shy

    narrator "{i}Liang cackled and threw an arm around my shoulders instead, yanking me into a half-hug while I squirmed.{/i}"
    voice "voice/VOICE LINES EXTRA/Liang Extra Lines/Liang Extra Line 103.ogg"
    liang "Fine, fine. No kiss. Just promise me you won’t lose that photo, okay?"
    show chace CP1_smile

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.173.ogg"
    chace "I’ll keep it. You can trust this to me. I promise."
    show liang C_normal

    liang "I’m gonna miss you, Chace. Me and Joon-ho both. Seriously, take care of yourself."
    narrator "{i}I looked at the photo in my hands again. Sir Cinnamon Clove and his misfit crew. I tucked it safely into my coat.{/i}"
    show chace CP1_sad

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.174.ogg"
    chace "Liang…"
    return

# Extra scene 12.
label extra_derek_snowman:
    show chace CP1_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.175.ogg"
    chace "Half of our team. They fired half of our team?"
    narrator "{i}I stared at him, completely blindsided. My grip tightened around the suitcase handle. The same team I had joked with on meetings, the same ones who stayed late during the rollout. Gone?{/i}"
    derek "Yeah. Like I said—funny, right? Heheh."
    narrator "{i}He let out a short bark of laughter.{/i}"
    derek "And just days before Christmas! Hahaha! That’s so hilarious! What are they gonna do? Call Santa?"
    narrator "{i}He shrugged like it was the weather. No big deal.{/i}"
    show chace CP1_angry

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.176.ogg"
    chace "That’s not funny, Derek."
    derek "I mean come on, Chace. It’s well deserved. Those guys were in the office every single day yet they weren’t able to accomplish anything!"
    derek "They were there, sure—but what were they actually doing? Pretending to work?"
    derek "Frances Grace once hosted an all-hands meeting—a WEEK-long meeting—to argue why her pet dog should be allowed inside the office."
    derek "And then she got upset because management asked her to put DIAPERS on her dog! Diapers!"
    narrator "{i}He threw his hands in the air in mock disbelief.{/i}"
    derek "THE ABSOLUTE NERVE! I don’t care how much you love your pet but at the very least—PUT. THE."
    narrator "{i}DOG. IN. DIAPERS.{/i}"
    show chace CP1_sad

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.177.ogg"
    chace "What about the others? Shann? Rose? Kesha? Did they perform though?"
    derek "Shann spent more time texting his wife about their upcoming wedding than working on Jenkins-Harper. I once caught him watching wedding ideas during a meeting."
    derek "Kesha gave big “girlboss energy” but flaked every deadline. She bossed Liz and the other coworkers around! ONLY I CAN DO THAT!"
    derek "And Rose—don’t get me started on Rose—her biggest contribution to the Jenkins-Harper rollout was changing the font on the launch email. That’s it."
    derek "Meanwhile, you were over here in Boracay, drinking smoothies out of coconuts and still launching Jenkins-Harper like it was nothing! You got more done with sand between your toes than they did in five quarters combined."
    derek "Well, I don’t want to talk about the others anymore. That’s life. Some sacrifices have to be made."
    derek "Besides, we’ve got our dream team now—me, you, Liz, Adrian. Who else do we even need?"
    show chace CP1_shocked

    voice "voice/VOICE LINES EXTRA/Chace Extra Lines/CHACE EXTRA-PART- 2.178.ogg"
    chace "Liz? You kept Liz? I thought you hated her. You never stopped badmouthing her, Derek."
    derek "Eh. She always apologized when she screwed up. And she was nice, I’ll give her that. The nicest and most thoughtful in the group. And get this—"
    narrator "{i}He leaned in.{/i}"
    derek "—She bought me a special Christmas present! Wanna see it?"
    show 64 at truecenter zorder 10 with dissolve
    narrator "{i}He spun around and started rummaging through his oversized backpack, muttering to himself.{/i}"
    derek "Where is it… hold on, I had it right here… okay, no, that’s my charger… wait—ah!"
    narrator "{i}He raised it triumphantly. A small snow globe held a snowman with a slightly uneven smile and glitter on its scarf.{/i}"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 33.ogg"
    recep_juan "Whoa!"
    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.92.ogg"
    isagani "Yeah. Very festive. Looks high quality too."
    derek "It’s a toy snowman! And it sings! Watch this—watch this!"
    hide 64 with dissolve
    show 65 at truecenter zorder 10 with dissolve
    narrator "{i}He pressed the button on its base with the excitement of a kid on Christmas morning. He shook the globe slightly, sending little flakes swirling around the snowman.{/i}"
    singing_snowman "Frosty the snowman was a jolly happy soul. With a corncob pipe and a button nose, and two eyes made out of coal"
    singing_snowman "Frosty the snowman is a fairy tale, they say. He was made of snow, but the children know How he came to life one day"
    singing_snowman "There must have been some magic in that old silk hat they found. For when they placed it on his head, he began to dance around"
    singing_snowman "Oh, Frosty the snowman was alive as he could be. And the children say he could laugh and play just the same as you and me"
    singing_snowman "MERRY CHRISTMAS FROM FROSTY THE SNOWMAN!!"
    hide 65 with dissolve
    derek "Isn’t that adorable? Cutie!!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 59.ogg"
    bebot "What a spectacular item of sound-integrated seasonal cheer and Christmas spirit!! With 94%% snow coverage!!"
    voice "voice/VOICE LINES EXTRA/Bebot Extra Lines/Bebot Extra Line 60.ogg"
    bebot "Conclusion: Merry Christmas indeed!! Ho Ho ho!!"
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 34.ogg"
    recep_juan "OH MY! Please tell me where I can buy one!"
    derek "This—this is what Christmas spirit looks like, Chace. Liz gets it. She gets it."
    narrator "{i}He gave the snow globe a little twirl in his hand, like it was a trophy.{/i}"
    narrator "{i}I stared at the snow globe, still in disbelief.{/i}"
    narrator "{i}So… Liz kept her job because she bought a singing snow globe as a gift for Derek.{/i}"
    show isagani C_smile

    voice "voice/VOICE LINES EXTRA/Isagani Extra Lines/ISAGANI-PART-1.93.ogg"
    isagani "The power of Christmas gifts… Jesus."
    show chace CP1_shy

    chace "Remind me to always give you a gift for Christmas, Derek. *nervous chuckle*"
    derek "Look, don’t overthink it. You changed the game, my star performer. The Jenkins-Harper launch was a game changer for us."
    voice "voice/VOICE LINES EXTRA/Receptionist Juan Extra Lines/Receptionist Juan Extra Line 35.ogg"
    recep_juan "Wait… does that mean you’re promoted?! Congratulations, valued guest!!"
    derek "Well, not necessarily promoted per se. Let’s not use the p-word yet, shall we?"
    derek "We’re all going fully remote now! Isn't that fun? I get to work from my couch with my little snowman friend here!"
    derek "Oh… and my lovely wife… Of course. Heh."
    show chace CP1_normal

    show isagani C_normal

    return
