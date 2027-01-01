
# Story state.
init:
    default maja_rel = 0
    default isagani_rel = 0
    default joonho_rel = 0
    default keef_rel = 0
    default noel_rel = 0
    default acting = 0
    default liang_rel = 0
    default majho_rel = 0
    default merry_unlocked = False
    default met_amelia_at_airport = False
    default built_kastilyong_pasko = False
    default rode_crystal_cove = False
    default discussed_topics = set()

label start:
    stop music fadeout 1.0

    scene bg black with fade

    "DECEMBER 23, 2003 (Caticlan, Philippines)"

    show bg chace_mateo_house
    show chace young_xmas at young_chace_left
    show mateo xmas at young_mateo_right
    with dissolve

    mateo "Silent night. Holy night. All Is calm. All is bright."

    mateo "Round yon Virgin, Mother and Child. Holy Infant so tender and mild."

    mateo "Sleep in heave- Kuya, can we change the song? They’re not giving us money."

    play music mateo_theme

    chace "Mateo, we’ve sung that to the tenth house already. We earned thirty pesos! If we sing that song, we’ll have money to buy us ice cream!"

    mateo "Hmm. Okay… Silent night. Holy night. All is calm. All is-"

    chace "Tag! You’re it! Hahaha!"

    mateo "Hey! No fair! Mom! Mom!"

    chace "What? Mom? No! Wait, Mateo I’m just kidding!"

    mateo "Tag! You’re it! Hahaha."

    chace "What the?! Grrrr... You asked for it!"

    mateo "Kuya Chace, you can’t catch me!"

    chace "Oh, yes, I can! I’m gonna get you, Mateo! You better run!"

    narrator "{i}I pretend to miss catching Mateo by a few inches on purpose, making him laugh harder{/i}"

    mateo "Hahaha! You miss, kuya! I told you. I’m too fast!"

    chace "You’re fast, but I’m faster!"
    
    narrator "{i}I catch him and scoop him in my arms. We both fall on the ground.{/i}"
    
    mateo "Hahaha! You’re too fast, kuya!"
    
    chace "See? I told you!"

    show belen normal at center with dissolve

    belen "Hay nako po. Chace, Mateo, go inside now! It’s time to sleep!"
    
    chace "Okay, mom!"

    hide chace
    hide mateo 
    with dissolve
    
    narrator "{i}A bunch of Christmas carolers arrive and start singing to the top of their lungs.{/i}"

    carolers "We wish you a merry Christmas, we wish you a merry Christmas! We wish you a merry Christmas and a Happy New Year!"

    belen "Again? You kids already came here yesterday!"
    
    belen "Sorry, but you won’t be getting aguinaldo from me anymore."

    carolers "Thank you, thank you ang babarat ninyo!"
    
    narrator "{i}The carolers all give mom the finger and then run off.{/i}"

    belen "Aba mga bastos kayo ah! Get back here! I’ll be telling your parents about this! "

    woman1 "Hello mare! How are you? Lapit na pasko! "

    show belen happy

    belen "Ah! Mareng Madrid! Oh kamusta? How’s your husband? Merry Christmas ah! "

    show belen normal

    hide belen 
    show bg chace_mateo_bedroom
    show chace young_normal at young_chace_left
    show mateo normal at young_mateo_right
    with dissolve

    show chace young_happy

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 01_7 at truecenter
    with dissolve

    narrator "{i}While they’re chatting, Mateo and I look at each other and laugh. We look up at the starry sky.{/i}"

    mateo "Kuya Chace, I’m so excited for Christmas!"

    chace "Me too, Mateo! I’m super excited! It’s almost here! "

    hide white_overlay
    hide 01_7
    with dissolve

    show mateo talking

    mateo "We’ll get to open presents, eat all the food, and... and maybe see Santa! "

    show mateo normal

    chace "And you know what’s even cooler? This is our last Christmas here before we move to the States.  "

    show chace young_normal
    show mateo demure

    mateo "Really? Why? "

    show chace young_happy

    chace "So, we can have a true Christmas! This time with snow! We’re gonna have a real Christmas! "

    chace "In the States, Christmas has snow! Snow, Mateo! Just like in the movies! "

    chace "We can build snowmen, throw snowballs, and even go sledding. Christmas in the States is so special, you’ll see."

    show mateo sad

    mateo "So… Christmas is not special here, kuya?  "

    show chace young_talking

    chace "I mean… it is, but in the States, it's like... way more magical. It's like a winter wonderland with snow everywhere!"

    show mateo talking

    mateo "Wow... I’m excited, kuya!! "

    show chace young_happy

    chace "But we'll still have lots of fun here before we leave. We gotta do everything we can!  "

    show mateo normal

    chace "Then when we’re at the States, we’ll have a real special Christmas in snow! We’ll be together everyday!"

    mateo "Mmm… "

    show chace young_sad

    chace "Mateo? "

    show mateo sad

    mateo "My teacher said that when we’re grown-ups, we won’t be spending Christmas with each other. I- Is that true, kuya?"

    chace "Don’t listen to them, Mateo. They’re stupid. "

    mateo "But… teacher said we’ll grow old. We’ll be adults and we’ll all be too busy… "

    show chace young_demure

    chace "We’ll always spend Christmas together, Mateo. No matter what. We’re family. "

    show mateo talking

    mateo "Really? Yey! I love you, kuya Chace! "

    show chace young_happy
    show mateo normal

    chace "This will be our last hot Christmas!! Hello snow and real Christmas!! "

    show belen normal at center with dissolve

    show belen happy

    belen "\"Hot Christmas,\" anak? Hahaha! That's not the right term. We call it a {i}tropical Christmas{/i}. "

    mateo "A tropi ca? "

    show belen normal

    chace "Mom, when will we leave? I can’t wait to show Mateo the snow! "

    show belen happy

    belen "When your dad arrives from the States tomorrow, he’ll take us all to live with him there. Anyway, it’s time for bed now, hm?"

    show belen normal
    show chace young_demure
    show mateo demure

    narrator "{i}We lay on our bed, sleeping together.{/i}"

    chace "Tomorrow’s Christmas Eve, Mateo. Just one more sleep! "

    show belen demure

    mateo "I can’t wait, Kuya...*yawns* "

    belen "Good night, you two. I better not hear any more talking. "

    show belen normal

    hide belen with dissolve

    chace "Hrnng… But I really can’t wait… "

    mateo "Kuya? "

    chace "What, Mateo? "

    mateo "*yawns* I love you, kuya. "

    show mateo normal

    show chace young_happy

    chace "I love you too, Mateo. Let’s get some sleep, okay? Let’s play again tomorrow. Christmas is cominggg!!"

    show chace young_normal

    stop music fadeout 1.0

    chace "Zzzzz…. "

    play sound plates_crashing

    show chace young_talking

    chace "H-Huh?! W-what? "

    chace "Mateo, did you hear that? "

    show mateo sad

    mateo "Kuya, what was that noise? "

    play sound plates_crashing

    show chace young_sad

    chace "Let’s go check it out. Stay close to me, okay? "

    scene bg black with fade

    remington "Belen, how could you keep this from me? After all these years? "

    belen "I didn’t {i}keep{/i} anything from you! I didn’t know the truth until now, either! "

    unknown "I didn’t want to deliver this news so close to Christmas, but Remington deserves to know the truth, Belen"

    remington "You lied to me, Belen! These results DON’T LIE! "

    belen " I didn’t lie to you, Remington! I didn’t know! "

    remington "It’s impossible for you to not know this, Belen!  "

    mateo "What did they say, kuya? "

    maid "Shhh… The two of you. Get back to bed. Now! "

    narrator "{i}We both go to sleep again. {/i}"

    show bg chace_mateo_bedroom
    show chace young_normal at young_chace_left
    show belen normal at center
    with dissolve

    belen "Chace, wake up. {i}Anak{/i}, we have to go now. "

    show belen sad

    chace "Huh? What’s happening? "

    belen "There’s no time to explain. We’re leaving for the States with your father—immediately. Come on, get your things"

    belen "Yaya, grab Chace’s stuff. Now. "

    show chace young_sad

    chace "The States? Now? But... what about Christmas? "

    belen "We’ll still have Christmas, but we need to go now, okay? You want snow, right? There’s lots of snow there."

    show belen normal

    narrator "{i}I grabbed my stuff. I see Mateo still sleeping. I walk to wake him up but mom stopped me.{/i}"

    belen "Chace, help yaya pack your stuff. Come on. We’re in a rush. White Christmas, right? Are you excited, anak?"
    
    narrator "{i}I immediately started grabbing my clothes and toys, and shoving them into a bag{/i}"

    maid "That’s all his stuff, mam. "

    remington "Hurry up! We don’t have time for this! "

    show chace young_sad

    show belen sad

    chace "Dad? You’re here? What about Mateo? He’s still sleeping. "

    belen "Chace, please just get in the car. Let’s talk about snow! We’ll build snowmen. "

    show belen normal

    chace "Mateo! Mateo! Wake up! We’re leaving for the States! "

    show chace young_sad

    show mateo sad at young_mateo_right with dissolve

    mateo "Kuya? The States?  "

    show mateo cry

    remington "For the love of-! Yaya! Yaya! "

    maid "On it, sir. "
    
    hide mateo 
    show bg chace_mateo_house
    with dissolve

    narrator "{i}Dad grabs me and starts carrying me. My mom carries all of my stuff out the door. We enter the car outside{/i}"

    remington "You’re coming with us, Chace.  "

    remington "Make sure every bit of his stuff is there, Yaya. Every last bit. "

    narrator "{i}I watch as the maid load our bags into the trunk. Mom gets into the car{/i}"

    belen "Aren’t you excited, Chace? We’re going to see snow! Imagine the white Christmas, all the snowflakes falling, and we’ll build snowmen together!"

    show chace young_cry at young_chace_left

    chace "Mom! Where’s Mateo? Mom! *almost crying* "

    narrator "{i}I saw Mateo ran toward the front door, but the maid stopped him. I roll down the car window{/i}"

    scene bg chace_mateo_crying with fade

    play music mateo_theme

    mateo "Mom! Dad! Kuya!!"

    chace "Mateo!! *crying* Dad, why isn’t Mateo coming with us? DAD! "

    remington "Pft. Belen! Calm him down as I start this thing! I told you we shouldn’t have woken him up! "

    belen "Chace, anak. You love snow, right? We’ll still have Christmas there. "

    narrator "{i}I watch Mateo through the window, still in his pajamas, crying. I see the maid and the man who was with mom and dad earlier{/i}"

    chace "Mateo!! *crying* "

    mateo "Kuya!! *crying* "

    unknown "..."

    remington "Roll the damn car window up, Belen! "

    chace "Mateo… *crying* "

    stop music fadeout 1.0

    jump part1

    return

label part1:
    scene bg black with fade

    "TWENTY YEARS LATER"

    show bg airplane with dissolve

    "DECEMBER 13, 2023 (12 days before Christmas)"

    play sound airplane_beep

    play music airplane

    AAnnouncer "Mabuhay! Pinoy Pacific Air welcomes you to Caticlan, Philippines. We have just landed at Caticlan Airport. "

    window hide

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 05 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 05 
    with dissolve

    window show

    AAnnouncer "The local time now for your convenience is exactly 5:35 pm and the date today is 13 of December 2023 on a Saturday."

    AAnnouncer "On behalf of the captain and crew, we hope you had a pleasant flight and - "

    derek "\"Hey Chace, just checking in. I know you're on leave, but we’ve had some issues with the code on the Jenkins-Harper project. Can you take a quick look?\" (TEXT MESSAGE)"

    show chace alternate_outfit_pose_1_new_outfit_long_sad with dissolve
    chace "*groans* I’m on vacation, remember? "

    narrator "{i}I mutter under my breath, tapping at the screen of my phone - my headphone’s battery icon a sliver of red. I glare at them, resigning myself to the fact that I might have to deal with the chaos of the airport without my usual distraction.{/i}"

    chace "C’mon, don’t die on me now… "

    narrator "{i}I stuff them back into my bag and finish typing the rest of my text message to my boss. I hit send and turn my attention to the view outside. The weather is starting to turn; dark clouds are gathering in the sky.{/i}"

    chace "\"I'm on vacation, sir. So, I won’t be able to handle anything work-related right now. I’ll try to check in once I’m settled in. Thanks for understanding.\" (TEXT MESSAGE)"

    AAnnouncer "Please remain seated with your seatbelts fastened until the aircraft comes to a complete stop and the fastened seatbelt signs are switched off."

    narrator "{i}I roll my eyes as a distraught Karen tried to stand up but was stopped by a flight attendant. I turn my eyes back to the window and I notice a few raindrops starting to splatter against the window{/i}"

    AAnnouncer "Once again, welcome to the gateway of Boracay Island. Maraming salamat, and enjoy your holiday!"

    stop music fadeout 1.0

    play sound airplane_beep

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}Soon as the fastened seatbelt signs are switched off, I stood up to stretch. My back ached from the long flight. Grabbing my duffel bag from the overhead compartment, I made my way down the narrow aisle, following the crowd of passengers toward the exit.{/i}"

    narrator "{i}As I stepped off the plane and into the warm tropical air, I opened my phone before its battery dies out, pulling up Mateo’s last email.{/i}"

    unknown "\"I'll be waiting for you at arrivals, kuya. I'll be holding a sign with your name on it.\" (TEXT MESSAGE)"

    show bg airport with dissolve

    narrator "{i}I walked through the terminal - ARRIVALS, my eyes scanning the sea of faces around me. Families reunited, couples hugged, and people held up signs with names scribbled on them. But there was no sign of Mateo.{/i}"

    voice "voice/VOICE LINES EXTRA/Woman 1 Extra Lines/Woman Extra 1 Line 1.ogg"
    womanExtra1 "Ate! Welcome home!"

    manExtra1 "Friend! You finally arrived!"

    call extra_airport_carolers from return_extra_airport_carolers

    scene black with fade

    narrator "{i}The sun hung low in the sky, casting a golden orange glow over everything. My fingers fumbled in my pocket for the old family photograph there – the one that mom always carried. I pulled it out and stared down at it against the dim airport light, my thumb tracing the edges of the worn-out paper.{/i}"

    narrator "{i}There we were: Mom, Dad, me and Mateo. My dad stood in the center, his arm around my mom, both of them smiling so wide. I’m the goober on the left, awkwardly grinning, with my arms crossed, and there’s Mateo on the side with a corn cob that he’s using as a microphone.{/i}"

    narrator "{i}It felt like a lifetime ago. Could I even recognize him? The thought stings a little. We haven’t spoken at all since we left for the States. It’s only when mom and dad passed away that I received a handful of emails from him.{/i}"

    narrator "{i}I folded the paper and shoved it back into my pocket, feeling a pang of guilt rise up. I hadn't seen Mateo in over 20 years. My parents had left him here. When we moved to the U.S., they told me not to contact him, or even bring up his name.{/i}"

    narrator "{i}I’m here for you, Mateo.{/i}"

    narrator "{i}Kuya’s back.{/i}"

    show bg airport with dissolve

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile

    chace "Mmmm.... Where could he be?"

    narrator "{i}The air was thick and warm here in the Philippines, very different to the cold air back in the States. But there was a growing tension in the sky—the wind had picked up, and dark clouds were starting to gather. The storm was coming. I better find Mateo soon.{/i}"

    narrator "{i}People rushed past me, eager to begin their holidays, and reunite with their loved ones. I scanned the sea of faces in the arrivals hall, I suddenly saw it—a hand waving above the crowd. The sign clutched in the person’s grasp had my name written on it in large, cursive letters: Chace McShane.{/i}"

    narrator "{i}This was it. I threaded my way through the mass of people. But as I got closer, my steps slowed.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 07 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 07 
    with dissolve
    window show

    narrator "{i}It wasn’t a man standing there. It was a young woman. Her pink colored hair was long, cascading down her back, and she was smiling, waving at me.{/i}"

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile at left with move

    show maja C_normal at right with dissolve

    unknown "Kuya, over here! It’s me!"

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing

    chace "Oh um… hello there."

    narrator "{i}I glanced around, half-expecting to see Mateo nearby, but there was no one else with her. Confused, I approached her and stopped just short, pointing to the sign.{/i}"

    chace "Hey, uh… do you know Mateo? "

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile

    unknown "It’s me, kuya."

    narrator "{i}The word hit me like a punch to the gut. \"Kuya\"—older brother. Mateo used to call me that, but the voice saying it now was not what I expected.{/i}"

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_shocked at left

    chace "M-Mateo? Is that really you?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 1.ogg"
    maja "You can call me Maja, kuya. I don’t go by Mateo anymore."
    
    show chace alternate_outfit_pose_1_new_outfit_long_sad at left

    chace "I—I didn’t know, sorry."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 2.ogg"
    maja "Don’t worry, kuya. I, well, didn’t expect you to um... know this. It’s been a long time."
    
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy at left

    chace "Well… I’m-I’m happy for you! I- well… "

    narrator "{i}It felt like the world had shifted under my feet. I wanted to say something—anything—but the words wouldn’t come. All I could do was stand there, staring at this person in front of me, trying to reconcile the image of the boy I once knew with the woman standing before me now.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 3.ogg"
    maja "We should go, kuya. The storm’s getting worse."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left

    chace "Yeah. I didn’t know that there was gonna be a storm."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 4.ogg"
    maja "We’ll need to walk to my place. It’s not far."
    play sound storm_walk_rain loop fadein 0.8 volume 0.4
    show bg airport_storm_walk with dissolve

    show maja C_shy

    narrator "{i}Maja started walking, and I followed, my feet moving on autopilot. The walk to her place was supposed to be short, but it felt like miles{/i}"

    chace "So, do you live near here? "

    narrator "{i}Idiot. Of course she lives near here. Why would we even be walking to her place if it’s that far?{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 5.ogg"
    maja "Oh um... Y-yes, kuya."

    show maja C_normal

    chace "Great. That’s good to hear."

    narrator "{i}We walked in silence, the wind pushing against us as we made our way down a narrow street.{/i}"

    chace "..."

    narrator "{i}The air was thick with tension, and I could feel Maja glancing at me out of the corner of her eye every now and then, waiting for me to say something. But the words wouldn’t come.{/i}"
    stop sound fadeout 0.8
    show bg maja_house_lightsOn with dissolve

    narrator "{i}After what felt like an eternity, we finally reached her place—a very small house tucked away on a quiet street. Maja fumbled with her keys for a moment before unlocking the door and stepping inside.{/i}"
    show chace CP1_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 6.ogg"
    maja "Please, make yourself at home, kuya."

    show chace CP2_shy

    chace "Thank you, Mat- I mean, Maja. Sorry."

    show chace CP1_normal

    narrator "{i}As I stepped into Maja’s house, I had to duck slightly to avoid hitting my head on the low doorframe. The inside was smaller than I expected, cramped and bare. {/i}"

    narrator "{i}The walls were made of rough, uneven cinderblocks, with no paint to cover the cold, gray surface. The room smelled faintly of damp air and cheap detergent.{/i}"

    play sound thunder

    play music thunderstorm

    chace "Thank goodness we got inside before the storm poured. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 7.ogg"
    maja "Kuya, please close the door! "

    chace "O-Oh! Sorry!"

    play sound thunder

    show chace CP2_shy

    chace "*sighs* That was a close call, Maja. My laptop could’ve gotten soaked. "

    chace "Well, it’s a good thing you live nearby. I forgot to bring an umbrella with me. Thank goodness we’re here now. *nervous chuckle*"

    show chace CP1_normal

    narrator "{i}Maja shifted, glancing at the cinderblocks before her eyes met mine for a second.{/i}"

    narrator "{i}The single lightbulb hanging from the ceiling flickers now and then, casting a dull glow over the space. It’s dim, but the only thing lighting the room.{/i}"

    narrator "{i}A Christmas tree stood in the corner—small, barely a foot tall, its fake needles looking worn and uneven. It’s decorated with a handful of old, poorly made ornaments. The single string of lights wrapped around the tree blinks weakly, probably as old as the decorations themselves.{/i}"

    show maja casual_teddy_with_teddy_normal
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 8.ogg"
    maja "Umm… sorry it’s not much, kuya, but it keeps the rain out. "

    narrator "{i}Maja walked over to a small corner of the room, where she grabbed an old mat and a threadbare blanket. She yawned, clearly as exhausted as I am.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 9.ogg"
    maja "I doubt the boats are running tonight, though. Not in this storm. They might leave early morning, but... 3 AM is still a long way off."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 10.ogg"
    maja "You can sleep here in the meantime, kuya. I’m sorry. "

    show maja casual_teddy_with_teddy_normal
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 11.ogg"
    maja "Oh, are you hungry, kuya? I have some instant noodles that I Ican- "

    chace "I’ll be fine. Don’t worry.  "

    chace "I ate a lot of food at the airplane. It’s all good. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 12.ogg"
    maja "Your tour guide might be here before 3AM. But still, it will be a while. "

    show maja casual_teddy_with_teddy_normal
    narrator "{i}I nodded, glancing at the clock on the wall—barely 30 minutes past 6 PM. The storm howled outside. She smiled as she took another mat and spread it across the floor. A silence erupted between the two of us.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 13.ogg"
    maja "..."

    show maja casual_teddy_with_teddy_normal
    chace "..."

    narrator "{i}I nodded, unfolding the mat, and laying it down on the floor. The silence between us grew heavy. It pressed down on me, as thick as the humid air in the room.{/i}"

    narrator "{i}I should say something, but what? It feels like we’re strangers, and yet, she’s my sister. She yawns again, and I can’t tell if she’s waiting for me to speak or just wants to sleep.{/i}"

    narrator "{i}I think about my options. Should I talk to her? Or would it be better to just sleep and avoid the awkwardness?{/i}"
    
    label menu1:
        menu:
            "Talk about the Christmas tree." if "maja_christmas_tree" not in discussed_topics:
                narrator "{i}I glance at the small, worn-out Christmas tree in the corner. It looks like it’s seen better days, but it’s there, it’s color faded ornaments softly swaying through the wind.{/i}"

                chace "So, the Christmas tree... It’s really nice that you have one. "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 14.ogg"
                maja "What do you mean, kuya? "

                chace "I’m saying that it’s cute. Did you decorate it yourself? "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 15.ogg"
                maja "Umm… no, kuya. It was like that when I bought it for 60 pesos at the garage sale down the street. "

                chace "..."
                
                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 16.ogg"
                maja "..."

                chace "Yeah. Twelve days until Christmas, huh?  "

                chace "Hey! It reminds me of when we used to decorate together... before everything, you know? "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 17.ogg"
                maja "Yeah, before… umm… everything… "

                narrator "{i}She turns away, focusing on the weak flickering lights of the tree. The silence that follows feels suffocating.{/i}"

                narrator "{i}Wait. Did I mess things up? Stupid Chace. Stupid!{/i}"

                $ discussed_topics.add("maja_christmas_tree")
                jump menu1
            "Talk about how she got her name, Maja." if "maja_name" not in discussed_topics:
                narrator "{i}I shift uncomfortably, trying to think of something to say. Then it dawned on me. Maja blanca was the dessert we ate when we were kids. {/i}"

                chace "Maja... is your name from the dessert? Maja Blanca? "

                show maja casual_teddy_with_teddy_normal
                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 18.ogg"
                maja "Yeah. My... my adoptive father named me after it. Um... "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 19.ogg"
                maja "He used to make Maja Blanca for a living, before… before he died. "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 20.ogg"
                maja "When you guys… um… you know…, he took me in. Gave me that name because I didn’t have one... well, not one that mattered to anyone anymore."

                show chace alternate_outfit_pose_1_new_outfit_long_sad
                chace "I… I’m sorry, Maja. I didn’t know… "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 21.ogg"
                maja "Don’t worry, kuya.  "

                show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
                narrator "{i}She gives me a small, tired smile, but it doesn’t reach her eyes. Then another silence.{/i}"

                show maja casual_teddy_with_teddy_normal
                $ discussed_topics.add("maja_name")
                jump menu1
            "Talk about her life in the Philippines." if "maja_life" not in discussed_topics:
                chace "So... how’s life been for you here in the Philippines? "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 22.ogg"
                maja "It’s been... okay. I’ve made do. It’s just hard. I had to figure things out on my own. After Dad—my adoptive dad—died, I didn’t have anyone."

                narrator "{i}I swallow, guilt rising in my chest. I wasn’t here. I wasn’t there for her. For twenty years{/i}"

                chace "Maja, I- "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 23.ogg"
                maja "I-It’s fine, kuya. Please, don’t worry. You were over there, living your life. I was here. You don’t have to pretend to care now."

                narrator "{i}The conversation is making everything worse, reminding both of us just how long it’s been and how much has changed.{/i}"

                $ discussed_topics.add("maja_life")
                jump menu1
            "Just sleep.":
                narrator "{i}I pull the blanket over myself, the awkwardness between us too heavy to push through right now{/i}"

                chace "I think I’ll, uh... sleep now. You should rest too, Maja. "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 24.ogg"
                maja "Please do, kuya. I think Isagani will be here soon before 3am if the storm clears.  "

                jump common1

    label common1:
        chace "Isagani? Who’s that? "

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 25.ogg"
        maja "Your tour guide for Boracay, kuya. I asked him to keep an eye on you while you’re here. "

        chace "You know him? "

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 26.ogg"
        maja "Yeah he’s a very good friend of mine… one of the few I have. I figured it’d be easier if you had someone local to help you out."

        chace "Thanks, Maja. I... appreciate that. "

        play sound thunder

        narrator "{i}Maja flinches. The rain pounds against the windows, which are barely holding up, with their thin glass and frayed curtains fluttering from the draft that sneaks in.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 27.ogg"
        maja "Don’t mention it, kuya. Please. You must be tired. Let’s get some sleep. "

        narrator "{i}With that, she turns off the light and walks to her mat. I pull the blanket tighter around my shoulders and let the sound of downpour of rain lull me to sleep.{/i}"

        narrator "{i}Rain...{/i}"

        narrator "{i}Eventually, exhaustion took over, and I drifted off into a restless sleep{/i}"

    hide chace CP1_normal
    hide maja 
    with dissolve

    show bg maja_house_lightsOff
    show chace CP1_normal 
    with dissolve
    
    narrator "{i}I awoke to the sound of my phone buzzing relentlessly. I reached for it, squinting at the brightness of the screen in the dark room. Ugh. Of course.{/i}"

    narrator "{i}Derek. MY BOSS.{/i}"

    show chace CP1_angry2

    narrator "{i}I stared at the name flashing on the screen, irritation rising in my chest. A string of unhinged curses danced on the tip of my tongue.{/i}"

    narrator "{i}The storm hadn’t let up. If anything, it seemed to have gotten worse. The wind howled like some kind of banshee, slamming into the house as though trying to tear it apart.{/i}"

    narrator "{i}It wasn’t the first time my boss had done this—calling or messaging me at all hours, forgetting I was on vacation, acting like the world revolved around our project deadlines. I slid the phone open, already knowing where this conversation was going.{/i}"
    
    derek "Hey, Chace. My man! Our star performer! How’s it going? "

    derek "Listen, I know you're on vacation, but this can’t wait. Sorry to interrupt your lunch break. "

    narrator "{i}I blinked. Lunch break? I glanced at my phone. 12:31 AM. Midnight in the Philippines. Typical. He probably didn’t even bother to check the time zone.{/i}"

    chace "Boss. It’s midnight here. In the Philippines. Have you forgotten? "

    derek "I know, I know. Hey, listen. Like I said, can I have an update on the Jenkins-Harper project? Liz the motherf-"

    narrator "{i}Before I could tell him off, there was a loud knock on the door. I froze, still holding the phone to my ear, but not really paying attention to my boss’s ramblings anymore.{/i}"

    unknown "Maja! Maja, are you there? It’s me, Isagani! Let me in!"

    play sound thunder

    show chace CP1_normal

    narrator "{i}I shot a glance over at Maja, still dead asleep on another mat, completely oblivious to the noise{/i}"

    derek "So, we had to tell that b Liz that she needed to double check on the export file. Which she never did! Wait… Chace? Chace are you there? Hello?"

    narrator "{i}My boss was still talking, but I wasn’t listening.{/i}"

    chace "Later, boss. "

    derek "What? Later? We need this ASAP, Chace! Liz- "

    narrator "{i}I hung up, tossing the phone aside, and got to my feet. The mat creaked beneath me as I moved, and I quickly made my way over to the door, peeking through a small crack in the wooden frame.{/i}"
    narrator "{i}Through the pouring rain, I could barely make out the figure of a man standing there, his hand raised to knock again. His clothes were soaked through, his hair plastered to his face from the downpour.{/i}"

    unknown "Maja! It’s me! The storm’s still bad, but you wouldn’t believe what just happened! "

    narrator "{i}I hesitated for a second, unsure of whether to wake her. The storm outside seemed to have muffled everything inside the house, and Maja was still fast asleep, curled up tightly in her blanket.{/i}"

    unknown "Is Chace there already? Open up! It’s getting pretty chilly out here! "
    
    narrator "{i}As I reached for the handle, I could hear the wind howling even louder outside, rain lashing against the door like it was going to break through any second. Whoever Isagani was, he had picked one hell of a night to show up.{/i}"
    narrator "{i}I opened the door, and the storm hit me full force. The wind whipped rain into my face, and the roar of thunder echoed around us. Standing in the doorway, drenched from head to toe, was a man—probably Isagani.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 08 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 08
    with dissolve
    window show

    show chace CP1_normal at left with move

    play music isagani_theme

    show isagani C_normal at right with dissolve

    narrator "{i}He was... handsome. His hair clung to his face, dripping with rainwater. His skin was a warm, rich brown and his eyes were black.{/i}"
    show chace CP1_blush

    narrator "{i}For a second, I just stared, and to my surprise, my face flushed. I could feel a blush creeping up my cheeks, and I silently cursed myself for it. {/i}"
    narrator "{i}Isagani blinked, looking at me. He was clearly startled to see me.{/i}"

    isagani "Wait… Who are you? "

    show chace CP1_normal

    narrator "{i}I quickly shook it off, stepping aside so he could get out of the storm.{/i}"

    chace "P-Please just get in! "

    isagani "You’re right. Hold on… "

    narrator "{i}As if on cue, the wind outside howled even louder, the storm growing more intense by the second. Isagani quickly stepped inside, shaking off some of the rain that clung to him. I closed the door behind him, locking it.{/i}"
   
    narrator "{i}The wind howled louder, and the rain slammed against the walls. Isagani glanced out of the window for a bit.{/i}"
    
    play sound thunder

    isagani "I didn’t think that the storm was going to hit harder. Looks like I just made it in time. Thanks for that."

    chace "Yeah, it’s pretty bad out there.  "

    isagani "Are you… Chace? Maja’s brother by any chance? "

    chace "Y-Yes, that’s me.  "

    isagani "Are you alright? You look a bit... surprised. "

    chace "Uh, yeah. Just... wasn't expecting anyone. Maja mentioned you might come by, but I was expecting it to be at 3."

    chace "She’s over there, sleeping. I didn’t wanna wake her. "

    isagani "She always was a heavy sleeper. Good thing your plane arrived before the big storm hit. "

    stop music fadeout 1.0

    play sound thunder

    narrator "{i}Isagani rubbed his hands together, trying to warm himself up. He shivered slightly, pulling his soaked shirt tighter around himself. The lights flickered on and off.{/i}"
    
    narrator "{i}I glanced out the window. The rain was relentless, slamming down in sheets, making it impossible to see anything beyond the dark blur of the storm.{/i}"

    isagani "The storm might last the entire day. It's worse than they predicted. The boats definitely aren’t going anywhere for now."

    chace "Wait, the boats won’t be leaving? So, Boracay’s off the table? "

    narrator "{i}I sat down on the edge of the mat, trying to ignore the chill seeping through the thin blanket Maja had given me. The air felt damp, heavy with moisture, and the howling of the wind outside made it chillier.{/i}"

    isagani "For most people, yeah. Many of them have already checked in hotels here in Caticlan. But… "

    chace "But? "

    isagani "But there’s this guy… big-time daredevil. He’s been filming extreme stunts all over the world, and now he’s here."

    isagani "He wants us to sail to Boracay in the middle of this storm. "

    show chace CP2_shocked

    chace "What?! In this? Is he serious? "

    isagani "He thinks the storm will make for a more thrilling video. I mean, who doesn’t want to see a boat flying through waves like a rollercoaster?"

    chace "And you’re okay with that? "

    isagani "He’s paying a lot of money to make it happen. Enough that I couldn’t say no. "

    show chace CP1_normal
    play sound thunder noloop
    narrator "{i}Before I could respond, a deafening crack of thunder split the air, so loud it felt like the sky itself was tearing apart. The entire house shuddered under the force of it, and the lights flickered again, dimming for a moment before returning.{/i}"
    stop sound fadeout 0.0
    show chace CP1_scared

    narrator "{i}I jumped at the sound, my heart racing as the storm grew even more intense. Isagani barely flinched, though his eyes darted toward the window, gauging the weather.{/i}"
    
    narrator "{i}It did not wake Maja though. She was still sleeping soundly like a baby. {/i}"

    show chace CP1_normal
    
    isagani "That’s… definitely not a good sign. "

    show chace CP2_scared

    chace "You’re seriously thinking of sailing in this? "

    isagani "He said I can bring someone along if I want. Maybe you want to join since there will be no other way to get to Boracay."

    isagani "Besides, I’ve been through worse storms. But this one is something else. We’ll see how it looks in the morning. The daredevil wants to meet at the docks around 7 a.m."

    narrator "{i}I took a deep breath, the idea swirling in my mind. On one hand, it sounded exhilarating, a once-in-alifetime opportunity. But on the other hand, the storm outside was downright terrifying.{/i}"

    chace "What?! Let’s not get ahead of ourselves. What if the storm doesn’t let up? We could get caught out there."

    show chace CP1_normal
    play sound thunder noloop volume 0.65
    narrator "{i}Another rumble of thunder echoed through the air, this one deeper, more distant, but still menacing. The storm didn’t seem like it was going to let up any time soon.{/i}"
    stop sound fadeout 0.0
    isagani "Look, you don’t have to decide now. We’ll see how things are in the morning. But if you’re feeling adventurous… well, I wouldn’t mind the company."

    isagani "*yawn* We should try to get some sleep. The guy’ll be at the docks at 7 a.m., storm or not. "

    chace "Y-yeah, okay. Sleep sounds good. "

    isagani "I sometimes sleep here. Don’t worry, I sleep far from your sister. *chuckles* "

    narrator "{i}Isagani pulled a jacket from his backpack, using it to dry himself off before spreading it out on the floor as a makeshift mat. He sat down, stretching his long legs out in front of him, and glanced over at me with an easygoing smile.{/i}"

    isagani "Don’t worry about the storm too much. It sounds bad, but I’ve slept through worse. Besides. "

    isagani "You’ll need your energy if we actually end up sailing tomorrow. "

    narrator "{i}The wind slammed against the windows, rattling the frames like they might shatter any second, while the rain pounded on the roof so hard it felt like the whole house was caught in the center of a hurricane.{/i}"

    narrator "{i}Every time lightning flashed, the room lit up for a split second, casting sharp shadows on the walls, only for darkness to return as another clap of thunder echoed through the air.{/i}"
    
    play sound thunder
    
    narrator "{i}I pulled my blanket tighter around me, feeling the warmth wrap around my body. Maja was fast asleep on her mat, completely undisturbed by the thunder and lightning.{/i}"
    
    narrator "{i}I noticed an extra blanket folded near my mat. Without thinking too much about it, I grabbed the blanket and tossed it over to Isagani.{/i}"
    
    chace "Here. You look like you could use this. "

    isagani "Thanks, Chace. "

    show chace CP1_blush

    show isagani C_smile

    narrator "{i}He smiled at me again. I blushed as I lay back down on the mat, pulling the threadbare blanket over me. The wind screeched against the cinderblock walls, and the rain kept slamming down the tin roof like a thousand tiny hammers.{/i}"

    show isagani C_normal

    show chace CP1_normal
    
    label menu2:
        menu:
            "Ask Isagani about the daredevil." if "isagani_daredevil" not in discussed_topics:
                narrator "{i}I shifted slightly on the mat, clearing my throat quietly{/i}"

                chace "Hey..."

                narrator "{i}I whispered, unsure if he was still awake. His eyes fluttered open, and he turned his head slightly toward me{/i}"

                isagani "Yeah? "

                chace "So… about this daredevil. You mentioned him earlier. Who is he? "

                isagani "The White Devil. "

                chace "The what? "

                isagani "The White Devil. Do you normally watch streams online? "

                chace "Hmm no. I watch stuff, but I’m more into tech-related channels. You know, software reviews, coding tutorials, computer builds… algorithms and data structures, that kind of thing."

                chace "You know, there’s this amazing channel that breaks down neural networks and how they mimic human cognitive functions. And don’t even get me started on channels that feature blockchain technology."

                narrator "{i}The silence that followed felt like an eternity. Isagani looked at me, his expression unreadable. He forced a smile after I finished speaking.{/i}"

                play sound thunder

                narrator "{i}The storm outside seemed to mock me with a particularly loud crash of thunder. Good job, Chace. Real cool.{/i}"

                isagani "Oh… that sounds… nice. Well, the White Devil does these extreme stunts all over the world. You’ve probably seen one of his videos—jumping off cliffs, surfing in typhoons, that sort of thing."

                chace "And now he wants to sail in the middle of a storm for… views? "

                isagani "Pretty much.  I ain’t complaining though… he’s paying a fortune to make it happen. Guy’s got a serious death wish, but I can’t deny that the money’s good."

                play sound thunder

                chace "Is he really worth risking your life for? "

                isagani "I’ll be honest, Chace. It’s a gamble. But I’ve been sailing these waters for years. I know how to handle a storm"

                isagani "It’s hard to explain, but it makes you feel alive. "

                chace "Hmm...."

                isagani "But don’t worry. You don’t have to go if you don’t want to. "
                
                $ discussed_topics.add("isagani_daredevil")
                jump menu2
            "Ask Isagani about the weather." if "isagani_weather" not in discussed_topics:
                chace "Is this storm normal for this time of year? It feels… intense. "

                play sound thunder

                narrator "{i}Thunder boomed again, so loud it felt like it was right on top of us, followed by a long, low rumble that shook the entire house. The lights flickered, and I instinctively braced myself, feeling the floor tremble beneath me.{/i}"
                
                isagani "Yeah, it’s normal. Especially near the beach. The Philippines gets hit with all kinds of weather—storms, typhoons, heavy rains."

                isagani "You learn to live with it. When you’re this close to the water, storms come in fast, and they can hit hard."

                chace "Doesn’t it… bother you? "

                narrator "{i}I asked, huddling deeper into my blanket. {/i}"

                isagani "It’s just part of life here. The ocean, the storms… they’re all connected. You get used to the sound of the waves crashing and the wind howling. "

                isagani "It becomes like… what do you call that… white noise after a while. "
                
                $ discussed_topics.add("isagani_weather")
                jump menu2
            "Ask Isagani about Christmas in the Philippines." if "isagani_christmas" not in discussed_topics:
                narrator "{i}Lightning flashed again, illuminating Maja’s small, cluttered room for a split second.{/i}"
                
                narrator "{i}My eyes caught on the small Christmas tree in the corner—its plastic branches strung with faded tinsel and a few mismatched ornaments.{/i}"

                chace "Hey Isagani, what’s Christmas like here? In the Philippines, I mean. "

                narrator "{i}He looked at me for a moment, as if considering the question, then turned his gaze toward Maja’s old small Christmas tree.{/i}"

                isagani "Christmas here? Oh that’s right. You’ll be spending Christmas here. Twelve days remaining. "

                isagani "It’s just like that song. On the twelve days of Christmas my true love said to me 🎶"

                chace "I-It’s gave… not said, Isagani. It’s my true love gave to me 🎶"

                show chace CP1_blush

                narrator "{i}I blush, hearing Isagani say the words “true love”. Get yourself together, Chace. GET. YOURSELF. TOGETHER.{/i}"

                isagani "Christmas here is different from what you might be used to. We start celebrating pretty early—usually in September. Lots of lights, parols, Christmas carols on the streets. People go all out, even if they don’t have much."

                show chace CP1_normal

                chace "Even in storms like this? "

                show isagani C_happy

                isagani "Hahaha! Storms frequent this place. But it’s not that frequent that it ruins Christmas.  "

                isagani "I think you'd like it. There’s always something happening—Noche Buena, Simbang Gabi. People coming together and reuniting with family and loved ones. You’d see it once we arrive in Boracay."

                show isagani C_normal

                narrator "{i}I took a look at Maja, still soundly sleeping in her mat{/i}"

                chace "Reuniting with family, huh? Sounds nice..."

                narrator "{i}For a moment, we just sat there in the dim room, the storm still raging outside.{/i}"
                
                $ discussed_topics.add("isagani_christmas")
                jump menu2
            "Go to sleep.":
                chace "I think I’m gonna sleep. Good night. "

                show isagani C_smile

                isagani "G’night. See you when you wake up. "

                show isagani C_normal

                narrator "{i}I lay there, staring at the ceiling as the storm outside seemed to grow even more ferocious.{/i}"
                
                jump common2

    label common2:
        narrator "{i}I pulled the old, worn blanket tighter around me, feeling its roughness. It wasn’t much, but in this cramped space, it made me feel snug and comfy.{/i}"
        
        narrator "{i}I lay there, staring at the ceiling as the storm outside seemed to grow even more ferocious. My thoughts drifted towards my parents. How would they feel seeing me and Mate- I mean- Maja together after 20 years?{/i}"
        
        narrator "{i}Probably angry. They were the ones who didn’t want us to talk to each other anyway. What’s the big deal with them anyway? Why were they so adamant in leaving her here?{/i}"
        
        narrator "{i}I close my eyes. But the thoughts won’t leave. Leaving me unable to sleep.{/i}"
        
        show isagani C_stretch_smile

        narrator "{i}Isagani shifted next to the wall, his damp clothes drying out as he got comfortable. I watched him as he stretched out, resting his arms behind his head yet again. He caught my glance and gave me a smile.{/i}"
        
        show isagani C_stretch_confused

        isagani "You okay? "

        chace "Y-Yes, I’m okay. Just… this storm. It’s a bit intense. "

        narrator "{i}I lied. I didn’t want to air our ugly family drama laundry to him{/i}"

        show isagani C_stretch_smile

        isagani "Hahaha. It’s just the rain, man. You have to try staying at my house in Boracay once we get there. It rains a lot."

        show isagani C_stretch_nonchalant

        chace "You live in Boracay island? You have a house there? "

        isagani "Yeah, I do. Rains a lot, though. Especially during BER months. "

        play sound thunder
        
        show chace CP1_scared

        chace "MERCIFUL JESUS!! Oh god… I-I don’t think I’ll ever get used to something like this.  "

        show isagani C_stretch_smile

        isagani "Hahaha. That’s so cute. Don’t worry, I’m here. You know, I’m actually a pluviophile. "

        chace "A pluviophile? "

        show isagani C_stretch_normal

        show chace CP1_normal

        show chace CP1_blush

        narrator "{i}I asked, a bit surprised by the word. Wait… did he just call me cute? I could feel the heat rising in my cheeks{/i}"

        isagani "A pluviophile. It means someone who loves the rain. "

        show chace CP1_normal

        isagani "I find the rain calming. There’s something about it, the way it washes everything clean, the sound of it hitting the roof… it’s kinda like white noise."

        narrator "{i}I glanced out the small window, though the storm was too fierce to see anything clearly. The rain wasn’t just a gentle drizzle; it was a torrential downpour, accompanied by thunder that seemed to shake the walls{/i}"

        isagani "Just focus on the sound of the rain. Let it drown out everything else. Trust me, it’ll help. "

        narrator "{i}I closed my eyes again, this time letting myself fully relax. The warmth of the blanket, the steady rhythm of the rain, and the comfort of knowing I wasn’t alone in this storm—all of it began to ease the tension in my body.{/i}"

        chace "I… I think it’s working… "

        narrator "{i}Even though the storm outside raged on, I felt very very calm inside the small room, like a little world of its own. Safe.{/i}"

        show isagani C_stretch_blush

        isagani "Good night, Chace. "

        chace "Good night, Isagani. "

        show isagani C_stretch_sleeping

        narrator "{i}The storm became a soft lullaby, and before long, I began to sleep.{/i}"

    stop music fadeout 1.0
    
    hide chace CP1_normal
    hide isagani
    with dissolve

    jump part2

label part2:
    scene bg beach_morning with fade

    play music boracay_beach_xmas

    narrator "{i}I was walking along a pristine beach in Boracay. The sand was soft beneath my feet, and the cerulean water lapped gently at the shore.{/i}"
    
    narrator "{i}No storm. Just the sun’s rays shining glistening on the sea.{/i}"
    
    narrator "{i}Isagani was there beside me, walking barefoot through the sand, his brown skin glowing in the sunlight. He flashed that easy, confident smile, making me weak.{/i}"

    show chace SP1_smile at left
    show isagani S_normal at right
    with dissolve

    chace "Wow! Boracay’s so beautiful! I’m so happy you brought me here, Isagani. "

    isagani "See? Told you Boracay would be worth it. "

    chace "You were right. This place is amazing. "

    narrator "{i}He stopped walking and turned toward me, his eyes looking into mine.{/i}"

    isagani "Chace… there’s something I’ve been meaning to ask you. "

    show chace SP1_blush

    narrator "{i}Before I knew what was happening, Isagani stepped closer, his hand reaching up to gently cup the side of my face. {/i}"

    isagani "Can I? "

    narrator "{i}I didn’t answer, but I didn’t have to. I leaned in, closing the distance between us. My heart raced, and for a moment, everything felt right—perfect, even. And then…{/i}"

    hide chace SP1_smile
    hide isagani
    with dissolve

    stop music fadeout 1.0

    play music thunderstorm

    show bg maja_house_lightsOn 
    show chace CP1_sleeping at left
    show maja C_normal at right
    with dissolve

    chace "Zzzzzz….. Mmmm… "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 28.ogg"
    maja "Kuya? Kuya… "

    chace "Isagani, please… we just met… "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 29.ogg"
    maja "What? Hmm… Kuya… "

    chace "D-don’t stop… I-I…. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 30.ogg"
    maja "Kuya, wake up. Kuya? "

    show chace CP1_normal at left

    narrator "{i}I opened my eyes groggily, my mind still caught between sleep and waking. Maja was leaning over me, gently nudging me.{/i}"
    
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 31.ogg"
    maja "It’s 7:20 am, kuya. "
    
    narrator "{i}I blinked rapidly, trying to adjust to the light spilling into the room despite the storm still raging outside. Maja walked to the small kitchen area. {/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 32.ogg"
    maja "Gani’s outside waiting for the daredevil and his cameraman. They’re running late because of the storm. He wanted to make sure you were ready."
    
    narrator "{i}I sat up quickly, suddenly aware of the time. I looked outside through the small window, rain still pounding down in relentless sheets.{/i}"
    
    chace "The storm is still falling hard, isn’t it? "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 33.ogg"
    maja "Yeah it is, kuya. But they’re determined. Gani said the daredevil is eager to film this storm. "

    chace "Gani? Oh you meant Isagani. Yeah, he must be crazy if he wants to sail in this storm. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 34.ogg"
    maja "You haven’t seen him in action yet, kuya. Gani’s a pro; he knows how to handle a boat in rough weather."

    show chace CP3_shy

    narrator "{i}I ran a hand through my hair, glancing over at the table. A familiar scent reaches me.{/i}"

    narrator "{i}I could see five instant noodle cups lined up on the table, steam rising as she heated water in a small pot. A bunch of fried fish and some greens are on top of some cheap plates.{/i}"

    show chace CP1_normal

    window hide

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 01 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 01 
    with dissolve

    window show

    chace "You didn’t have to make breakfast. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 35.ogg"
    maja "It’s just noodles, kuya. Some tuyo, kangkong and some eggs. And I figured you’d be hungry since we didn’t eat dinner last night."

    narrator "{i}I opened my mouth to say something—maybe to thank her, maybe to apologize—but the words got stuck in my throat. Instead, I just sat down at the table, staring at the food.{/i}"

    chace "Tuyo and kangkong, huh? Thanks… I-I kinda missed this… "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 36.ogg"
    maja "It’s for your breakfast, kuya. I’m still boiling some eggs for you, Isagani and the two guests. "

    chace "Instant noodles, tuyo, kangkong, and boiled eggs… "

    narrator "{i}After a few minutes, Maja brought the pot over to the table and carefully poured the boiling water into the cups, one by one. The steam rose between us, a silent barrier as we both watched the noodles soak.{/i}"
    narrator "{i}She dropped a few of the boiled eggs on a plate, setting it in the center of the table.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 37.ogg"
    maja "It’s not much, but it’s all that I have. Sadly, I wasn’t able to buy rice yesterday. "

    narrator "{i}I heard the door creak open, followed by the sound of the wind and rain. Isagani stepped inside, shaking off the rain from his hair, his brown skin glistening from the downpour.{/i}"

    show maja C_normal at center 
    show isagani C_normal at right
    with dissolve 

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 38.ogg"
    maja "How was it, Gani? "

    isagani "Storm’s still brutal. But we’re leaving soon. "

    show chace CP2_scared

    narrator "{i}I blinked, not fully awake but already feeling a knot in my stomach at the thought of heading out into this storm. Before I could say anything, another person stepped in.{/i}"

    show chace CP1_normal
    show maja C_normal at midleft 
    show isagani C_normal at center
    with move

    show liang at midright with dissolve

    window hide

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 09 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 09
    with dissolve

    window show

    stop music fadeout 1.0

    play music liang_theme

    unknown "Uh, hey. Sorry, hope we’re not interrupting anything. "

    narrator "{i}He was carrying a camera bag slung over his shoulder.{/i}"
    
    unknown "I’m Liang. I’m the assistant of the White Devil. Nice to meet you all!  "
    
    isagani "This guy’ll be our cameraman. Neat huh? "

    liang "I always film the devil himself. I don’t really do the stunts but I always do the filming. I would die if I do them lol. Haha."

    isagani "Liang, this guy right here is Chace. And his sister Maja. "

    chace "Nice to meet you. I’m Chace. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 39.ogg"
    maja "Nice to meet you too. I’m Maja. "
    
    narrator "{i}Maja merely glanced at Liang before turning back to her noodles, her face still unreadable.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 40.ogg"
    maja "Please, help yourself to the food. "

    liang "Thank you, miss. Anyway, is the boat ready, Isagani? "

    isagani "Yeah. We’re good to go once we finish eating. Where’s the devil by the way? "

    liang "He’s probably taking some pictures for his stories. He won’t take long. "

    play sound thunder

    liang "Ahhh!!  "

    chace "Liang, are you okay? "

    liang "Holy hell, that was scary. I’m fine, don’t worry. Oh god. "

    show maja C_shy
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 41.ogg"
    maja "Please have a seat. Make yourselves comfortable. "

    liang "Thanks. This is such a cute house by the way.  "

    show chace CP1_smile at left

    narrator "{i}I nodded, offering a polite smile, though the storm outside was making it hard to hear him clearly.{/i}"

    show chace CP1_normal at left

    liang "Heard you’re tagging along for the ride. "

    show isagani C_smile

    narrator "{i}I glanced at Isagani, who smirked.{/i}"

    chace "We’ll see about that. "

    stop music fadeout 1.0

    narrator "{i}A tall man stepped through the door, his white hair slicked back from the rain, his eyes cold and calculating as he scanned the room, sizing up the surroundings.{/i}"
    
    window hide

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 10 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 10
    with dissolve

    window show

    play music joonho_theme

    show white at right with dissolve

    white "Thirty minutes. We’ll leave in half an hour. "

    show isagani C_normal

    narrator "{i}Isagani nodded, his usual laid-back demeanor replaced with something more serious.{/i}"
   
    isagani "Got it. We’ll be ready. "

    white "The storm isn’t going anywhere, so we need to make the most of the window we’ve got. "

    liang "Yes, sir. I have the camera ready and everything. "

    narrator "{i}Maja quietly set five noodle cups on the table, along with the boiled eggs, as the storm outside crashed louder than ever. Thunder cracked through the sky, making the small house shake slightly.{/i}"
    
    show maja C_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 42.ogg"
    maja "Please have a seat, sir. "

    show white C_smile

    white "Thank you, miss. "
    
    narrator "{i}The White Devil took a seat and, without hesitation, reached for one of the noodle cups. He took some of the tuyo and kangkong that Maja had placed on the table, and to my surprise, he began to eat intensely.{/i}"
    
    stop music fadeout 1.0

    show chace CP1_shy

    narrator "{i}It’s my chance. I heard that he’s a famous streamer. Now I’m sitting next to him! It’s my chance to ask him something! What should I do{/i}"
    
    play music thunderstorm

    label menu3:
        show chace CP1_normal
        show maja C_normal
        show isagani C_normal
        show white
        menu:
            "Ask if he likes the food here." if "joonho_food" not in discussed_topics:
                chace "You guys ever had tuyo before? "

                show white C_smile

                white "I’ve had it many times while visiting some of the more remote places in the Philippines. I love it. "
                
                narrator "{i}He looked at me, peeling the shell of the boiled egg with his hands.{/i}"

                white "It tastes better with some eggs and vinegar. "

                liang "I have tasted tuyo before. Not really a big fan though. Too bony. "

                show maja C_smile

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 43.ogg"
                maja "Umm… what about other Filipino dishes like Adobo? Have you guys tried it yet? "

                show isagani C_happy

                isagani "Kare-kare? Sisig? Oh! You should try Lechon! "

                show white C_angry
                show isagani C_normal

                white "Look, this isn’t my first time in the Philippines. Settle down. I’ve had Filipino food a few times before."
                
                liang "Guys, I’m also Filipino Chinese. I live here. And this has been boss’ seventh visit here in the Philippines. I’m pretty sure we’re very familiar with Filipino dishes."

                show white

                white "I don’t like Sinigang, though. "

                show chace CP1_shocked

                chace "What? Sinigang is like the national dish! Every Filipino loves- "

                isagani "I don’t really like Sinigang either. "

                liang "Same. It’s just too sour for me and my sister. We don’t make sinigang at all at our house. "

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 44.ogg"
                maja "I’d take tinola over sinigang any day of the week. The ginger broth is more soothing to me. "

                chace "Wow. So I’m the only one here who actually loves sinigang? Come on, there’s no way. "

                liang "Bistek Tagalog is underrated. Both me and boss think that it’s better than sinigang. "
                
                show chace CP1_smile

                chace "What? Sinigang is a national treasure! The way the sour broth just works with the rice and the vegetables... especially on a rainy day like this. It’s perfect!"
                
                show white C_smile

                narrator "{i}The White Devil smirks and takes another bite out of the hard-boiled egg in his right hand.{/i}"
                
                white "Maybe it’s just a taste thing. You like tech, right? I like extreme sports. Same difference. Food’s personal. Being Filipino or Korean doesn’t have anything to do with it."

                chace "You have a point there. "

                narrator "{i}I take some kangkong and put it in my mouth. Delicious.{/i}"
                $ discussed_topics.add("joonho_food")
                jump menu3
            "Ask about his adventures." if "joonho_adventures" not in discussed_topics:
                narrator "{i}I finished a bite of noodles, my eyes drifting between the White Devil and the cup in front of him.{/i}"
                
                chace "So, Mr. White Devil sir, what’s been your craziest adventure while filming? "
                
                narrator "{i}He paused mid-bite, lifting his chopsticks slightly as if considering the question. He was holding a piece of kangkong between the sticks, eyeing it thoughtfully before placing it in his mouth.{/i}"
                
                white "What do you mean? "

                show chace CP1_shy

                chace "Well… I mean… "

                liang "I think he’s asking about our other adventures besides the Philippines. "

                show chace CP1_normal

                chace "Well… sailing in a storm like this feels extreme, but I bet you guys have been through worse. "

                liang "We have those uploaded on our stream channel. I can send you a link- "

                white "Craziest adventure? There’ve been plenty. But I think the wildest one was when I went diving with great white sharks off the coast of Australia."
                
                show chace CP1_shocked

                white "No cage. Just me, the sharks, and the ocean. It was... intense. "

                show isagani C_sad

                isagani "Really? You dived... without a cage? "

                liang "Dude. The raw footage we have was insane. The way the shark swam right up to him—thought we were going to lose him for a second there."
                
                isagani "Holy…  "

                show isagani C_normal

                white "But that’s the point, isn’t it? No one tunes in to see something safe. They want the thrill. "

                show white C_smile

                narrator "{i}The White Devil smiled as he took another calculated bite of his cup of noodles.{/i}"

                white "The danger. "

                show white

                show maja C_blush

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 45.ogg"
                maja "He’s so cool… *whispering to herself* "

                show chace CP1_normal

                chace "What was it Maja? "

                show maja C_shy

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 46.ogg"
                maja "N-nothing, kuya.  "
                $ discussed_topics.add("joonho_adventures")
                jump menu3
            "Ask about his plans for Christmas." if "joonho_christmas" not in discussed_topics:
                show chace CP1_smile

                chace "So… Mr. White Devil… what are your plans for Christmas?  "

                show isagani C_smile

                isagani "Oh yeah that’s right… You doing anything special? "

                show chace CP1_normal

                narrator "{i}For a moment, he seemed to draw a blank, staring at me with a look that suggested he hadn’t even thought about it.{/i}"

                white "Uh… maybe get some sleep? Maybe rewatch some basketball games… wrestling… I dunno. "

                narrator "{i}That was it. No elaboration, no excitement. He shrugged, returning to his noodles as if the question hadn’t really interested him.{/i}"
                
                show white C_sad
                show isagani C_normal

                white "I don’t really do much for Christmas. Just another day. "

                narrator "{i}Liang took a bite of his hard-boiled egg and looked at us. He wipes his glasses as he spoke.{/i}"
                
                liang "Sir doesn’t really celebrate Christmas. So it’s not really a big deal for him. "

                isagani "Really? I didn’t know! "

                show maja C_sad

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 47.ogg"
                maja "Oh… that’s too bad. "

                liang "You should see him on Christmas Day—he’s probably going to be editing videos or catching up on sleep!"

                $ discussed_topics.add("joonho_christmas")
                jump menu3
            "Continue eating.":
                show white C_smile

                narrator "{i}The White Devil took a bite of the boiled egg and the kangkong. He glanced at Maja, giving her an appreciative nod.{/i}"
                
                white "These are really good. Amazing. "

                show maja C_blush

                narrator "{i}Maja blushed slightly, trying to hide it by looking down at her cup.{/i}"
                
                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 48.ogg"
                maja "It’s nothing special… just boiled eggs and some kangkong. "

                show maja C_shy

                narrator "{i}Maja smiled shyly as he complimented her cooking. I couldn’t help but think to myself, those are just boiled eggs.{/i}"
                
                narrator "{i}But Joon-ho’s compliment seemed to mean something to her, so I let it slide, quietly finishing my meal as the rain poured on outside{/i}"

                show maja C_normal
                
                show isagani C_smile

                narrator "{i}The tuyo was running out, and before I could think about it, Isagani slid some of his onto my plate with a smile.{/i}"
                
                isagani "There you go, Chace.  "

                show chace CP1_blush

                chace "T-Thanks, Isagani. "
                jump common3
    
label common3:
    play sound thunder

    show chace CP1_scared at left

    chace "AHHHH!!! "

    liang "WAAHHH!! "

    narrator "{i}I jumped, startled, and Liang screamed beside me, gripping the edge of the table for dear life.{/i}"
    
    show white
    show isagani C_normal

    narrator "{i}The White Devil rolled his eyes. He calmly took another sip of water, and wiped his mouth with a napkin{/i}"

    white "It’s just thunder. Settle down. "

    isagani "Umm… Are you okay, Chace? "

    show isagani C_smile

    narrator "{i}I shot a quick look at Isagani, who seemed slightly amused by the whole thing, though he was doing his best to keep calm.{/i}"

    show chace CP1_normal at left
    
    show chace CP2_shy

    chace "I’m fine… Was just startled. *nervous chuckle* "

    show chace CP1_normal

    show isagani C_normal
    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 49.ogg"
    maja "So, what are you planning to do when you get to Boracay? "

    liang "Oh, we booked a place at Hernen Resorts. Pretty fancy! We’ll be there until after New Year’s, so I guess we’ll be staying through Christmas."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 50.ogg"
    maja "Hernen Resorts, huh? I’ve heard it’s really beautiful there… great view of the ocean. Must be nice, spending Christmas in such a fancy place"

    chace "You’re staying for that long? I figured you’d be off on another adventure right away. "

    white "We’re taking a break from anything extreme after this boat business. We need some time to recharge."

    liang "We both thought that a little peace and quiet after a crazy year is just what we need. "

    show white C_smile

    narrator "{i}The White Devil smiled, leaning back in his chair as he casually picked at the remains of his meal.{/i}"
    
    white "Maybe do a little sightseeing? Probably. "

    isagani "Well, if you’re just going to tour Boracay, why not join me and Chace? I’ll be touring Chace around the island once I get there. "

    isagani "You and Liang can come along. Nothing extreme - just a chill tour of the island. "
    
    narrator "{i}Liang, sitting across from me, looked nervously at his boss, awaiting his response to Isagani’s offer.{/i}"
    
    liang "So, uh… boss? What do you think? Should we join them? "

    white "If we survive this first. "

    play sound thunder

    show chace CP1_scared
    show maja C_normal

    chace "S-Survive? "

    liang "Oh, no, no! H-He’s just joking! Right, boss? It’s just a joke! "

    white "Yeah. Just a joke. "

    show white

    narrator "{i}His gaze remained steady, his smirk fading slightly as he looked between us. It was the kind of \"joke\" that wasn’t reassuring at all. Was it really a joke though?{/i}"

    show isagani C_smile

    isagani "You should come, Chace. We’ll all be safe together, I promise. "

    show chace CP1_normal
    show isagani C_normal

    narrator "{i}The White Devil glanced at his watch. He stood up abruptly, pushing his chair back with a soft scrape against the floor. His movements were smooth, deliberate—controlled in a way that made him seem even more intimidating.{/i}"
    
    white "Alright, thirty minutes is up. We should get moving. "
    
    narrator "{i}Liang followed, quickly standing up and grabbing his bag. He looked at me and Isagani.{/i}"

    liang "We’ll wait for you guys at the boat. "

    narrator "{i}The White Devil paused for a moment and turned toward Maja, giving her a curt nod{/i}"
    
    show white C_smile

    white "Thanks for the meal. "

    narrator "{i}He flashed a brief smile that didn’t quite reach his eyes. He looks at Liang.{/i}"

    liang "Yeah, thanks so much! The food was great.  "
    
    show white

    narrator "{i}With that, they both left, stepping out into the storm without a moment’s hesitation, their figures quickly swallowed by the downpour of the rain and heavy wind.{/i}"
    
    narrator "{i}Isagani stood up next, stretching slightly. He ran a hand through his hair.{/i}"

    isagani "Come on, Chace. It’s time to go. Time to go to Boracay. "
    
    show chace CP2_sad

    narrator "{i}I hesitated, my eyes flicking over to Maja, who was sitting next to me. This was the first time I’d seen her in so many years and we’ll be spending Christmas apart. She met my eyes.{/i}"
    
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 51.ogg"
    maja "You should go. There’s no sense in staying here. You came to see Boracay, right? You deserve to be happy, kuya."

    chace "Maja, I- "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 52.ogg"
    maja "It’s okay. We’re adults now, kuya. We’re not kids anymore. Just… go with Isagani. He’ll take care of you. I’ll be fine here. I’m used to it."

    show chace CP1_normal

    isagani "You’ll have a little more time to catch up once you’re done with Boracay. You’ll be back here for your homebound flight, right?"

    chace "Alright. I’ll go. "

    isagani "Awesome! Now, let’s get you out of here before we’re all washed away by the storm. "

    isagani "Thank you again, Maja. I’ll make sure Chace is safe. "

    show bg road_w_trees with dissolve
    
    narrator "{i}We stepped out into the storm, the door slamming behind us as the wind howled through the narrow streets of the village. {/i}"
    
    narrator "{i}The rain was so heavy it felt like being pelted by stones. The sky was a deep, angry gray, and the horizon was barely visible through the mist of rain.{/i}"
    
    narrator "{i}As we reached the dock, I could see the small boat rocking wildly in the water, tethered to the pier. Liang was already there, holding onto the edge of the boat for dear life.{/i}"
    
    narrator "{i}The White Devil stood nearby, his white hair now soaked through, but he didn’t seem to care. He was staring out at the horizon. He looked at us and gave a short nod.{/i}"
    
    narrator "{i}Isagani stopped just short of the pier, turning to me with a grin.{/i}"
    
    show chace CP2_shy

    isagani "Ready, Chace? "

    chace "*nervous chuckle* Ready as I’ll ever be, I guess. "

    show chace CP1_normal
    
    show maja C_smile

    narrator "{i}Maja stopped a few paces behind us, her arms crossed. I looked at her one more time. She smiled softly.{/i}"
    
    chace "Thanks, Maja. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 53.ogg"
    maja "Take care, kuya. "

    show maja C_normal
    
    narrator "{i}I tried to swallow the lump forming in my throat. Was that it? Twenty years apart—and this was supposed to be our reunion? Just a few words, a hurried goodbye, and the feeling of leaving her behind, again.{/i}"
    
    hide chace CP1_normal 
    hide maja C_normal
    hide isagani C_normal
    hide liang 
    hide white 
    show bg black
    with dissolve

    ychace "Don’t listen to them, Mateo. They’re stupid. "

    ymaja "But… teacher said we’ll grow old. We’ll be adults and we’ll all be too busy… "

    ychace "We’ll always spend Christmas together, Mateo. No matter what. We’re family. "

    ymaja "You promise, kuya? "

    ychace "I promise, Mateo. "

    show bg road_w_trees
    show chace CP1_normal at left
    show maja C_normal at midleft
    show isagani C_normal at center
    show liang at midright
    show white at right
    with dissolve

    narrator "{i}I turned around, my shoes sinking into the wet ground as I took heavy steps back toward Maja. She was still standing there, arms crossed, watching us.{/i}"

    show isagani C_angry

    isagani "Hey! Where are you going? "

    show isagani C_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 54.ogg"
    maja "Kuya? What are you doing? "

    chace "Come with me to Boracay, Maja. "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 55.ogg"
    maja "What?! "

    chace "Come with me. You shouldn’t stay here alone. It’s Christmas.  "

    chace "We should be together, like we promised when we were kids. Remember? I know it’s been years, but we’re still family, Maja."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 56.ogg"
    maja "Kuya, I-I don’t have any money. I don’t know how I could pay for anything there. "

    chace "You don’t need money. It’s all on me. I want you to come. Please, Maja. I don’t want to leave you behind. Not this time."

    play music maja_theme

    narrator "{i}She looked at me surprised, then at the stormy sea behind us. But before she could respond, Isagani stepped forward, his grin wide and warm.{/i}"
    
    isagani "I think it’s a great idea. Christmas should always be with family. The more the merrier, right? "

    liang "Agreed! Uh… is that okay with you, boss? "

    narrator "{i}The White Devil didn’t even glance up. He shrugged, turning back so I can’t see his expression. He had an air of indifference, but there was no objection either.{/i}"
    
    white "Do whatever you want. "

    show maja C_smile

    narrator "{i}Maja’s face brightened at the idea. The hard mask she had worn since I arrived melted away, and for the first time, she grinned widely.{/i}"
    
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 57.ogg"
    maja "OMG! Okay, wait here. I’ll pack my stuff real quick, kuya! "

    show maja C_normal

    narrator "{i}Before I could say anything, she darted back toward the house, her footsteps splashing in the puddles on the ground{/i}"
    
    liang "Just don’t take too long! The storm is getting stronger! "

    isagani "Looks like your sister’s excited to go for. Family’s what matters. You did the right thing. "

    chace "Thanks, Isagani. "

    narrator "{i}Maja returned in what felt like record-breaking speed, clutching a small suitcase. I felt like she just tossed in whatever clothes she could find in there.{/i}"
    
    chace "That was fast, Maja! What did you bring? "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 58.ogg"
    maja "My swimsuit, duh, kuya! "

    liang "Guys, hurry up! We need to get the boat running! "

    isagani "Coming! C’mon guys!"  

    narrator "{i}The storm was relentless as we made our way to the boat. Rain lashed against our faces, and the wind whipped through the air, almost as if the sky itself was trying to stop us from setting sail.{/i}"
    
    narrator "{i}Isagani carried Maja’s small suitcase effortlessly, and he tossed it into the boat. {/i}"

    jump part3

label part3:
    scene bg boat_thunderstorm
    show chace CP1_normal at left
    show maja C_normal at midleft
    show isagani C_normal at center
    show liang at midright
    show white at right
    with fade

    stop music fadeout 1.0

    play music thunderstorm_waves
    
    narrator "{i}The boat rocked violently in the churning water, making it difficult to even stand. Isagani turned to me, offering a hand as I stepped gingerly aboard. He pulled me on, and I stumbled into the boat, gripping the side as it swayed beneath me.{/i}"

    narrator "{i}Maja followed, Isagani helping her as he helped me. She stumbled into the boat just like myself. Liang was holding on at the other side of the boat.{/i}"
    
    white "Are you okay? Can you stand? "

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 59.ogg"
    maja "Yes, I’m fine. Thank you, Mr. White. "

    play sound thunder

    chace "Ahhh!!! "

    liang "Waahhhh!!! "

    narrator "{i}The boat rocked back and forth; the storm’s fury visible in every wave that crashed against the hull. The sea was a black, swirling mass of chaos, with white foam spraying into the air like shards of glass.{/i}"

    isagani "Chace, Maja, grab onto something. I’ll start the boat now! "

    narrator "{i}Isagani moved quickly to the motor. He revved the engine, and the boat lurched forward into the storm. Maja and I grabbed onto the side of the boat.{/i}"
    
    white "Get the camera ready. "

    stop music fadeout 1.0

    play music isagani_theme

    narrator "{i}Liang, with his camera in hand, glanced at the raging sea. He had a playful grin on his face. The camera had some plastic wrapped around it – probably to protect it from the rain.{/i}"

    liang "Ready for action, boss! Just waiting for your go signal."

    narrator "{i}The White Devil, standing tall despite the tumultuous waves, turned to Liang with a nod.{/i}"

    liang "Hey everyone! It’s yo boi Liang! Welcome back to the White Devil’s latest adventure!"

    liang "We’re here, sailing through one of the worst storms to hit the Philippines this year, and we’re going to Boracay in the middle of it!"

    narrator "{i}Liang pointed the camera on the dark grey clouds and on the raging black sea. Then to The White Devil’s face as he gazed out into the storm, not even flinching.{/i}"

    white "This is not for the faint of heart, folks. Hold on tight. Me and Liang here are going to conquer this."

    narrator "{i}Liang leaned toward the camera, a smile breaking through his soaked face.{/i}"

    liang "This is going to be so epic, guys!! Just us, the storm, and the ocean. Kids, if you’re watching this, know that we’re doing it so you don’t have to."

    narrator "{i}Suddenly, a massive wave rose ahead of us, towering like a wall of water. Isagani steered the boat sharply to the side, his grip on the wheel tight as the boat groaned under the pressure.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 60.ogg"
    maja "Ahhhh!!"

    narrator "{i}We hit the wave at an angle, the boat tilting precariously, and for a split second, it felt like we might flip over.{/i}"

    isagani "Hold on, guys! Expect more waves just like that!"

    narrator "{i}The White Devil pointed at the sky, where another crack of lightning split the clouds. Liang swung the camera to follow him, capturing every moment of the dramatic scene.{/i}"

    narrator "{i}The boat jolted again, and another wave slammed into the side, sending cold, salty water spraying over all of us. I thought about the laptop in my bag. Hopefully it doesn’t get too wet.{/i}"

    liang "Woohoo!! This is insaaaaaneeee, folks!!"

    white "Hopefully we’ll get to Boracay in half an hour."

    narrator "{i}The boat lurched again as Isagani skillfully guided us through the chaotic waters. The storm only seemed to grow stronger the farther we went.{/i}"

    narrator "{i}The wind was very strong, and the rain was relentless. Every few seconds, a flash of lightning would light up the sky, revealing the massive waves around us, crashing against the boat with terrifying force.{/i}"

    isagani "We’re halfway to Boracay, boss! Just a few more minutes!"

    white "That’s my boy! Keep going and don’t stop!"

    liang "You heard them folks! We’re halfway there and we won’t stop until-"

    narrator "{i}Maja clung to the side of the boat.{/i}"

    show chace CP1_scared

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 61.ogg"
    maja "Kuya, are you alright? You seem frightened."

    chace "Me? Frightened? No… Pft…"

    show chace CP1_normal

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 62.ogg"
    maja "Haha. Don’t worry, kuya. I trust Isagani. He’s the best sailor I know. I wouldn’t come if I didn’t have faith in him."

    show maja C_normal

    stop music fadeout 1.0

    play music joonho_theme

    narrator "{i}I took a deep breath. I ZERO knowledge about boats. All I knew was that I trusted Isagani. He seemed in control, even if the storm felt like it would swallow us whole and topple over our boat.{/i}"

    narrator "{i}The camera kept rolling, capturing every terrifying moment of the awful storm. Liang was bouncing on his feet, clearly feeling off the adrenaline rush of the situation.{/i}"

    narrator "{i}Liang was now pointing the camera toward Isagani, capturing his handsome face as he steered the boat through the storm. The White Devil wrapped his arm around him.{/i}"

    liang "This guy’s the real MVP! We couldn't have gotten through this storm with anyone else!"

    white "You’re doing a great job, brother."

    isagani "Just doing my job, boss."

    narrator "{i}As the storm raged on, the boat pitched and rocked harder than ever. The wind howled, and the rain poured down in sheets. Liang continued the stream.{/i}"

    liang "So brother Isagani, what do you think about our trip so far?"

    isagani "I’ve never seen a storm like it! I don't think anyone's ever had a boat ride through a storm this intense. And yeah, this is INSANE, but we're making history right here!"

    white "You’re damn right we are."

    narrator "{i}The White Devil stood calm and tall at the front of the boat, gave a subtle nod as the camera focused on him. His soaked white hair clung to his face.{/i}"

    chace "Wait… Ugh… My back hurts from sitting too much. I need to stretch I-"

    show chace CP1_scared at left

    narrator "{i}Suddenly, the boat lurched violently to the side.I tried grabbing the edge of the boat to steady myself, but my wet hands slipped, and before I knew it, I crashed straight into Liang, almost knocking him over the side.{/i}"

    liang "Holy- Whaaaa!!!"

    narrator "{i}His camera swung wildly as we both wobbled on the deck like drunken sailors. He barely managed to keep his footing as I bumped into him again, my feet sliding across the slippery floor.{/i}"

    liang "C-Chace! Watch it!!"

    narrator "{i}The camera slipped from his grasp just as we collided once more. He yelled, trying not to laugh.{/i}"

    narrator "{i}The White Devil reached out and caught the falling camera midair, all while keeping his balance like nothing had happened. With a smirk, he pointed the lens directly at us, capturing me and Liang in a tangled mess, struggling to regain our footing.{/i}"

    isagani "Guys, are you okay?"

    liang "Umm… Don’t mind us, folks. Slight technical difficulties! Back to you, White Devil!"

    narrator "{i}The White Devil instinctively aimed the camera onto himself, shifting the attention from us to him again.{/i}"

    white "So we’re making waves, fellas. Don’t you know that Thunderstorms can happen in any season?"

    narrator "{i}Maja hurried to assist us. Liang and I got to our feet, attempting to regain our footing.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 63.ogg"
    maja "Are you guys okay? Were you hurt?"

    liang "We’re fine. Thank you, miss. Appreciate it."

    show chace CP1_normal at left

    show chace CP1_shy

    chace "I, uh—yeah, sorry about that, Liang. My bad."

    liang "We're gonna be a meme after this one, man. ‘Two guys get yeeted by the storm.’"

    show chace CP1_normal

    narrator "{i}I groaned, wiping some of the rain off my face as the boat finally steadied again. Liang approached the White Devil and both of them did some Q&As from the fans. In this storm? Really?{/i}"

    narrator "{i}A few more minutes passed and the coastline of Boracay came into view. The chat was buzzing with excitement as Liang zoomed in on the approaching island, giving the stream a glimpse of the iconic white sand beaches, now blurred by the storm.{/i}"

    show isagani C_happy

    isagani "We’re almost there, guys!"

    chace "Yeah! We’re almost there! Look at the island!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 64.ogg"
    maja "You’re amazing, Gani!"

    show isagani C_normal

    liang "We’re almost there, folks! Just a few more minutes before we arrive at Boracay!"

    show white C_smile

    white "Not bad, huh? See? A little storm is no match for us."

    show white

    narrator "{i}The boat bumped hard against the dock, jerking us all forward. Isagani called out as he cut the engine.{/i}"

    jump part4

label part4:
    scene bg black 
    show chace CP1_normal at left_1
    show maja C_normal at left_2
    show isagani C_normal at left_3
    show liang at right_1
    show white at right_2
    with fade

    stop music fadeout 1.0

    play music thunderstorm_waves

    isagani "Okay, that’s our cue. We’ve made it to Boracay, but we need to move quick. The storm’s not letting up anytime soon."

    narrator "{i}Liang swung the camera around to show the dock, now battered by waves and rain. The normally calm, picturesque beaches were being swallowed by the rising tide.{/i}"

    liang "Guys, this storm is INSANE! But we made it! Boracay, baby! Yo, Isagani! Thanks for this, brother!"

    isagani "We’re at Boracay, baby! I’ll be giving these two a tour to Boracay real soon!"

    liang "Looking forward to that! Happy Holidays, guys! Peace out! Oh- Boracay, baby! Woo!"

    white "Boracay, baby! Thanks for tuning in, folks. We’ll keep you posted if anything else comes up. But for now, stay dry—and don’t try this at home. Happy Holidays!"

    narrator "{i}With that, he cut the stream, tossing the camera back to Liang, who quickly tucked it away into his waterproof bag. We scrambled to exit the boat, fighting the wind and rain as we stepped onto the dock.{/i}"

    isagani "Everyone off, quickly!"

    narrator "{i}Isagani shouted, grabbing Maja’s suitcase again and throwing it onto the dock. He turned to help her off the boat, then reached out for me.{/i}"

    narrator "{i}The White Devil and Liang were already off the boat clutching their gear tightly as they made their way onto the dock. Isagani gestured toward a resort building. Hernan Resorts, the sign said.{/i}"

    white "Let’s get inside. Hurry."

    narrator "{i}The five of us dashed toward the resort entrance, slipping and sliding across the drenched dock as we made our way toward the shelter of Hernan Resorts{/i}"

    narrator "{i}The rain was so heavy now that I could barely see a few feet in front of me, but the glowing lights of the resort cut through the storm.{/i}"

    show bg hotel_reception with dissolve

    stop music fadeout 1.0

    play music sleeping_at_hotelroom

    narrator "{i}By the time we reached the entrance, we were completely soaked, our clothes dripping. The resort staff opened the door just in time, letting us stumble inside, dripping wet and shivering.{/i}"

    narrator "{i}The moment we stepped in, the warmth of the lobby hit us like a freakin’ heatwave, and I let out a breath I didn’t even realize I was holding.{/i}"

    chace "Thank goodness! I thought we’d be swallowed by the sea!"

    isagani "Tell me about it."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 65.ogg"
    maja "Well, that was actually kinda fun, wasn't it? Reminds me when we had a lot of fun when we were kids."

    chace "Yeah, fun in a ‘holy crap we might die’ kind of way."

    narrator "{i}Isagani stood tall, brushing his wet hair back as the receptionist handed him a towel. Liang, who was still fussing with his camera, looked up.{/i}"

    liang "Yow, Isagani! Man, you’ve got nerves of steel. You handled that boat like a pro, brother!"

    chace "I agree! You were amazing, Isagani. Y-You’re our hero."

    isagani "Aww… I didn’t do much. Boss paid me good so all in a day's work."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 66.ogg"
    maja "That was like, the best steering I’ve ever seen. Captain Ga – I meant Isagani, at your service!"

    show isagani C_smile

    isagani "Hahaha. Let’s not go overboard here."

    show isagani C_normal

    liang "No, seriously. That was wild. Boss didn’t say anything, but trust me, man, he’s impressed."

    white "Excuse me. Me and my friends are soaked from the storm. We need rooms as soon as possible for us to change our clothes. I have a reservation, right?"

    show recep_juan normal at right_3 with dissolve

    show recep_juan smiling

    recep_juan "Mr. White Devil, sir! We are honored to have you! May I have your full legal name, please?"

    show recep_juan normal

    narrator "{i}He leaned casually against the counter, his wet black clothes clinging to him, as he gave the receptionist a sharp look.{/i}"

    white "Yes. Name’s Hwang Joon-ho."

    narrator "{i}My ears perked up immediately. Hwang Joon-ho. There was something about that name… Something tells me I heard that name already. My mind churned through memories, but nothing clicked.{/i}"

    show recep_juan explaining

    recep_juan "Uh, yes, Mr. Hwang, we have the Presidential Suite reserved under your name. For you and Mr. Liang only."

    joonho "Just us two?"

    recep_juan "Yes, just for you two."

    show recep_juan normal

    narrator "{i}Joon-ho exchanged a glance with Liang, who had stepped up beside him.{/i}"

    joonho "I booked these rooms weeks ago. Can I ask that you find us more rooms? We’re a party of five now."

    narrator "{i}I froze, my heart skipping a beat.{/i}"

    chace "Wait… Did he just say party of five?"

    isagani "Well… he did invite us. Maybe he wants to get us rooms?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 67.ogg"
    maja "Really? But this place looks expensive!"

    isagani "I know, girl, but… this is a popular streamer we’re talking about. We’re talking about the White Devil here."

    recep_juan "But the Presidential Suite is the only room reserved for you, sir."

    joonho "We know. But we’re asking can you spare three more rooms?"

    liang "A premiere or a junior suite would do. Even an executive suite. Anything."

    show recep_juan worried

    recep_juan " I-I’m afraid we’re fully booked due to the storm and the holiday season. I'm sorry, sir."

    show chace CP1_shocked

    narrator "{i}I shot a glance at Maja, who looked just as shocked as I felt. I had planned for us to stay at a cheaper place down the street, but now—what was this?{/i}"

    narrator "{i}Was he seriously offering to book us rooms at one of the most expensive resorts on the island?{/i}"

    show chace CP1_normal

    recep_juan " I-I’m really sorry, sir. But there’s nothing I could do. I could recommend some of the other hotels in Boracay."

    liang "We understand. Don’t worry. The storm and the holiday season. It’s all good."

    joonho "No pressure. If it’s too much trouble, we’ll just have to cancel our reservation. I’m sure we can find somewhere else to stay with our companions."

    show recep_juan normal

    show recep_juan nervous

    recep_juan "Y-You’re cancelling your reservation, sir? Please be reminded that your deposit is non-refundable."

    joonho "Keep the deposit. Thanks."

    narrator "{i}Joon-ho’s face was blank. He slicked his wet white hair back, standing back up and turning toward us. Liang did the same.{/i}"

    narrator "{i}The receptionist’s face turned pale. He fumbled with the keyboard again, his fingers moving faster now.{/i}"

    recep_juan " Wait, sir, please! Please wait! Let me check something."

    show recep_juan normal

    show recep_juan smiling

    narrator "{i}He tapped furiously on the keyboard, then looked up with a smile.{/i}"

    recep_juan "It seems—yes! We’ve had some last-minute cancellations. I can offer you two more rooms after all. I apologize for the confusion, Mr. Hwang."

    show recep_juan normal

    narrator "{i}Maja and I exchanged bewildered glances. Even Isagani raised an eyebrow, clearly surprised at how quickly things turned around.{/i}"

    isagani "The power of influencers… Jesus…"

    play sound thunder

    narrator "{i}The storm continued to rage outside, the sound of the rain hammering against the resort’s windows.{/i}"

    narrator "{i}It was hard to believe we’d gone from a cramped house in Caticlan to standing in one of Boracay’s most luxurious resorts.{/i}"

    narrator "{i}Even harder to believe was that we were being put up here—together—with the White Devil himself footing the bill.{/i}"

    joonho "I think it’ll be best if we all stay here for the night. Don’t worry about the rooms. It’s no big deal."

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 68.ogg"
    maja "OMG thank you so much!"

    chace "Thanks, Mr. White Devil sir. Really, I appreciate it."

    show maja C_normal

    show white C_smile

    joonho "Please, call me Joon-ho. And like I said, no problem."

    liang "He doesn’t like being called White Devil by people who know him on a personal level. Or by people who he views as friends or colleagues."

    show white

    show isagani C_smile

    isagani "Thank you so much, brother. I appreciate it."

    narrator "{i}Joon-ho shrugged, as if it were the most normal thing in the world.{/i}"

    show isagani C_normal

    joonho "It’s no problem. We’ll all be staying in the hotel together. Safer this way with the storm and all."

    liang "Yey! Let’s all go swimming together! Oh wait… there’s a storm. Never mind. It can wait."

    narrator "{i}The receptionist called our attention, handing over our keycards.{/i}"

    show recep_juan explaining

    recep_juan "Here are your keycards, sir Hwang and sir Li. Three keycards, to be exact."

    liang "Sweet! Thank you so much! Lemme take that."

    recep_juan " Two keycards for the two premiere rooms available – Rooms 2014 and 2015. And of course, one keycard for Mr. Hwang and Mr. Liang since they will be staying in the presidential suite."

    recep_juan " Each of the premiere rooms has a king-sized bed."

    show recep_juan normal

    narrator "{i}I blinked. Two rooms. King-sized beds. My heart skipped a beat as my mind immediately jumped to the assignment of rooms.{/i}"

    joonho "We have to hurry. Our clothes are still wet. Get your keycards from Liang. Let’s meet up later."

    liang "Chace, maybe you and Isagani can share a room. And Maja can take the other room because she’s the only girl."

    narrator "{i}My heart skipped a beat.{/i}"

    narrator "{i}Isagani and I—sharing a room? With me? My cheeks immediately flushed with heat, and I could feel the color creeping up my neck.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 69.ogg"
    maja "Are you okay with that, kuya?"

    narrator "{i}Isagani, seemingly unfazed by the entire situation, grabbed the keycard for our room—2014—and smiled at Maja.{/i}"

    isagani "Yeah, that works. Chace and I are both men. No big deal."

    narrator "{i}My face felt even hotter now. Right. Both men. But that didn’t stop the images from swirling in my mind. I tried to play it cool, but the idea of sharing a king-sized bed in a cozy hotel room with Isagani made me feel different.{/i}"

    chace "Y-Yeah um… It-it’s no big deal."

    liang "Great! Maja here’s your keycard. 2015."

    show maja C_smile

    narrator "{i}Maja took her keycard for room 2015 from Liang, twirling it between her fingers.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 70.ogg"
    maja "What a lovely keycard. I love the color!"

    liang "Umm… Speaking of color. You alright there, Chace? You’re looking a little red."

    show maja C_normal

    chace "Am I? I guess... I’m s-still recovering from the boat ride. That storm was intense.."

    joonho "You guys should hurry up and get back to your rooms. We need to get changed as soon as possible. We’re still wet."

    liang "You three are gonna love the rooms! Premiere suites at Hernan Resort are no joke!"

    call extra_resort_welcome from return_extra_resort_welcome

    show recep_juan smiling

    narrator "{i}As we approached the elevator, the receptionist, along with two other female staff, suddenly broke into a wide grin, their hands clasped together in front of them.{/i}"

    recep_juan "As our cherished guests, we are delighted to have you explore our tropical island. Team, what do we say to newcomers? 1… 2… 3…."

    recep_juan_others "WELCOME TO BORACAY!!"

    play sound thunder

    hide recep_juan normal with dissolve
    show chace CP1_normal at left
    show maja C_normal at midleft
    show isagani C_normal at center
    show liang at midright
    show white at right
    with dissolve

    narrator "{i}They were smiling as if the situation wasn’t happening in the middle of a raging storm. Her enthusiasm was contagious, and I couldn’t help but smile back.{/i}"

    narrator "{i}Isagani, Liang, Maja did the same thing. Joon-ho didn’t even give the courtesy of looking at them. He was looking away, seemingly uninterested.{/i}"

    narrator "{i}We piled into the elevator, the doors sliding shut with a soft hum. The rain was still pounding outside, thunder rumbling in the distance, but now, I’m happy that we’re safe inside the resort.{/i}"

    narrator "{i}I leaned against the elevator wall, sneaking another glance at Isagani, who was watching the floor numbers tick by.{/i}"

    chace "So… You live here, Isagani, right?"

    isagani "Yeah, but I live alone. It’s not like someone’s waiting for me back home. Besides, I’ve never stayed in a place this fancy."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 71.ogg"
    maja "I see Hernan on website blogs, video streams and such. But this is the first time I saw it in person."
    play sound elevator_ding noloop
    "{i}Ding.{/i}"

    narrator "{i}The elevator doors slid open on the second floor, and we stepped out into the brightly lit hallway. The sound of the storm was muffled by the resort’s thick walls.{/i}"

    narrator "{i}Joon-ho and Liang waved the three of us off, heading further down the hall toward their presidential suite. Liang gave us a playful wink. Joon-ho yawned and nodded at us.{/i}"

    liang "See you guys later! Have a good rest! We’ll be at the presidential suite so just give us a ring if you need to!"

    hide liang 
    hide white 
    with dissolve

    show isagani C_normal at right
    show maja C_normal at center 
    with move

    narrator "{i}We reached room 2014 down the hallway. 2015 is the door directly next to us.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 72.ogg"
    maja "See you, kuya. I might take a long nap."

    chace "See you, Maja."

    isagani "See you, girl! You should! You definitely need your beauty rest."

    hide maja with dissolve

    narrator "{i}He pushed open the door to our room first. He stepped inside with an easy confidence, his tall frame moving smoothly through the doorway.{/i}"

    isagani "Let's check it out."

    show bg hotelRoom_lightsOn with dissolve

    narrator "{i}The room was spacious, with sleek modern decor and warm lighting. A huge king-sized bed sat in the center, its crisp white linens practically glowing under the soft overhead lights.{/i}"

    narrator "{i}A large flat-screen TV was mounted on the wall opposite the bed and a window that can be covered by blackout curtains.{/i}"

    chace "Wow. This is… a lot nicer than I expected."

    isagani "No kidding. This room must be expensive. Might be worth a week of my salary."

    isagani "Let’s change. We shouldn’t stay in these wet clothes any longer."

    show chace CP1_blush

    narrator "{i}Isagani pulled his damp shirt over his head. He tossed the shirt onto a nearby chair. I-I-I immediately grabbed my dry stuff from my suitcase and made a quick beeline for the bathroom.{/i}"

    chace "S-Sorry… I just needed to use the bathroom real quick! I won’t be long!"

    show isagani C_happy

    isagani "Hahaha. It’s alright. I’ll use it after you."

    show isagani C_normal

    show chace CP1_normal

    hide isagani 
    show chace CP1_shy at center 
    with dissolve

    narrator "{i}As soon as the door closed behind me, I let out a long breath, staring at my reflection in the mirror.{/i}"

    narrator "{i}My face was still flushed, and I couldn’t stop thinking about the fact that Isagani and I were going to be sharing that bed tonight.{/i}"

    narrator "{i}Get it together, Chace. You’re acting like a complete idiot.{/i}"

    narrator "{i}I splashed some cold water on my face, hoping it would calm my nerves. I took off my shirt, and then my pants and put on a new pair.{/i}"

    show chace CP1_normal at left
    show isagani C_normal at right 
    with dissolve

    show isagani C_smile

    narrator "{i}A few minutes later, I emerged from the bathroom, dressed in fresh clothes and feeling a little more composed.{/i}"

    narrator "{i}Isagani had already changed into a dry shirt and was lounging on the bed, scrolling through his phone. He patted the other side of the bed. He yawned.{/i}"

    isagani "You look tired. We should have a nap."

    show isagani C_normal

    narrator "{i}The room grew dim as Isagani flicked off most of the lights, leaving only a soft glow from the bedside lamp.{/i}"

    narrator "{i}The storm outside continued its relentless assault, heavy raindrops slamming against the window, accompanied by the low, steady rumble of distant thunder.{/i}"

    narrator "{i}I hesitated for a second, then walked over and sat down on the edge of the bed. It was unbelievably soft, and I couldn’t help but sink into it a little.{/i}"

    narrator "{i}I yawned too. It’s been a long and eventful day. My eyelids are betraying me. It wasn’t long before I fell into a deep sleep.{/i}"

    stop music fadeout 1.0

    scene bg hotelRoom_lightsOn with fade

    "DECEMBER 14, 2023 (6:20 PM)"

    "-PHONE RINGING-"

    show chace CP1_sleeping with dissolve

    chace "Hrmmnggmm… Zzzz…. Wait…. Hang on… Hello?"
    show chace CP1_shocked
    derek "Hey Chace! My man! My star performer! How you doin?"

    show chace CP1_angry2

    chace "Derek? Again, boss? Hrnggh… I’m on vacation. I just got here in Boracay. There’s a storm."
    show chace CP2_angry
    derek "Chace!! The Jenkins-Harper project!! Have you checked it yet? That stupid b Liz will be in soooo much trouble I-"

    show chace CP1_shy

    chace "Oh really? Yeah um… on it…"

    play music stuck_indoors
    show chace CP1_angry
    narrator "{i}Without waiting for his response, I ended the call and tossed my phone onto the bed, feeling annoyed to even hear his voice.{/i}"
    show chace CP1_sad
    narrator "{i}I leaned back, staring up at the ceiling, trying to process what had just happened. I was exhausted, and it took a second for the events of the day to sink in.{/i}"
    show chace CP1_normal
    narrator "{i}Then I glanced at the clock on my phone—6:20 PM.{/i}"
    show chace CP1_shocked
    narrator "{i}SIX TWENTY PM.{/i}"
    show chace CP1_scared
    narrator "{i}Wait… 6:20? I SLEPT THAT LONG?!{/i}"

    narrator "{i}I bolted upright, feeling my heart race as I checked the time again. There was no mistaking it—I’d slept all day.{/i}"
    show chace CP1_normal
    narrator "{i}I unlocked my phone and saw a message from Isagani, sent hours ago.{/i}"
    show chace CP3_shy
    isagani "“Hey, I’m exploring the hotel. You were out like a light, so I didn’t want to wake you.” (TEXT MESSAGE)"
    show chace CP1_smile
    isagani "“Do whatever you want until 7 PM, and we’ll have dinner with Joon-ho and Liang at the buffet. The two of them want to to have dinner with us.” (TEXT MESSAGE)"
    show chace CP2_sad
    narrator "{i}I swung my legs off the bed and headed toward the window. The storm was still relentless, the rain beating against the glass in heavy sheets.{/i}"

    narrator "{i}The sky was dark, with flashes of lightning illuminating the horizon. Isagani was right. The storm lasted the entire day.{/i}"
    show chace CP1_normal
    narrator "{i}I quickly freshened up, splashing some cold water on my face in an attempt to wake myself up.{/i}"

    stop music fadeout 1.0

    label menu4:
        menu:
            "Go to the lounge.":
                jump menu4_choice1
            "Go to the indoor gym.":
                $isagani_rel+=1

                jump menu4_choice2
            "Go to the beach.":
                $joonho_rel+=1

                jump menu4_choice3
            "Stay inside your room.":
                jump menu4_choice4

    label menu4_choice1:
        $maja_rel+=1

        scene bg hotel_lounge with fade

        play music promise_xmas

        show chace CP1_normal with dissolve

        narrator "{i}I decided to go to the lounge to kill my spare time.{/i}"

        narrator "{i}The lounge was massive, adorned with oversized wreaths hanging from the walls, each one decked with glittering ornaments and ribbons in pastel pinks, mint greens, and baby blues.{/i}"

        narrator "{i}My gaze drifts toward the Christmas tree—a massive, towering figure in the center of the room. The warm glow of the Christmas lights from the frosted tips immediately caught my attention.{/i}"

        narrator "{i}I spotted Maja near the tree, holding her phone up and snapping pictures of the decorations. She had a small, wistful smile on her face as she captured different angles of the ornaments.{/i}"

        window hide

        show white_overlay:
            alpha 0.0
            linear 0.2 alpha 0.5
        show 13 at truecenter 
        with dissolve
        pause
        hide white_overlay
        hide 13 
        with dissolve

        window show

        narrator "{i}Her face was serious, her brows slightly furrowed. But as she spotted me, and her eyes brightened.{/i}"

        show chace CP1_normal at left
        show maja C_normal at right
        with dissolve

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 73.ogg"
        maja "Oh, kuya. You’re awake! Look at this! It’s so gorgeous!"

        narrator "{i}She points to the enormous candy canes, ice cream cones, and pastel-colored cupcakes that serve as ornaments for the tree.{/i}"

        show maja C_smile

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 74.ogg"
        maja "Candy canes, kuya! And Ice cream and cupcakes! It’s so cute!"

        narrator "{i}Peppermint swirls as big as my hands dangle from the tree, while the branches themselves are coated in frosty snow, glimmering under the delicate white lights.{/i}"

        chace "Yeah, it’s cute... I guess. Getting some good shots of the candy Christmas tree?"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 75.ogg"
        maja "You bet! They’re making a Candy Wonderland theme here. I LOVE candy and sweets!"

        chace "So… are you going to post those pictures right away or save them for later?"

        show maja C_normal

        narrator "{i}She pursed her lips and paused, scrolling through the pictures she’d already taken.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 76.ogg"
        maja "Probably later. I need to edit them first, make sure the colors pop. Maybe add a filter or two or something... I also need to look for matching music."

        show maja C_happy

        narrator "{i}She points to a gingerbread house at the middle of a Christmas toy village. “We Wish You a Merry Christmas” is being played by a merry-go-round Christmas toy.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 77.ogg"
        maja "Kuya, look! It’s a Christmas village! And that song! Oh god it’s so lovely!"

        show maja C_normal

        menu:
            "Sing the song.":
                $maja_rel+=1

                chace "We wish you a merry Christmas, We wish you a merry Christmas, We wish you a merry Christmas, And a Happy New Year"

                show maja C_smile

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 78.ogg"
                maja "OMG, kuya! I love it! We should go caroling one time!"

                chace "Yeah. We used to sing it all the time during Christmas. It brings back a lot of memories. Fond ones."

                show maja C_normal

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 79.ogg"
                maja "Maybe we can have the gang sing it! All of us! While wearing matching Christmas outfits!"

                chace "I can imagine Isagani and Liang singing along with us. But Joon-ho? That would be a challenge."

                jump common_menu4_choice1
            "Don't sing.":
                chace "Yeah. The song is familiar."

                voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 80.ogg"
                maja "We used to sing it all the time, kuya. Remember? When we were kids?"

                chace "That’s what I mean. It is familiar, Maja."

                jump common_menu4_choice1

        label common_menu4_choice1:
            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 81.ogg"
            maja "By the way, any thoughts about the design? Do you like it? Do you think it’s over-the-top?"

            chace "Honestly, it makes me think of those old Christmases when we’d decorate the house together. Remember how Mom used to go all out with the tree? That’s over-the-top."

            narrator "{i}As soon as the words left my mouth, I regretted them. I hadn’t meant to bring her up, but it just slipped out. I could see the flicker of discomfort cross Maja’s face.{/i}"

            narrator "{i}She quickly smiled and focused on her phone.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 82.ogg"
            maja "Yeah… She always liked Christmas…"

            narrator "{i}I wanted to say more, to somehow explain how much I missed those days—how much I missed {b}them{/b}. But the last thing I wanted to do was bring up more pain for Maja.{/i}"

            narrator "{i}I forced a smile, trying to steer the conversation away from dangerous territory.{/i}"

            chace "You know, I’m kind of impressed by this place. It feels like they turned the whole lounge into a literal –"

            show maja C_smile

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 83.ogg"
            maja "Like a literal Candy Wonderland! Hahaha!"

            chace "Well, I guess that IS the theme, right?"

            show maja C_normal

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 84.ogg"
            maja "Kuya, look! It’s a tin can!"

            window hide

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show 13_2 at truecenter 
            with dissolve
            pause
            hide white_overlay
            hide 13_2
            with dissolve

            window show

            narrator "{i}Maja pointed to a small container that has an illustration of a green Christmas tree decorated with various colorful ornaments. Stars, candy canes, stockings, presents and gingerbread cookies.{/i}"

            narrator "{i}The words \"Merry Christmas\" are written in playful, colorful letters.{/i}"

            chace "That’s cute. It’s probably used for placing small cookies inside. Or candy."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 85.ogg"
            maja "I would love some candies for Christmas. Or cookies."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 86.ogg"
            maja "Wait omg, kuya. It’s almost 7pm!"

            chace "Wait, what? Already?"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 87.ogg"
            maja "Yeah, we need to get going. Dinner with Joon-ho and the others, remember? We’re gonna be late if we don’t move now."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 88.ogg"
            maja "I think I need to freshen up at least a little before heading to dinner. I can’t show up looking like this."

            narrator "{i}She pointed at her hair. I notice that it had gotten some glitters stuck on it. Yikes. Probably from the decorations.{/i}"

            chace "Yeah, I think I could use a little freshening up too. Isagani’s probably already waiting for us."

            narrator "{i}We made our way back through the hotel corridors and into the elevator once again. The soft sound of Christmas music playing over the speakers, mixing with the faint echoes of the storm still raging outside.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 89.ogg"
            maja "I can’t believe I lost track of time again, kuya. I was just so caught up in the decorations."

            chace "Hey, no worries. I didn’t even realize it was this late either. Who can blame you? The decorations were good."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 90.ogg"
            maja "I KNOW RIGHT? They were gorgeous, kuya. My small Christmas tree couldn’t even compare!"

            chace "Hey, your Christmas tree has its own charm."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 91.ogg"
            maja "Yeah… Especially since I got it for 60 pesos at a garage sale. I can also make Santa origamis at home for it."

            narrator "{i}DING.{/i}"

            narrator "{i}The elevator chimed, signaling our arrival at our floor, and we hurried down the hallway to our rooms. I reached into my pocket for the keycard to our room, glancing over at Maja as she stopped by her door.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 92.ogg"
            maja "See you in ten minutes, kuya! I’ll be quick!"

            chace "Don’t stress. We’ll be on time. Just don’t get lost looking at candies or gingerbread houses again."

            show maja C_smile

            narrator "{i}Maja rolled her eyes and laughed. She stuck her tongue out.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 93.ogg"
            maja "Hahahaha! Whatever, kuya."

            show maja C_normal

            narrator "{i}With that, she slipped into her room, and I entered mine.{/i}"

        hide maja 
        hide chace CP1_normal 
        with dissolve

        stop music fadeout 1.0

        jump common4

    label menu4_choice2:
        scene bg hotel_gym with fade

        play music beachfront_hotel

        show chace CP1_normal

        narrator "{i}I decided to check out the hotel gym, figuring it might help me burn off some of the restlessness I was feeling after such a long nap. Even though I have like… 40 minutes to do so.{/i}"

        narrator "{i}The storm outside still made it impossible to go anywhere, and I figured a quick exercise might help clear my head.{/i}"

        window hide

        show white_overlay:
            alpha 0.0
            linear 0.2 alpha 0.5
        show 15 at truecenter 
        with dissolve
        pause
        hide white_overlay
        hide 15 
        with dissolve

        window show
        show chace CP1_shocked
        narrator "{i}As I pushed open the glass doors to the gym, I was surprised to see Isagani standing by the weights, looking over the equipment with a curious expression.{/i}"

        narrator "{i}The gym was empty, save for the hum of the air conditioning. Isagani turned when he heard the door close behind me and flashed his cheerful smile.{/i}"

        show chace CP1_smile at left
        show isagani C_smile at right
        with dissolve

        isagani "Hey, Chace. Didn’t expect to see you here. You’re finally awake!"
        show chace CP2_smile
        chace "Same. I didn’t peg you as a gym guy."
        show isagani C_sad
        isagani "I’m not, really. I just... don’t have stuff like this back home. No money for it, and honestly, no time either. Too many jobs on the island, you know?"
        show chace CP2_normal
        chace "No time? What jobs would that be?"
        show isagani C_normal
        isagani "Working as a tour guide, mostly. I also work as a boatman, sometimes help at a local Chinese restaurant washing dishes, anything that gives me money, I can do it."
        show isagani C_smile
        isagani "During peak season, I even drive the tuktuk."
        show chace CP1_shocked
        chace "Tuktuk? What’s that?"
        show isagani C_happy
        isagani "Oh, you don’t have that in the States? It’s like a tricycle."
        show chace CP1_normal
        chace "No, we don’t have those. And I understand. I barely find time to work out either"

        narrator "{i}I glanced around the gym—it wasn’t anything extravagant, but it was well-equipped with a variety of weights, machines, and cardio equipment.{/i}"
        show chace CP1_smile
        chace "Yeah, this is definitely nicer than my usual setup too."
        show isagani C_normal
        isagani "You work out too, Chace?"
        show chace CP1_angry2
        chace "Hey! Just because I don’t look like… you know, a gym bro, doesn’t mean I don’t try!"
        show isagani C_shy
        isagani "Wait, I didn’t say that. It just took me by surprise. But yeah, it does make sense, since you’re so lean."
        show chace CP1_shy
        chace "I guess. I'm more of a... twink."

        show isagani C_smile

        isagani "A twink? I don’t know what that is but, come on. Let’s do a set together."
        show chace CP3_shy
        narrator "{i}He smiled, motioning for me to join him at one of the machines. I hesitated for a moment, watching as he effortlessly lifted a set of weights.{/i}"

        show isagani C_normal

        menu:
            "Join him.":
                $isagani_rel+=1
                show chace CP1_shy
                narrator "{i}I joined him, awkwardly adjusting the machine. I watch him flex his muscles as he lifted.{/i}"

                chace "I really don’t do this often."
                show chace CP1_sad
                narrator "{i}I felt a bit out of place as I started on the weights. Isagani watched, his eyes softening as I struggled a little with the resistance.{/i}"
                show isagani C_smile
                isagani "Just take it slow. Don’t worry. Take it one step at a time."

                show chace CP1_blush

                narrator "{i}I looked up at him, and for a second, our eyes met. Something about the way he was looking at me made my heart race.{/i}"

                chace "I… okay. Thanks."

                show chace CP1_smile
                show isagani C_normal
                isagani "Just adjust it like this… And then hold it like that…"
                show chace CP1_normal
                narrator "{i}We worked out in silence for a while, the storm outside occasionally rumbling through the walls of the hotel.{/i}"
                show chace CP1_smile
                narrator "{i}Isagani seemed to relax, his body moving with ease as he guided me through a few more sets. Even though I wasn’t used to this kind of exercise, it felt… comforting, somehow.{/i}"
                show isagani C_stretch_smile
                narrator "{i}After a few more reps, we both sat on the bench, catching our breath. The quiet settled between us, and I found myself glancing over at him.{/i}"
                jump common_menu4_choice2
            "Decline.":
                chace "Sorry, Isagani. Maybe I’ll pass. My body feels sore."
                show isagani C_smile
                isagani "No worries. You can watch me if you like."

                show chace CP1_blush

                narrator "{i}Isagani effortlessly lifted a set of weights for some time. I smiled. Something about the way he was looking at me made my heart race.{/i}"

                show chace CP1_normal
                show isagani C_stretch_smile
                narrator "{i}After some time, he sat on the bench, catching his breath.{/i}"
                jump common_menu4_choice2
        
        label common_menu4_choice2:
            chace "You really don’t have much time for this, huh?"
            show isagani C_stretch_nonchalant
            isagani "Yeah. Life on the island is very hectic. Lots of tourists, guests, visitors. Sometimes, it feels like I'm always moving, you know? Like you don’t have a break."
            show chace CP2_normal
            chace "Yeah, I get that. Work keeps me busy too, even when I’m not supposed to be working. My boss called me this morning, actually."
            show chace CP2_angry
            narrator "{i}I rolled my eyes, thinking about Derek and the company I’m working for. He keeps whining about the Jenkins-Harper project and my coworker Liz.{/i}"
            show chace CP1_angry
            chace "Now that you mention it, he called me again a while ago."

            show isagani C_stretch_smile

            narrator "{i}Isagani chuckled, opening his eyes to look at me.{/i}"

            isagani "Sounds like we both need a break."

            show isagani C_normal
            show chace CP1_smile
            chace "We both needed Boracay. Who knew?"
            show isagani C_shy
            narrator "{i}Isagani glanced at his watch, his eyes widening as he realized how much time had passed.{/i}"

            isagani "Oh man, it's almost 7 PM! We’ve gotta meet Joon-ho and Liang at the buffet!"
            show chace CP1_shocked
            narrator "{i}I blinked, still feeling a little sluggish from the workout, but his sudden movement snapped me out of it. Already? I glanced at the clock on the gym wall. Sure enough, it was almost time.{/i}"
            show isagani C_normal
            isagani "Yeah, we should get cleaned up. I don't think we want to show up looking like we just worked out."
            show chace CP1_shy
            chace "I agree. We’re both kinda sweaty. Even with all of this air conditioning."
            show chace CP1_sad
            show bg hotel_reception with dissolve
            narrator "{i}We hurried out of the gym, my legs were a little shaky from the workout, but I tried not to let it show.{/i}"
            show chace CP1_blush
            narrator "{i}We made our way to the elevators, and I caught a glimpse of myself in the reflective doors. My hair was a mess, my skin still a little flushed from the workout.{/i}"
            narrator "{i}I looked over at Isagani—calm, collected, his hair still looking as effortlessly perfect as ever.{/i}"
            show isagani C_smile
            isagani "You good?"

            narrator "{i}He flashed me with a soft smile.{/i}"
            show chace CP1_shy
            chace "Yeah… I just... need a quick shower, that's all."
            show chace CP1_normal
            show bg hotelRoom_lightsOn with dissolve
            narrator "{i}We reached our room, and Isagani opened the door for me.{/i}"

            show isagani C_normal
            isagani "You go ahead. I’ll wait."
            show chace CP1_smile
            chace "No, please. You go take a bath first. I need to prepare some clothes."
            show isagani C_shy
            isagani "Oh um… Okay. I’ll be quick."

            hide isagani with dissolve
            show chace CP1_sad
            narrator "{i}He nodded, heading in the shower. I could hear the water running as I slumped on the carpeted floor. Oh god. I might need a minute.{/i}"

            show isagani C_normal at right with dissolve
            show chace CP1_normal
            narrator "{i}Isagani came out a few minutes later, his hair slightly damp but neatly combed back.{/i}"
            show isagani C_smile
            isagani "Your turn. I think I forgot something at the gym. I’ll go grab it. Let’s meet up with the others downstairs, okay?"
            show chace CP1_smile
            narrator "{i}I nodded, grabbing some fresh clothes before ducking into the bathroom. The hot water was a welcome relief on my sore muscles.{/i}"
            show chace CP1_normal
            stop music fadeout 1.0
            show isagani C_normal
        jump common4

    label menu4_choice3:
        scene bg beach_thunderstorm with fade

        play music stuck_inside

        play music stuck_inside
        play sound thunderstorm volume 0.7 loop

        show chace CP1_normal 

        narrator "{i}I stepped out of the hotel and immediately felt the wind whip through my hair. The storm was still raging, a wall of water and wind beating relentlessly against the coastline.{/i}"

        narrator "{i}I squinted into the distance, trying to make out anything beyond the thick veil of rain, but it was hopeless. The white sandy beaches that Boracay was famous for can’t be seen.{/i}"

        narrator "{i}Why did I even think that going to the beach was a viable option?{/i}"

        window hide

        show white_overlay:
            alpha 0.0
            linear 0.2 alpha 0.5
        show 14 at truecenter 
        with dissolve
        pause
        hide white_overlay
        hide 14
        with dissolve

        window show

        narrator "{i}Then, I spotted Joon-ho. He was sitting calmly on a monoblock chair near the edge of the building, just out of reach of the rain, his stark white hair glowed faintly against the dark sky.{/i}"

        narrator "{i}His legs were stretched out in front of him, crossed at the ankles, and he held a small, steaming cup of coffee in his hands.{/i}"

        narrator "{i}As I got closer, he didn’t look up, but I could tell he knew I was there.{/i}"

        chace "Storm’s really something, huh?"

        show chace CP1_normal at left 
        show white at right
        with dissolve

        joonho "Chace. I didn’t expect to see you out here."

        chace "I needed some fresh air. Figured I’d check out the beach, but…"

        narrator "{i}Joon-ho took a slow sip from his coffee, his gaze not leaving the storm.{/i}"

        joonho "Yeah, the storm’s got other plans. But it’s something, isn’t it? Beautiful."

        narrator "{i}I looked out again at the furious storm, the waves crashing violently against the shore, the sky a swirl of dark clouds. It was wild, dangerous even, but there was a certain beauty in it.{/i}"

        chace "It is… something… I didn’t really consider the weather before coming here, honestly."

        narrator "{i}Joon-ho took another sip and nodded; his gaze fixed on the horizon.{/i}"

        joonho "Storms like this remind me of how small we are. All of us. Doesn’t matter who you are—when nature decides to do something, it ALWAYS has the upper hand."

        joonho "People are always so focused on controlling things, controlling their lives. But sometimes, you just have to let go and marvel at how little control you actually have."

        narrator "{i}I found myself nervously smiling and nodding. So this is the perspective of the White Devil. I wouldn’t call it weird… maybe eccentric. Maybe this is what made him famous in the first place.{/i}"

        chace "Still, I can’t believe we braved the storm for Boracay. It was so exhilarating."

        joonho "It’s worth it. Besides, it’s not every day you get to experience a storm like this. Makes me feel alive."

        chace "Too bad we can’t see the white sandy beach. They say it’s gorgeous."

        joonho "You’ll have a good view of it tomorrow. Reports say that the storm will be gone by then."

        chace "Really? That’s good news!"

        show chace CP2_normal

        narrator "{i}I sat down beside him on another chair, folding my arms and copying Joon-ho’s pose.{/i}"

        narrator "{i}We were quiet for a few moments, just listening to the sound of the storm—thunder cracking in the distance, the relentless rhythm of the rain pounding against the pavement.{/i}"

        narrator "{i}Isagani would love this. He said that loves the rain so much. I wonder if he could fall asleep by playing some storm music?{/i}"

        joonho "I ran out."

        chace "Huh?"

        narrator "{i}Joon-ho glanced down at his empty cup, he tilted his head toward me.{/i}"

        joonho "I’m out of coffee. You wanna go grab another one with me?"

        show chace CP1_normal

        chace "Another cup of coffee? But aren’t we going to the buffet soon? I’m sure they can serve coffee there too. I heard they use premium coffee beans and-"

        joonho "I don’t care. You coming or not? I can treat you to a cup. They’re very cheap."

        narrator "{i}Instant coffee from a dispenser with the White-Devil himself? Hmm…{/i}"

        menu:
            "Sorry, I only drink coffee made with high quality beans.":
                $joonho_rel-=1

                chace "Sorry, I only drink coffee made with high-quality beans."

                narrator "{i}Joon-ho raised an eyebrow.{/i}"

                joonho "Oh. A coffee snob, are we?"

                narrator "{i}I shrugged, feeling a bit self-conscious under his gaze.{/i}"

                chace "I just prefer the taste, you know? The real stuff, not just whatever’s in a vending machine."

                narrator "{i}Joon-ho furrowed his eyebrows, his expression staying neutral for a moment before he shrugs casually.{/i}"

                chace "Single-origin beans, handpicked, roasted to perfection. I’ve gotten used to it. I can’t really handle vending machine coffee anymore. Tastes like plastic."

                narrator "{i}Joon-ho just stared at me for a second longer. His expression didn’t change. His eyes flicked down to his empty coffee cup, then back up to me. There was a beat of silence.{/i}"

                joonho "Okay. I’ll just go by myself then. Don’t forget. Dinner at 7pm."

                narrator "{i}He didn’t even smile, just turned back and started walking toward the vending machine on his own.{/i}"

                narrator "{i}I never meant to sound like I was above grabbing a quick coffee; I just genuinely didn’t like the taste of anything less than exceptional.{/i}"

                narrator "{i}I looked at the clock. I still had plenty of time. Maybe I should go towards the lounge?{/i}"

                stop music fadeout 1.0
                stop sound fadeout 1.0

                jump menu4_choice1
            "Sure! I'd be down!":
                $joonho_rel+=1
                
                chace "Sure! I'd be down!"

                narrator "{i}Joon-ho’s expression softened, and a small smile tugged at the corner of his mouth. He stood up, stretching his legs.{/i}"

                joonho "Alright. Let’s go. It’s just near the swimming pool, and I promise you won’t get wet if we stay close to the building."

                show bg pool_thunderstorm with dissolve

                window hide

                show white_overlay:
                    alpha 0.0
                    linear 0.2 alpha 0.5
                show food 02 at truecenter 
                with dissolve
                pause
                hide white_overlay
                hide food 02 
                with dissolve

                window show

                narrator "{i}I followed him toward the vending machine, the wind whipping around us as the storm continued. As we approached the machine, I saw a little Barista Choi sticker in front of the small machine.{/i}"

                narrator "{i}It’s got this old-school vending vibe, and the white plastic casing looks a little scuffed from years of use. The buttons feel slightly outdated, and there’s no sleek touchscreen to place your order.{/i}"

                narrator "{i}A huge sticker of a cup of coffee surrounded by chocolate pieces and coffee beans is in the front. The words “Barista Choi” is written on the cup.{/i}"

                narrator "{i}The big water tank perched on top gives it this oddly homemade feel—like someone just popped a water jug onto a machine and called it a day.{/i}"

                joonho "What flavor would you like?"

                chace "Hmm… What are the flavors available?"

                joonho "Café au choco, Pinoy blend coffee, caramel macchiato. Any of the three catch your interest?"

                chace "Well, it’s my first time here. Maybe I could try the Pinoy blend one."

                narrator "{i}He pulls out two shiny ten-peso coins from his pocket and slipped them into the machine. The vending machine hums to life as he slides in the coins.{/i}"

                play sound thunder

                show chace CP2_smile

                chace "Wait, we’re getting coffee... for 20 pesos?"

                narrator "{i}I’m still kind of amazed. Back home, that would barely cover the tax. Yikes. IRS.{/i}"

                joonho "Yes. 20 pesos. Many Filipinos use this. Inexpensive yet good coffee. Kapeng Vendo, maa-asahan ng Pilipino."

                show chace CP1_normal

                show chace CP1_smile

                narrator "{i}I chuckled. He’s quoting the tagline from the old machine’s front display, giving it a little flair. I lean in closer as he presses another button, and the machine whirs louder.{/i}"

                narrator "{i}The small plastic nozzle drips out the coffee into the thin, white cup below. No fancy espresso shots, no milk frothing. Just straight-up coffee.{/i}"

                show chace CP1_normal

                narrator "{i}The aroma hits me first—earthy, kind of nutty. It's simple, but it works. He hands me the steaming cup, the warmth instantly warming my hands from the chilly storm.{/i}"

                chace "Thanks, man. Just what I need in a cold storm like this."

                joonho "It’s nothing fancy, but it does the job. Hot coffee."

                show white C_smile

                narrator "{i}He smiled, taking his own cup from the machine. Café Au Choco.{/i}"

                joonho "You’ll learn to appreciate the little things like this when you’re stuck in places like this. Cheers, Chace."

                show white

                narrator "{i}I take a sip. It’s not gourmet, but it’s not bad either—just a solid, comforting, a little-too-sweet coffee. And for that price? Honestly, I’m impressed.{/i}"

                narrator "{i}Back home in the States, I was surrounded by sleek, high-end espresso machines in fancy cafes that made you feel like you were paying for the atmosphere as much as the drink itself.{/i}"

                chace "Not bad. Definitely better than nothing. I like it."

                narrator "{i}Joon-ho nodded, taking a sip from his cup as he leaned against the wall of the building. We stayed there for a while longer, just enjoying the moment. The coffee felt warm on our hands as we sipped.{/i}"

                narrator "{i}After a while, Joon-ho glanced down at his watch. He took the last sip of his coffee, tossing the empty cup into a nearby trash bin.{/i}"

                joonho "We better head back soon, though. Don’t forget about the buffet at 7. Liang will probably hound you if you’re late."

                narrator "{i}I nodded, watching as he adjusted his coat, the rain still coming down in sheets behind us.{/i}"

                chace "Yeah, I’ll meet you there. Thanks for the coffee. It was... nice."

                narrator "{i}He smiled faintly, nodding his head.{/i}"

                joonho "See you at dinner, Chace."

                narrator "{i}With that, Joon-ho turned and headed back toward the hotel. I continued to drink my coffee, savoring its warmth on my hands as the chilly wind surrounded me.{/i}"

                narrator "{i}With a sigh, I made up my mind. The lounge sounded nice—somewhere warm and cozy where I could relax for a bit before dinner.{/i}"

                stop music fadeout 1.0
                stop sound fadeout 1.0

                jump menu4_choice1
    
    label menu4_choice4:
        scene bg hotelRoom_lightsOn with fade

        play music sleeping_at_hotelroom

        show chace CP1_normal with dissolve

        narrator "{i}Feeling the soft rumble of the storm outside, I couldn’t resist the urge to let myself fall back into the comfort of the king-sized bed.{/i}"

        narrator "{i}I remembered what Isagani had said earlier, his deep voice telling me to imagine the rain as white noise. It echoed in my head, and it made the storm feel less like a threat and more like a blanket.{/i}"

        narrator "{i}The lights in the room were already dim, but I reached for the switch next to the bed and lowered them even further.{/i}"

        chace "Just a little darker… There we go… And…. Perfect."

        show bg hotelRoom_lightsDimmed with dissolve

        "-RING-"

        show chace CP1_sleeping

        chace "H-Hello? Who is this? *sleepy*"

        show chace CP1_normal

        liang "Chace! It’s Liang. Dude, are you still sleeping? You’ve got like ten minutes to get ready! Dinner’s at 7."

        narrator "{i}I blinked a few times, trying to shake the sleep from my mind.{/i}"

        liang "Yeah, you must have been out. Anyway, just wanted to make sure you’re up and moving. Joon-ho is already heading down, and Isagani said he’ll meet us there."

        liang "Maja’s probably on her way too. Don’t worry, it’s 100\% guaranteed that there’s plenty of food ready for every single one of us. You better be hungry!"

        chace "Thanks for the wake-up call, Liang. I will be there in ten. See you there."

        narrator "{i}Quickly, I made my way to the bathroom, splashing cold water on my face and shaking off the last remnants of sleep.{/i}"

        narrator "{i}I had just enough time to freshen up and head downstairs. As I caught sight of myself in the mirror, I laughed softly. I really did sleep most of the day away.{/i}"

        stop music fadeout 1.0

        jump common4

    label common4:
        scene bg hotel_lounge with fade

        play music chilling

        show chace CP1_normal with dissolve

        narrator "{i}I stepped out of the elevator and made my way through the reception area, nodding briefly at the receptionist.{/i}"

        hide chace CP1_normal
        show recep_juan normal
        with dissolve

        recep_juan "Here, sir. This way to the buffet."

        show chace CP1_normal
        hide recep_juan normal
        with dissolve

        narrator "{i}I followed him and entered the buffet, noticing that it was a bit quieter than I expected.{/i}"

        narrator "{i}As I walked, the open design of the space became more apparent—large portions of the walls were open, providing a perfect view of the storm-lashed beach.{/i}"

        narrator "{i}The wind howled outside, carrying the sounds of the crashing waves against the shore, and I shivered from the cold.{/i}"

        show bg pool_thunderstorm with dissolve

        narrator "{i}The buffet area is quiet. There’s no one here yet, apart from a handful of hotel guests, and some staff setting up the tables and restocking the food.{/i}"

        narrator "{i}The place is laid out nicely, with long tables covered in neatly folded napkins and lit by soft, warm lights that flicker in contrast to the wildness of the storm outside.{/i}"

        narrator "{i}Nobody from our group had arrived yet. I was expecting Joon-ho to be the first one to arrive. Hell, maybe even Isagani.{/i}"

        narrator "{i}Then, near the beachfront—just under the protection of the buffet area’s roof—I spotted Liang. He was talking to a young woman around his age and an older man, probably in his 50s.{/i}"

        narrator "{i}Curious, I made my way over, feeling the cool breeze from the storm whip around me. As I approached, Liang looked up and saw me, waving with a smile.{/i}"

        show chace CP1_normal at left with move

        show liang at right with dissolve

        liang "Chace! You’re early! Over here! I’d like to introduce you!"

        stop music fadeout 1.0

        play music xmas_w_friends

        "{i}The woman beside him smiled shyly as I got closer, her apron catching my attention. It was printed with a logo: Taiwan Milk Tea.{/i}"

        liang "This is Perla, my little sis. She works for a little milktea shop near here."

        show liang at center with move

        show perla at right with dissolve

        chace "Really? I didn’t know you had family here, Liang."

        liang "Well now you do! Perla’s the only family I have. C’mon sis. Introduce youself."

        perla "Hello, Chace. I’ve heard a lot about you already. Liang’s been talking about his Boracay trip nonstop through text."

        chace "Nice to meet you too, Perla. Taiwan milk tea, huh? I’ll have to stop by and try some while I’m here."

        perla "Oh, for sure! I’ll hook you up with our best flavors! How are you liking Boracay so far?"

        narrator "{i}I glanced at the dark sky and the tumultuous waves crashing against the shore outside.{/i}"

        chace "Well, Boracay’s definitely different from what I expected. That’s for sure."

        perla "Well, the weather's being very dramatic today. I hope you’ll stay. You’ll see that it’s gorgeous when the sun shines."

        narrator "{i}She doesn’t really look like Liang to be honest. But I’m not gonna be the rude friend who’ll tell that to their face. Nope.{/i}"

        perla "I hope the storm stops soon… Visitors have been scared to leave their hotel rooms. It might affect our sales if this goes on."

        play sound thunder

    stop music fadeout 1.0

    play music chace_theme

    liang "By the way, this man’s name is Keef. He’s an aspiring musician from Germany. He’s now living in the Philippines with his 3 kids."

    show liang at midleft
    show perla at center 
    with move

    show keef at right with dissolve

    keef "It’s a pleasure to meet you, Chace."

    chace "Pleasure’s all mine, Mr. Keef. Really? 3 kids? That sounds like a lot of work."

    keef "Yeah, I've been singing around town, but it’s tough to make a living off that alone. Kids need a lot to take care of so Perla's been helping me find extra work on the side."

    perla "I’ve been looking around for anything. I heard that there are some hotels that are looking for an extra hand. That’s why I brought Mr. Keef along."

    keef "Yeah... it’s not easy. But I’m trying to make it work. Got to. For my kids."

    chace "I hope you find something soon, Mr. Keef. What kind of music do you sing?"

    keef "Mostly acoustic stuff—originals and covers."

    perla "He plays the guitar too. He’s quite good at it."

    chace "Wow, that’s awesome! I’m sure you’ll find your audience."

    liang "And we’d love to hear you play sometime! I’m sure Joon-ho would love the entertainment."

    keef "Thank you. Your kind words mean a lot."

    liang "Hey Keef, why don’t you and Perla join us for dinner? It’d be nice to have you guys around."

    keef "Thanks, Liang, but I’ve already got plans with my daughters."

    liang "Really?"

    keef "Yes. They’re at home, and I promised them I’d have dinner with them tonight."

    narrator "{i}His eyes soften, and there’s a gentle fondness in his tone.{/i}"

    keef "They’ve been looking forward to it all day. Can’t let them down, you know?"

    narrator "{i}In the midst of his struggles, Keef still makes sure his daughters come first. It hits home. Reminds me of dad. Reminds me how he would always bring food for me and my mom when he came home.{/i}"

    narrator "{i}I miss dad. I miss mom. I miss both of them so much. What I wouldn’t give just to have them back… Even just for Christmas.{/i}"

    narrator "{i}I smiled at Mr. Keef, offering a silent prayer. Dad… Mom… I hope you’re doing alright up there.{/i}"

    liang "Wait, Keef."

    narrator "{i}He leans toward one of the buffet staff members and whispers something. The staff member gives a quick nod and disappears into the kitchen.{/i}"

    narrator "{i}A few minutes later, the staff returns with a large paper bag, filled to the brim with takeout containers.{/i}"

    staff_female "Here you go sir… one family sized order of Chicken Adobo, Pork Sinigang and Veggie Kare-Kare. And six orders of pork Pinoy barbeque. All for takeout. Charged to the Presidential Suite."

    liang "Thank you, miss. Here you go, Keef. Just a little something for you and your kids to enjoy tonight."

    keef "Wow, thank you, Liang. This… this means a lot. My kids are going to love it."

    liang "No problem, man. See you next time."

    keef "Well, I better get going. I don’t want to keep the kids waiting."

    keef "Perla, thank you for accompanying me today."

    perla "No worries, Mr. Keef. I would be happy to accompany you again tomorrow."

    narrator "{i}Mr. Keef turns to me, smiling.{/i}"

    keef "Chace, it was nice meeting you. I have a feeling we’ll cross paths again soon."

    chace "Yeah, I hope so. Take care, Mr. Keef. Have a good dinner with your kids."

    hide keef with dissolve

    show perla at right
    show liang at center 
    with move

    narrator "{i}With that, Keef gives a polite wave and takes his leave, the paper bag swinging in his hand. As he walks away, I can’t help but think about how much he’s doing for his kids.{/i}"

    narrator "{i}It makes me wonder if I’ve been doing enough for Maja. She’s the only family I have left…{/i}"

    narrator "{i}Such a lovely dad…{/i}"

    narrator "{i}Liang smiled, then turned to Perla.{/i}"

    stop music fadeout 1.0

    liang "You still eating with us, right?"

    perla "Of course. It’s been a long day at work, and I could use some good food."

    scene bg hotel_buffet with fade

    narrator "{i}We all made our way to the table inside the buffet area, where the storm outside still raged but felt far away within the cozy warmth of the dining space. Joon-ho, Maja, and Isagani were already seated, and they waved us over.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left_1
    show isagani alternate_costume_pose_2_polo_2_normal at left_2
    show maja pink_dress_normal_face at left_3
    show liang alternate_pose_1_shirt_normal at right_1
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at right_2
    show white alternate_pose_1_sando_normal_v2 at right_3
    with dissolve

    joonho "How was Keef?"

    liang "He and his kids were doing fine. Still looking for some extra work."

    joonho "Good to know."

    narrator "{i}Liang and Perla took their seats at the table with us. Perla sat across from me, and I noticed she had a slightly curious smile as she looked around at the group.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}Joon-ho seemed relaxed, though his focus was already on the food, while Isagani flashed me a smile, making me blush. Maja was busy taking pics of the food.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}The buffet had an impressive spread—seafood, roasted meats, fresh vegetables, and Filipino specialties that made my mouth water.{/i}"

    joonho "Well, let’s eat, everyone."

    narrator "{i}Isagani quickly stood up and picked up his plate.{/i}"

    isagani "Finally! I’m starving!"

    narrator "{i}Maja nods, already eyeing the dishes piled high on the table.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 94.ogg"
    maja "Look at all this food! I can’t wait to try everything."

    hide liang 
    hide perla
    hide white 
    hide maja 
    hide isagani 
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at center
    with dissolve

    narrator "{i}The buffet table was a feast for the senses, overflowing with an array of dishes from all around the world.{/i}"

    narrator "{i}Steam rose from trays filled with rich, savory flavors, and the smell of spices, herbs, and roasted meats filled the air, mingling with the sweetness of desserts and the freshness of salads.{/i}"

    narrator "{i}There was a generous selection of Filipino delicacies, including a whole roasted lechon glistening under the soft lights, its crispy skin making mouth water.{/i}"

    window hide

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 03 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 03 
    with dissolve

    window show

    narrator "{i}Aside from the Filipino dishes, there were Asian cuisines represented as well. I spotted a station serving steaming bowls of ramen, the rich broth being served with cooked noodles, soft-boiled eggs, and slices of pork.{/i}"

    narrator "{i}The aroma of Italian cuisine wafted from another section, where creamy pasta carbonara was being served alongside a pizza with some cheese and tomatoes.{/i}"

    narrator "{i}There’s a pasta bar, where you will be able to customize your own pasta. Plates filled with mushrooms, cheeses, onions, garlic, and all other stuff you can find in a pasta are there.{/i}"

    narrator "{i}Next to it was a display of sushi rolls, the delicate rice wrapped around fresh fish, some mangoes, crab meat (probably imitation) and vegetables, neatly arranged and ready to be taken.{/i}"

    narrator "{i}As I picked up a plate, I noticed Isagani had joined me, his eyes sparkling with delight as he surveyed the food along with me.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left with move
    show isagani alternate_costume_pose_2_polo_2_normal at right with dissolve
    chace "I think I’m going to try a bit of everything."

    narrator "{i}We both filled our plates with a little of everything. I grabbed a piece of the roasted lechon and some of the fettucine pasta, while Isagani served himself a heap of kare-kare and lumpia.{/i}"

    narrator "{i}I could see the excitement in his eyes as he piled on the food on his plate.{/i}"

    chace "Careful, Isagani. We need to save some so we can go back for another round."

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Hahaha! I can’t help it! It’s just hard to choose just one thing."

    "{i}We walked together to the salad bar, where I noticed a small display of fresh fruits: dragon fruit, mango, and papaya, along with a selection of cheese. I bumped into Maja, who was already getting dessert.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal        
    show isagani alternate_costume_pose_2_polo_2_normal at center with move
    show maja pink_dress_normal_face at right with dissolve
    isagani "Dessert, girl? Already?"

    show maja pink_dress_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 95.ogg"
    maja "Haha don’t judge me, Isagani. Ooh… wait! They just refilled the rainbow sprinkles! I better go get some before someone gets all of it!"

    show maja pink_dress_normal_face
    hide maja with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal at right with move
    isagani "And… she’s gone."

    chace "Wow! She sprinted! Is she always this quick?"

    joonho "Tsk… That girl when it comes to dessert. Hey, come back here!"

    liang "Wait… boss! Your food! God dangit. Why does he always have to follow her around?"

    perla "Liang! You haven’t told me which sauce I should pick for my pasta! Hey!"

    narrator "{i}As Isagani and I made our way back to the table, he suddenly chuckled to himself, causing me to raise an eyebrow.{/i}"

    chace "What’s so funny?"

    isagani "I almost forgot. I left my gift to Father Alon at the gym earlier. It would’ve been a disaster if I hadn’t gotten it back. Good thing the receptionist found it. His name is Juan."

    play music fatherAlon_reveal

    chace "Father Alon?"

    isagani "Oh, I haven’t told you about him yet. He’s in charge of the orphanage I grew up in. He’s pretty much been like a father to me but that’s not why I call him Father Alon. He’s a priest as well."

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_sad
    chace "I didn’t know you were an orphan, Isagani."

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Really? I was! Hahaha. I grew up in the orphanage in Caticlan! You know, the place where you landed?"

    narrator "{i}The warmth in his voice surprised me. I had never heard him speak about this side of his life before. I paused for a second, then lowered my voice to match his.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Wait, did you grow up with Maja in the orphanage? Does Maja know him too?"

    isagani "Yeah. We both grew up at the same orphanage in Caticlan. Maja was the first one to get adopted, so she left a little earlier than I did."

    isagani "But we were close. Very close. Even back then. We still kept in contact even after she was adopted. I mean I was there when her foster father died."

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Don’t tell her, but I still keep in contact with Father Alon. She thinks I’ve moved on, but… well, he’s family. He’ll always be a part of my life."

    narrator "{i}Isagani smiled sadly, a faraway look in his eyes.{/i}"

    chace "I won’t say anything. I promise. But why don’t you want her to know?"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "I think she just needs to feel like she’s moved on from all of that Mateo stuff. She’s built her life, you know? I know what happened between you and her."

    narrator "{i}He looked down at his plate, his fingers idly pushing around a piece of lumpia.{/i}"

    isagani "Besides, Father Alon and I are kinda alike. Maja and him… they didn’t really see eye-to-eye. I think she really resented being an orphan, although I think she won’t admit it."

    narrator "{i}I was quiet for a moment, trying to take it all in. It made sense now – Isagani and Maja were really close.{/i}"

    isagani "I love Father Alon. He gave me a lot. He’s the reason I’m the man I am today."

    isagani "I love Maja too. She’s like family to me. I was there when she told me she felt like a girl. I was there when she told me her new name was gonna be Maja."

    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}He laughs, pointing to the dessert section. There was a tray filled with Maja Blanca.{/i}"

    isagani "Hahaha. I was like: you’re gonna be a damn pudding?"

    narrator "{i}I couldn’t help but admire how open Isagani was being. For someone who usually kept things light, this was a rare glimpse into his personal life, and I felt honored to hear it.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    chace "I appreciate you opening up to me, Isagani. It’s nice that you still keep in touch. And I promise that I won’t say a word to Maja."

    isagani "Thanks, Chace."

    stop music fadeout 1.0

    play music more_festivities

    narrator "{i}I glanced over at Maja again. She’s at the pasta bar, lining up with the others. I couldn’t understand why people are willing to queue for that.{/i}"

    narrator "{i}We both look to the plates of food that we have on the table. My stomach roared. I haven’t eaten in a day.{/i}"

    chace "Now, let’s eat before this gets cold. I’m soooo hungry."

    isagani "Finally! Let’s dig in!"

    narrator "{i}Isagani and I ate our food. Oh god. This… is… heaven.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Already thinking about getting seconds? Hahaha!"

    narrator "{i}As we continued to eat, the others returned from getting their plates. Liang and Perla took their seats, and Liang gestured toward his sister.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    hide chace CP1_normal
    hide isagani C_normal
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left_1
    show isagani alternate_costume_pose_2_polo_2_normal at left_2
    show maja pink_dress_normal_face at left_3
    show white alternate_pose_1_sando_normal_v2 at right_1
    show liang alternate_pose_1_shirt_normal at right_2
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at right_3
    with dissolve

    liang "Guys, this is Perla. She works at a nearby milk tea shop. Best bubble milk tea in town, I swear."

    narrator "{i}Perla gave a shy wave, her apron still tied around her waist. Joon-ho raised an eyebrow.{/i}"

    perla "Nice to meet you all."

    joonho "Why is she still wearing that apron?"

    isagani "Are you still on shift, Perla?"

    perla "No, my shift actually ended an hour ago. What about my apron?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 96.ogg"
    maja "Umm… your employers aren’t forcing you to wear that all the time, right?"

    perla "Don’t worry. It’s to promote the business, of course! Everywhere I go, people know I make the best milk tea in town!"

    perla "They don’t force me! I just love the brand so much!"

    chace "My company couldn’t pay me enough to walk around in a uniform 24/7 and you’re doing it because you wanted to?"

    narrator "{i}Memories of my workplace flood my brain. Imagine if Derek wanted me to wear an apron or t-shirt for our company. NOPE. NOT HAPPENING.{/i}"

    liang "Hey, at least Perla's committed. She’s getting free promotion everywhere she goes. Stop judging her!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 97.ogg"
    maja "Hey, nobody is judging her, Liang. We’re just curious."

    liang "She’s just doing what any committed employee who loves their work with their heart would do!"

    joonho "What are you getting at?"

    liang "In fact, I would GLADLY wear a shirt with the White Devil’s face on it wherever I go! To support the brand!"

    perla "I love it! It’s called having a building brand recognition."

    liang "Starting tomorrow, I’ll wear said shirt with the White Devil’s face and walk around the island for promotion!"

    joonho "Please no. Try that and you’re dead, Liang."

    liang "What?! Why?!"

    narrator "{i}We laughed. I see Maja and Isagani along with me. After a round of more chuckles, we moved on to talking about tomorrow’s plans.{/i}"

    liang "So, once the storm lifts, what are we thinking for tomorrow? Beach day, island hopping, maybe?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 98.ogg"
    maja "I’m down for some beach volleyball!"

    chace "Ugh, beach volleyball?"

    narrator "{i}I rolled my eyes, already imagining how out-of-breath I’d be after one game.{/i}"

    isagani "You guys should definitely try island hopping tomorrow! You’re gonna love it!"

    perla "I always see tourists doing some island hopping! I would love to try it!"

    liang "What do you think, boss?"

    joonho "I think some island hopping would be fun. Especially since there are six of us now."

    liang "Then that settles it! We’re gonna go island hopping tomorrow! Isagani, take us to paradise!"

    isagani "You got it! I’ll prepare the boat for tomorrow and-"

    stop music fadeout 1.0

    play music thunderstorm

    play sound thunder

    narrator "{i}A deafening clap of thunder rang out so loud it rattled the walls. The entire buffet area seemed to shake from the intensity.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked at left_1
    chace "AHHHH!!!"

    liang "WAHHHH!!"

    perla "AHHH!!"

    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}Joon-ho and Maja just sat there unfazed, watching us with amused expressions. Isagani was holding a chuckle. Joon-ho arched an eyebrow, sipping his drink like nothing had happened.{/i}"

    joonho "You three done screaming, or should we wait for another one?"

    show isagani alternate_costume_pose_2_polo_2_normal
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 99.ogg"
    maja "You guys are way too jumpy…"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left_1
    narrator "{i}As I rubbed my temples, trying to shake off the shock, one of the hotel staff approached the table, their expression a little too calm for what we just experienced.{/i}"

    narrator "{i}A soft chime played through the speakers of the hotel. A calm, professional voice echoed through the dining area.{/i}"

    hide chace CP1_normal 
    hide isagani C_normal 
    hide maja C_normal 
    hide white
    hide liang 
    hide perla 
    show recep_juan normal
    with dissolve

    show recep_juan sad

    recep_juan "Attention all guests, we would like to inform you that the severe weather conditions will persist through tomorrow."

    recep_juan "For everyone’s safety, we advise everyone to refrain from swimming on the beach. We recommend staying indoors."

    recep_juan "Please feel free to avail of our room service, which will be available 24/7 throughout the storm. Thank you for your understanding, and we hope you enjoy your stay at Hernan Resorts."

    show recep_juan normal

    hide recep_juan normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left_1
    show isagani alternate_costume_pose_2_polo_2_normal at left_2
    show maja pink_dress_normal_face at left_3
    show white alternate_pose_1_sando_normal_v2 at right_1
    show liang alternate_pose_1_shirt_normal at right_2
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at right_3
    with dissolve

    narrator "{i}We all groaned at the news.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 100.ogg"
    maja "So much for beach volleyball…"

    chace "And here I was thinking we’d get some sunshine."

    liang "Maybe we can do a stream of indoor stuff. What do people in a storm do? Lounge? Play board games?"

    joonho "We’re on break from streaming, remember?"

    perla "We won’t be getting more customers then…"

    narrator "{i}It's time for us to go back to our rooms. Perla says goodbye to Liang. She says that she lives nearby here in Boracay. We all said goodbye to her and went back to our rooms.{/i}"

    hide perla with dissolve

    narrator "{i}We walked back through the now mostly empty reception area, with the exception of the same jolly receptionist, while the storm was still howling outside.{/i}"

    narrator "{i}Joon-ho and Liang waved good night to us as thy went back to their room at the Presidential Suite.{/i}"

    hide white
    hide liang 
    with dissolve

    narrator "{i}As we walked back to our rooms, the rain continued to pound against the windows, and the wind howled through the hallways. Isagani, walking beside me, let out a long, tired yawn.{/i}"

    stop music fadeout 1.0

    scene bg black
    show chace CP1_normal at left 
    show maja C_normal at right 
    show isagani C_normal at center
    with fade

    play music sleeping_at_hotelroom

    isagani "What a day. I’m beat."

    chace "Yeah, I bet. You’ve been steering the boat, running around the resort, and dealing with us. Impressive you’re still standing."

    show isagani C_smile

    narrator "{i}Isagani chuckled, giving me a lazy smile as he nudged me lightly.{/i}"

    isagani "Yeah, well, someone had to keep things under control. Plus, I didn’t spend most of the day napping like you."

    show isagani C_normal

    show maja C_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 101.ogg"
    maja "Hahaha! He got you there, kuya!"

    show maja C_normal

    narrator "{i}We reached the door to our room, and Isagani swiped the keycard, the door clicking open.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 102.ogg"
    maja "Good night, kuya and Isagani. *sighs*"

    chace "Good night, Maja. See you. Be sure to upload those pics, kay?"

    isagani "Night, Maja."

    hide maja with dissolve

    show bg hotelRoom_lightsOn with dissolve

    narrator "{i}We closed the door. He stepped inside and immediately started kicking off his sandals, yawning again as he laid at his side of the bed.{/i}"

    isagani "I’m gonna crash. I can barely keep my eyes open."

    narrator "{i}I turned off half the lights and dimmed the other half. I felt a little restless, considering how long I’d already slept.{/i}"

    show bg hotelRoom_lightsDimmed with dissolve

    chace "You can crash, but I’m not sure I can sleep again. I already slept through most of the day."

    narrator "{i}Isagani gave me a tired smirk. He plopped down on the bed, not even bothering to get under the covers.{/i}"

    isagani "You could count sheep. Or you can watch videos. Or you could try their room service. Either way, I’m out."

    hide isagani C_normal with dissolve

    show chace CP1_normal at center with move

    narrator "{i}He rolled onto his side, pulling a pillow under his head and closing his eyes. Within minutes, his breathing slowed, and he was clearly falling into a deep sleep.{/i}"

    narrator "{i}The storm outside continued to rage, the wind howling against the windows. I stood up, moving over to the window to watch the rain for a bit.{/i}"

    narrator "{i}I unlocked my phone, the screen glaring in the dim light of the room. 9:30 PM. My eyes trailed to the upper corner—10 missed calls from Derek.{/i}"

    stop music fadeout 1.0

    play music thunderstorm

    narrator "{i}I groaned inwardly, rubbing my temple. Of course, he wouldn’t leave me ne. This is Derek we’re talking about.{/i}"

    show chace CP2_angry

    narrator "{i}I felt the familiar tug of frustration and guilt. It wasn’t like I didn’t know my responsibilities. But I had a life outside of work, and I needed to remind myself of that.{/i}"

    narrator "{i}I looked over at Isagani, still peacefully asleep, the rise and fall of his chest steady and calm.{/i}"

    narrator "{i}Just as I was about to dive deeper into my thoughts, my phone buzzed with a voicemail notification. Derek. Great.{/i}"

    show chace CP1_normal

    derek "Hey, Chace. My man! Our star performer! I know you’re on holiday and all, and it’s probably fun and exciting in Boracay and all, but let’s not forget that it’s only a holiday."

    derek "The real world is still out there, and it matters. We have deadlines, and things that need to get done."

    derek "I’m not saying you don’t need to spend your holiday and spend it working on the project instead-"

    narrator "{i}I rolled my eyes, exasperated, shaking my head. Yes, you are. You are saying that, Derek. Pft.{/i}"

    derek "A promotion is on the line, my star performer! We need this program fixed! I want you on you’re a-game! And-"

    narrator "{i}Right, because that’s exactly what I want to hear right now.{/i}"

    narrator "{i}Frustration bubbled inside me, but I pushed it down, trying not to let it ruin my mood. Shoving my phone aside, I flipped open and booted up my laptop.{/i}"

    narrator "{i}Work could wait.{/i}"

    chace "Dragon’s Heart? Hmm… Oh… I got just the thing. Reflection Link!"

    narrator "{i}I launched Reflection Link on my laptop. I sank back into the pillows, letting the music from the game fill the room. I took my trusty headphones and connected them to my laptop.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 43 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 43 
    with dissolve
    window show

    narrator "{i}The storm outside roared, wind and rain pelting the windows, but inside, I was cozy, wrapped up in a blanket, playing a video game.{/i}"

    stop music fadeout 1.0

    jump part5

label part5:
    scene bg black with fade

    "DECEMBER 15 (10 days before Christmas)"

    chace "Zzzzz… Zzzzz…."

    show bg hotelRoom_lightsOn with dissolve

    play music beachfront_hotel

    show chace CP1_sleeping at left
    show maja C_normal at midleft
    show isagani C_normal at center 
    show liang at midright 
    show white at right 
    with dissolve

    show maja C_annoyed

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 103.ogg"
    maja "Come on, Kuya! We’re going to miss breakfast!"

    isagani "Chace? Chaaaaaceee…"

    chace "F-Five more minutes… Zzzzz…"

    show maja C_normal

    liang "Is he always this heavy a sleeper?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 104.ogg"
    maja "Last time I tried to wake kuya Chace up it took me twenty whole minutes."

    liang "W-What? For real?"

    joonho "Here. Let me try. Give me my water jug."

    narrator "{i}I felt a sudden cold sensation on my face as someone pressed an ice-cold water jug against my cheek.{/i}"

    show chace CP1_angry2 at left 

    chace "Gyaaahhh!! Cold-cold-cold… You guys really couldn’t wait five more minutes?"

    show chace CP1_normal at left 

    show white C_smile

    narrator "{i}Everyone around me burst into laughter. Joon-ho stood at the foot of the bed, his arms crossed, a smirk on his face. He has a water jug on his hand.{/i}"

    liang "You were dead asleep, man. And you had Reflection Link still open! I didn’t know you were into visual novels like that."

    joonho "I finished that game years ago."

    show white

    show maja C_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 105.ogg"
    maja "OMG! I love Reflection Link! My fave is April! She’s so stunning! Oh my god, you’ve gotta get to the part where—"

    show maja C_normal

    chace "No spoilers! NO! SPOILERS! Also, why are you guys inside our room?"

    isagani "I… let them in. I had trouble waking you up so I brought Maja… and the rest of the gang."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 106.ogg"
    maja "Besides, it's already 9 a.m., kuya. We’ve got to go to the breakfast buffet before everything’s gone!"

    narrator "{i}I yawned and stretched, then froze mid-stretch as something outside the window caught my eye. Bright sunlight flooded the room, casting golden rays on the floor.{/i}"

    narrator "{i}The sun is shining… I blinked again, harder this time.{/i}"

    show chace CP2_shocked

    chace "Wait… what? The sun is shining? Wasn’t it supposed to keep raining?"

    narrator "{i}Joon-ho shrugged nonchalantly, spinning the handle of his water jug with his right finger.{/i}"

    joonho "Weather can be very hard to predict. But it might rain again later, so if you want to swim, now’s the time."

    chace "Swim? But… I thought we were going to wait it out."

    show chace CP1_normal

    joonho "Change of plans. Since the storm let up, we’re hitting the beach before the rain decides to make a comeback."

    isagani "Breakfast first, though! We’re not going anywhere on an empty stomach."

    liang "You won’t believe how awesome it looks outside. We’ve gotta take advantage of this. Let’s go!"

    narrator "{i}Maja was already by the door, her arms crossed and a foot tapping impatiently.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 107.ogg"
    maja "Come on, Kuya! You can shower and change after breakfast. We’ll all be down at the buffet."

    narrator "{i}I looked from one face to the next, realizing that there was no way I was getting out of this. Not that I wanted to, anyway.{/i}"

    narrator "{i}The thought of swimming in the warm sun and enjoying the beach was exactly the kind of escape I needed.{/i}"

    show chace CP2_normal

    narrator "{i}I sighed dramatically, then swung my legs over the side of the bed.{/i}"

    chace "Fine, fine. I’ll be down in five minutes."

    show chace CP1_normal

    joonho "Good. Because we’re not saving you any food if you’re late."

    narrator "{i}Isn’t it a buffet? I don’t think buffets run out of food.{/i}"

    hide white 
    hide liang 
    hide isagani C_normal
    hide maja 
    show chace CP1_normal at center
    with dissolve

    narrator "{i}They filed out, leaving me to freshen myself a little bit. I wet my face and brush my teeth just a little bit and then head towards the buffet.{/i}"

    show bg hotel_buffet

    narrator "{i}The breakfast buffet stretched before us, offering a mix of morning delicacies from different cultures.{/i}"

    narrator "{i}There were crispy bacon strips, golden hash browns, fluffy pancakes, and a wide selection of fruits.{/i}"

    narrator "{i}The centerpiece was an omelette station with every imaginable filling—peppers, onions, ham, cheese, mushrooms—and there were platters of Filipino breakfast staples like garlic fried rice, tocino, and dried fish.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at center
    with dissolve

    isagani "Chace! Chace! Over here!"

    narrator "{i}I see Isagani waving his hand, signalling me to come sit beside him. Maja cheerfully waves her hand too.  I sat down next to them. They already had picked their food.{/i}"

    show white alternate_pose_1_sando_normal_v2 at midright
    show liang alternate_pose_1_shirt_normal at right
    with dissolve

    joonho "Chace. We already got our food already. You should go get some. Breakfast ends at 10am."

    liang "But they usually stop refilling food at 9:40am."

    narrator "{i}Suddenly, a little robot whizzed by. It had \"BeBot\" displayed on its side, a metal chassis rolling smoothly across the dining floor.{/i}"

    hide chace CP1_normal at left
    hide isagani C_normal at midleft
    hide maja C_normal at center 
    hide white at midright
    hide liang at right 
    show bebot normal
    with dissolve

    bebot "Good morning! I’m BeBot: Breakfast Efficient Bot Operational Technician, ready to serve!"

    hide bebot normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at center
    show white alternate_pose_1_sando_normal_v2 at midright
    show liang alternate_pose_1_shirt_normal at right
    with dissolve

    narrator "{i}Maja gushed, holding up her phone for a quick snap.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 108.ogg"
    maja "Aww!! It’s so cute!!"

    hide chace CP1_normal at left
    hide isagani C_normal at midleft
    hide maja C_normal at center 
    hide white at midright
    hide liang at right 
    show bebot normal
    with dissolve

    bebot "Would you like to try a delicious omelette made just for you? I can customize it with all your favorite ingredients!"

    bebot "I’ll be waiting at the omelette station ready to cook you up a tasty treat! Kitakits!"

    hide bebot normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at center
    show white alternate_pose_1_sando_normal_v2 at midright
    show liang alternate_pose_1_shirt_normal at right
    with dissolve

    show maja pink_dress_normal_face
    narrator "{i}The little bot beeped cheerfully as it rolled over to the omelette station. Maja giggled.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 109.ogg"
    maja "Kitakits? Hahaha. Oh god. They really went all out with him!"

    show maja pink_dress_normal_face
    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Hahaha! That is so cool!"

    show isagani alternate_costume_pose_2_polo_2_normal
    chace "Kitakits? What’s that?"

    liang "It’s like slang in Tagalog. It’s like… hmm… see you there!"

    isagani "Yeah. When you’re expecting meet up with someone, you say “kitakits”!"

    joonho "Chace. Get your food now. It’s aleady 9:20am."

    hide liang 
    hide white 
    hide maja C_normal
    hide isagani C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at center
    with dissolve

    stop music fadeout 1.0

    play music stanislaw_manansala

    narrator "{i}I stood up to get some food. I grabbed a few sausages and a few pancackes. I went to the Filipino station to grab some garlic rice.{/i}"

    narrator "{i}Then, I made my way over to the omelette station, and I found BeBot already stationed there, its little screen flashing with all the options available.{/i}"

    narrator "{i}A few guests were gathered around, but just as I approached, a whole influx of customers suddenly lined up behind me, stretching far into the buffet area.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show bebot normal at right
    with dissolve

    bebot "Good morning, sir! How many omelettes would you like to order today?"

    narrator "{i}I scratched the back of my head, eyeing the menu. My companions probably already ate, so maybe I’ll just take two just in case another wants an extra serving.{/i}"

    chace "Two please. One for me, one for my companion."

    show bebot talking

    bebot "Would you prefer scrambled eggs or an omelette? Or perhaps an egg white omelette for a lighter option?"

    bebot "We also have the following fillings: ham, cheese, onions, mushrooms, bell peppers, spinach, tomatoes, and bacon."

    narrator "{i}Hmm… I scanned through the plates with the fillings.{/i}"

    bebot "You can also choose from the following sauces: tomato salsa, cheese sauce, or pesto drizzle."

    narrator "{i}Three sauces… Hmm… I haven’t even picked out the fillings yet.{/i}"

    bebot "Additionally, would you like your eggs cooked soft, medium, or hard?"

    bebot "And you can select a side: hash browns, toast, or a small fruit salad."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    narrator "{i}JESUS. CALM DOWN.{/i}"

    bebot "How about toppings? Would you like it topped with chives, sour cream, or grated cheese?"

    chace "Please calm down. One at a time, please!"

    show bebot normal

    bebot "This is noted. We aim to provide an optimal breakfast experience!"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}I took a deep breath, looking behind me. The line stretched a bit far. I didn’t want to hold up the line too much. The guests behind me were already chatting impatiently.{/i}"

    chace "Okay, I’ll have two omelettes. One with ham, cheese, and onions, medium-cooked. No sauce"

    bebot "No sauce, sir? I HIGHLY recommend trying either the tomato salsa, cheese sauce, or pesto drizzle."

    chace "Umm… Still no sauce. But... sure, top it with chives. And the second one… same as before but with cheese and bacon, please."

    bebot "The second one will have cheese and bacon, medium-cooked, no sauce but topped with chives. Is that correct, sir?"

    narrator "{i}I nodded, taking another look at the line.{/i}"

    bebot "Understood! I will prepare your order promptly and deliver it to your table. Please enjoy the rest of your buffet experience!"

    hide bebot normal with dissolve

    narrator "{i}Satisfied, I returned to the table where the others were waiting. I could feel the envious stares from the people lined up behind me as I left the station.{/i}"

    narrator "{i}When I sat back down, all the others were staring at the line at the omelette station. They all look at me.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at center
    show white alternate_pose_1_sando_normal_v2 at midright
    show liang alternate_pose_1_shirt_normal at right
    with dissolve

    isagani "Were you able to order omelettes for all of us?"

    chace "No… I ordered two. It wasn’t so busy when I first got there, but then the floodgates opened. I barely escaped."

    show maja pink_dress_normal_face
    narrator "{i}Maja sighed, watching the line grow even longer.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 110.ogg"
    maja "Great. Now I want an omelette too, but there’s no way I’m waiting in that line."

    joonho "Tsk. We should’ve gone earlier."

    show maja pink_dress_normal_face
    liang "Maybe we could sneak in later when it dies down?"

    joonho "I doubt that’ll happen anytime soon. It’s already 9:26am."

    isagani "So we’ll to wait for tomorrow to get special omelettes? Aw man…"

    narrator "{i}As if on cue, BeBot rolled over to our table, carrying a small tray.{/i}"

    hide chace CP1_normal at left
    hide isagani C_normal at midleft
    hide maja C_normal at center 
    hide white at midright
    hide liang at right 
    show bebot normal
    with dissolve

    bebot "Your omelettes are ready!"
    
    narrator "{i}BeBot’s small screen showed a happy face as it was presenting the food. The warm, savory smell of freshly cooked omelette with lots of filling topped with chives filled the air.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 04 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 04 
    with dissolve

    narrator "{i}I could practically feel my friends’ eyes on the tray.{/i}"

    narrator "{i}BeBot placed the first omelette in front of me, then paused, holding the second omelette with its claw.{/i}"

    bebot "Sir, I have one remaining omelette. Would you like to give it to one of your companions?"

    hide bebot normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at center
    show white alternate_pose_1_sando_normal_v2 at midright
    show liang alternate_pose_1_shirt_normal at right
    with dissolve

    narrator "{i}I glanced at my friends, and before I could even speak, Maja raised her hand.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 111.ogg"
    maja "Me, kuya! I’ll take it! Please!"

    isagani "No, I called it first! I’ll take it!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 112.ogg"
    maja "What? You didn’t call anything, Gani."

    liang "I would love to fight the two of you to get it. But boss clearly wants it as well."

    joonho "I guess it’s up to you to decide who gets it, Chace. But if I were you, I would just split it. But these two might disagree."

    narrator "{i}Really? A fight over this omelette? Hmm…{/i}"

    menu:
        "Give it to Isagani.":
            $isagani_rel+=1

            narrator "{i}I hesitated for a moment, glancing around the table. I remembered Isagani, who bravely made sure we arrived safely here in Boracay.{/i}"

            chace "Isagani, you want it?"

            isagani "Yeah, I do! Thanks, Chace!"

            hide chace CP1_normal at left
            hide isagani C_normal at midleft
            hide maja C_normal at center 
            hide white at midright
            hide liang at right 
            show bebot normal
            with dissolve

            bebot "Affirmative. Here is your omelette, sir."

            hide bebot normal
            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left


            show isagani alternate_costume_pose_2_polo_2_normal at midleft
            show maja pink_dress_normal_face at center

            show white alternate_pose_1_sando_normal_v2 at midright

            show liang alternate_pose_1_shirt_normal at right

            with dissolve

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 113.ogg"
            maja "Hey, no fair!"

            joonho "There’s always tomorrow, Maja."

            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing at left
            show maja pink_dress_normal_face
            narrator "{i}Isagani gives me a hug before digging in the omelette. I blush. Maja giggles.{/i}"

            show maja pink_dress_normal_face
            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 114.ogg"
            maja "*giggles* On second thought, yeah. I had no chance."

            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
            jump common5
        "Give it to Maja.":
            $maja_rel+=1

            narrator "{i}I hesitated for a moment, glancing around the table. I remembered Maja. She’s my sister for crying out loud.{/i}"

            chace "No need to fight over the omelette, guys. BeBot, give it to Maja."

            hide chace CP1_normal at left
            hide isagani C_normal at midleft
            hide maja C_normal at center 
            hide white at midright
            hide liang at right 
            show bebot normal
            with dissolve

            bebot "Affirmative. Here is your omelette, madam."

            hide bebot normal
            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left

            show isagani alternate_costume_pose_2_polo_2_normal at midleft
            show maja pink_dress_normal_face at center
            show white alternate_pose_1_sando_normal_v2 at midright
            show liang alternate_pose_1_shirt_normal at right

            with dissolve

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 115.ogg"
            maja "Yes!! Woohoo!!"

            narrator "{i}Maja pumped her fist in victory while Isagani sighed dramatically, leaning back in his chair.{/i}"

            isagani "I’ll remember this, Chace. You betrayed me for an omelette."

            chace "W-What? N-No! It’s not that, Isagani!"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 116.ogg"
            maja "Sister privileges, Gani!"

            isagani "Ugh fine. I’d done the same too if I had a sister so…"

            jump common5
        "Give it to Joon-ho.":
            $joonho_rel+=1
            $maja_rel+=1
            $isagani_rel+=1

            narrator "{i}I hesitated for a moment, glancing around the table. Isagani gave me a playful look, raising an eyebrow expectantly. But then I remembered how generous Joon-ho had been—he had covered the cost of the hotel rooms for all of us.{/i}"

            chace "I think I’ll give this one to Joon-ho. It’s only fair since he was the one who made this hotel visit possible in the first place."

            isagani "That does make a lot of sense. Yeah, I agree."

            show white alternate_pose_1_sando_normal_v2
            joonho "I’m not one to turn down food. Thanks, Chace."

            show white alternate_pose_1_sando_normal_v2
            hide chace CP1_normal at left
            hide isagani C_normal at midleft
            hide maja C_normal at center 
            hide white at midright
            hide liang at right 
            show bebot normal
            with dissolve

            bebot "Very important guest protocol initiated. Here is your omelette, Mr. White Devil. Would you like a glass of orange juice to go with it?"

            hide bebot normal
            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left








            show isagani alternate_costume_pose_2_polo_2_normal at midleft








            show maja pink_dress_normal_face at center








            show white alternate_pose_1_sando_normal_v2 at midright








            show liang alternate_pose_1_shirt_normal at right








            with dissolve

            joonho "I’m good. Thank you."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 117.ogg"
            maja "Aww… That means I have to wait tomorrow for an omelette."

            joonho "How about we share this one, then?"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 118.ogg"
            maja "Yes, please! Sharing is caring!"

            narrator "{i}Liang, however, shook his head, grinning.{/i}"

            liang "Nah, I’ll pass, boss. I’ll just hit the omelette station tomorrow before anyone else wakes up."

            show white alternate_pose_1_sando_normal_v2
            narrator "{i}Joon-ho smiled as he passed a slice to Maja and another to Isagani.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 119.ogg"
            maja "Mmm, this is so good!"

            show white alternate_pose_1_sando_normal_v2
            isagani "Definitely worth it. No wonder the line goes for so long!"

            jump common5
        "The omelette is MINE. ":
            $joonho_rel-=1
            $maja_rel-=1
            $isagani_rel-=1

            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
            narrator "{i}I gobbled up the omelette before anyone got a chance to speak. Delicious! No wonder people were lining up for this!{/i}"

            narrator "{i}I smiled at all of my friends. Unfortunately, all of them were shocked.{/i}"

            joonho "That all for you, Chace fella?"

            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
            hide chace CP1_normal at left
            hide isagani C_normal at midleft
            hide maja C_normal at center 
            hide white at midright
            hide liang at right 
            show bebot normal
            with dissolve

            show bebot talking

            bebot "As my friend Grim Ace once said: Friendo! Has gluttony too breached the depths of thy soul?"

            show bebot normal

            jump common5

    label common5:
        hide chace CP1_normal at left
        hide isagani C_normal at midleft
        hide maja C_normal at center 
        hide white at midright
        hide liang at right 
        show bebot normal
        with dissolve

        bebot "Please enjoy! If anyone else would like to place an order, please note that the current wait time is approximately…"

        bebot "ERROR. Breakfast operations will have been finished by the time the wait time will be up. We apologize and hope that you return tomorrow at our buffet."

        hide bebot normal
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show isagani alternate_costume_pose_2_polo_2_normal at midleft




        show maja pink_dress_normal_face at center




        show white alternate_pose_1_sando_normal_v2 at midright




        show liang alternate_pose_1_shirt_normal at right




        with dissolve

        narrator "{i}BeBot gave a final cheerful wave before rolling back toward the buffet station, leaving us with our food.{/i}"

        liang "How about I just go for another croissant?"

        chace "Not gonna lie, their croissants here are to die for! I’ll join you after this!"

        narrator "{i}We ate breakfast until 9:50 am. We see the line at the omelette station slowly growing shorter.{/i}"

        liang "Alright, let's hit the beach! We need to take advantage of the sun while we can."

        joonho "Go get ready, everyone. See you all at the beach."

    stop music fadeout 1.0

    scene bg black with fade

    play music maja_theme

    narrator "{i}We all headed back to our rooms to change. I exited the room quick.{/i}"

    show bg beach_parasol with fade

    show chace SP1_normal with dissolve

    narrator "{i}The sun was shining brightly as I stepped out of the resort and onto the beach at 10:30 am. It hung high in the sky, casting a warm golden light that danced across the sea waters.{/i}"

    narrator "{i}The sand was warm beneath my feet, soft and powdery, stretching endlessly along the shore. The sound of the waves crashing against the shore felt relaxing.{/i}"

    narrator "{i}Palm trees swayed gently in the light breeze. The wind was soothing, unlike the winds yesterday.{/i}"

    narrator "{i}A few families were scattered across the beach, some lounging under colorful umbrellas, while others splashed playfully in the water. A few children built sandcastles nearby.{/i}"

    narrator "{i}It was hard to believe that just yesterday, the storm had raged on, pounding the coast with rain and thunder. There was no trace of it now—the sky was a perfect shade of blue, and the air smelled like salt and sea.{/i}"

    chace "Ahhh… So this is Boracay…"

    narrator "{i}As I admired the view, I spotted Isagani walking down from the resort, his broad shoulders gleaming in the sunlight. I blushed – seeing his Moreno body.{/i}"

    show chace SP2_blush 

    show chace SP2_blush at left 
    show isagani S_normal at right 
    with dissolve

    isagani "Finally! The sun! And wow - You look good, Chace!"

    narrator "{i}I glanced down at myself, suddenly feeling a little self-conscious. I was wearing navy blue swim trunks with a simple design.{/i}"

    narrator "{i}My body was nothing compared to him. He’s muscular. My body looks terrible… Maybe I should have put a shirt on? I tried so hard not to blush.{/i}"

    chace "T-Thanks, Isagani. Y-You look good too. Took you long enough, though"

    isagani "Sorry for taking so long to change. I had way too much food at breakfast. I think I might have overdone it."

    narrator "{i}He chuckled, a hint of embarrassment coloring his cheeks as he gestured towards his stomach. I laughed, remembering how much he had piled onto his plate.{/i}"

    show chace SP2_happy

    chace "Yeah, you practically cleaned out the garlic rice!"

    isagani "Hey, I rarely get a chance to eat at the buffet here. Give me some slack! Haha."

    show chace SP1_normal at left_1
    show isagani S_normal at left_2
    show maja S_headband at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    with dissolve

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 120.ogg"
    maja "Well, if this isn’t a perfect beach day, I don’t know what is!"

    show liang S_happy

    liang "FINALLY, BORACAY! There’s no storm! Boss, come here!"

    joonho "Stop calling me boss, Liang. Tsk… Anyway, this weather’s perfect. Should’ve brought the drone though."

    show chace SP1_happy

    chace "Finally! We can go swimming! Yes!!"

    perla "Sorry I’m late, everyone!!"

    show perla S_normal at Position(xcenter=0.90, yalign=1.0)  with dissolve

    narrator "{i}Before I could say more, Perla appeared, looking lively as ever. She waved enthusiastically as she made her way down to the beach, the sun bouncing off her skin.{/i}"

    perla "I’m ready for some beach time! Finally, no more storms."

    narrator "{i}She kicked off her flip-flops and let her feet sink into the sand, taking in the view with an exaggerated sigh.{/i}"

    show maja S_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 121.ogg"
    maja "Ooh! Hello Perla!!"

    show liang S_normal

    liang "Took you long enough to get down here! Were you promoting the milk tea shop on the way?"

    show perla S_wink

    perla "Hey, you never know! Every opportunity is a chance for more business."

    show perla S_normal
    show chace SP1_normal

    chace "Anyway, how’s Keef doing? Doesn’t he want to join us?"

    perla "He’s busy doing a singing gig down at a hotel."

    joonho "Too bad Keef can’t join us then. If he was here, then there would five of us guys. We could’ve done a shirtless flex off."

    show chace SP1_shocked

    chace "F-Flex off?"

    isagani "Well, you guys ready for a swim? Or are you just gonna stand there and talk?"

    show chace SP1_laugh

    chace "I’m ready to swim! I’m so ready! The water looks soooo good!"

    joonho "Come on, let’s hit the water. No point in wasting a perfect day like this."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 122.ogg"
    maja "Last one in’s a rotten egg!!"

    liang "Look out for me, water!!"

    perla "What? Hey! No fair! You guys got a head start!"

    narrator "{i}With that, we all sprinted towards the waves, laughter echoing across the beach as we embraced the beautiful day ahead.{/i}"

    narrator "{i}We dove into the ocean, and instantly, the cool water washed away the heat of the day.{/i}"

    show chace SP1_happy

    narrator "{i}We swam for what felt like hours, racing each other through the water, laughing as we kicked up waves.{/i}"

    narrator "{i}I challenged Isagani to a race, and though I tried my hardest, he beat me by a few strokes every time, his long arms cutting through the water effortlessly.{/i}"

    chace "Oh god… You’re so fast, Isagani!"

    isagani "I was raised here, Chace! You can’t beat me!"

    show chace SP1_normal

    joonho "Not if I can. I’ll raise you, brother."

    isagani "Heh! You’re on, bro!"

    narrator "{i}Maja, Perla and Liang were busy playing around, splashing water at each other.{/i}"

    show liang S_shocked

    liang "H-hey!! No fair! That’s two against one!!"

    show perla S_wink

    perla "Sorry, bunso! You shouldn’t have messed with me!!"

    show perla S_normal

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 123.ogg"
    maja "Hahaha get a taste of girl power!!"

    liang "W-Waahhh!!! I think I swallowed some seawater!!"

    show liang S_normal

    show maja S_headband

    narrator "{i}The beach echoed with our laughter and shouts as we enjoyed the perfect day.{/i}"

    call extra_sandcastle from return_extra_sandcastle

    stop music fadeout 1.0

    play music boracay_beach_xmas

    show bg beach_morning with fade

    show chace SP2_smile

    narrator "{i}After we had enough of the water, we retreated to the sand, setting our towels out and collapsing onto them, tired but happy.{/i}"

    narrator "{i}The others were still frolicking and taking vids in the shallows, but I stayed back, enjoying the quiet moment, watching the waves crash gently against the shore.{/i}"

    joonho "Do we really have to do this dance trend?"

    liang "Yes, boss. We have an account on that platform. We need to upload something."

    show maja S_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 124.ogg"
    maja "Please, Joon-ho? My friends will be so jealous if they see me with you!"

    joonho "Fine. Just a quick dance, okay? And don’t blame me if I mess up the dance."

    liang "We’ve been practicing it for 10 minutes already!"

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 125.ogg"
    maja "Yes! Okay, places!"

    narrator "{i}Perla, who was standing a bit off to the side, smiled and leaned in toward me and Isagani.{/i}"

    show chace SP1_smile

    perla "You guys want some milk tea later? Liang said it’s on him."

    chace "Oh, I’m in! What flavors do you have?"

    show perla S_wink

    perla "Classic pearl, taro, matcha, brown sugar, you name it. I'll make sure to hook you up with something good."

    perla "Or… I can whip up something special! Something new!"

    show perla S_normal

    isagani "Sounds perfect! Definitely need a cold drink after all this swimming."

    perla "Perfect! I’ll be back!"

    narrator "{i}As we were chatting, Isagani’s phone started buzzing. He glanced at it and then stood up, walking a little further away for privacy.{/i}"

    hide isagani S_normal 
    hide maja S_normal  
    hide liang S_normal 
    hide white S_normal 
    hide perla S_normal 
    with dissolve

    show chace SP1_normal at left with move

    narrator "{i}His phone was pressed to his ear, and his expression was serious, more focused than usual. I could hear bits of the conversation as he paced a few feet away from me, his voice low and respectful.{/i}"

    narrator "{i}When he hung up, he walked back towards our spot.{/i}"

    chace "Something came up?"

    show isagani S_normal at right with dissolve

    narrator "{i}Isagani pocketed his phone and sat back down next to me, wiping a few droplets of water from his face.{/i}"

    isagani "Nah. It’s just Father Alon. We’re supposed to meet later at the Holy Rosary Parish here on the island. I need to give him the gift I brought from the mainland."

    narrator "{i}Hearing the name caught my attention immediately. Father Alon. Isagani had mentioned him before, at the dinner buffet.{/i}"

    chace "Oh yeah, Father Alon. You mentioned him before. He’s the priest at the orphanage, right?"

    narrator "{i}Isagani nodded, leaning back against his elbows as he looked out toward the ocean.{/i}"

    stop music fadeout 1.0

    play music fatherAlon_reveal

    isagani "Yep. The orphanage was my home for a long time, and Father Alon was like a dad to me and a lot of the other kids."

    isagani "Always made sure we had everything we needed, even if the orphanage was struggling. We didn’t have a lot of funds. We would often pair rice with soy sauce just for us to eat."

    isagani "But he would sometimes buy food out of his own pocket just for us to be happy. Me, Maja, and all the other kids there."

    narrator "{i}I glanced over at Maja, who was still filming a video with Joon-ho and Liang, her carefree laughter echoing across the beach. Joon-ho kept forgetting the dance. Lmao.{/i}"

    isagani "Hahaha. They couldn’t get it right."

    chace "Do you think that maybe Father Alon knows... you know, about why Maja was left here?"

    narrator "{i}Isagani glanced at Maja, who was absentmindedly teaching Joon-ho the dance. It’s hard to not notice Liang laughing near her.{/i}"

    isagani "Maybe. I mean he’s the one who handled her adoption, so I’m sure he knows some details. But I’ve never asked. It’s not really my place, and honestly, it’s not something we’ve talked about much."

    chace "What do you usually talk about?"

    isagani "Bodybuilding, basketball, food, Boracay... muscles? I don’t know. Anything but adoption. Father Alon never really talked about the reasons behind why some of us were in the orphanage."

    narrator "{i}That answer left me feeling unsettled. If Father Alon did know, would he even tell me? Part of me wanted to meet him, to ask him directly, but I wasn’t sure if I was ready for whatever answers I might get.{/i}"

    narrator "{i}Isagani sat back on the sand, looking at me. The ocean’s waves rolled gently behind us, and the warm breeze tugged at the edges of my hair.{/i}"

    isagani "So, how was your relationship with your parents?"

    narrator "{i}I paused for a moment, allowing so many fond memories to wash over me. Mom. Dad.{/i}"

    chace "I was really close with them. We had this tight-knit family bond, you know?"

    isagani "Yeah."

    stop music fadeout 1.0

    play music chace_determination

    chace "I grew up in the States with them, and even though things were sometimes hectic with their jobs, they made time for me. I loved them. I still do."

    narrator "{i}Isagani took a sip of his water as he listened intently, giving me his full attention. His presence was calming, and he just nodded as I continued.{/i}"

    chace "We were like a team, you know? Mom, Dad, and me. I could talk to them about anything, and they were the kind of parents who supported me through everything—school, my career, everything."

    show chace SP1_sad

    chace "But... they never told me why they left Maja. I was there. We left her on Christmas day. I just promised her that we’ll always be together."

    chace "There was a fight between the two of them… Something about another family. And then we left for the States. I-I remember seeing Maja crying as we left her."

    narrator "{i}Isagani shifted a little closer, sitting next to me in quiet support.{/i}"

    isagani "And that was it?"

    chace "Yeah. That was it. They never talked about it again. Whenever I talk about Maja they would just change the conversation or pretend that she didn’t exist."

    chace "They weren’t the type to hide things from me, or so I thought, but on this... they stayed silent. Not a peep."

    narrator "{i}My hands dug into the sand, and I stared at the grains slipping through my fingers.{/i}"

    chace "But they’re gone now, and I’ll never get the answers from them. They-"

    show chace SP1_normal

    narrator "{i}Perla came over, interrupting the moment with a cheerful smile.{/i}"

    show perla S_normal at center with dissolve

    perla "Hey, sorry to interrupt! Just wanted to clarify—what sugar level do you want for the milk tea later?"

    perla "I’ve got the order down, but I wasn’t sure if you wanted it extra sweet or not."

    chace "Uh, I’ll go for regular, thanks. Not too sweet, but sweet enough to taste."

    isagani "Can you make it less sugar. Like 50\%?"

    perla "Oh sure! Thank you, guys! This’ll be ready soon!"

    narrator "{i}Perla gave a thumbs-up before walking towards Joon-ho, Liang and Maja. As soon as she was out of earshot, Isagani turned back to me.{/i}"

    hide perla S_normal with dissolve

    isagani "I know Maja told me they passed away. But she never told me how. I didn't push her for details. So, if I may ask what... happened?"

    narrator "{i}I inhaled deeply, my heart tightening as I thought back to last year.{/i}"

    chace "It was... it was a snowstorm. Last winter. I was at work, trying to finish up some projects with Derek before Christmas so I could take time off."

    isagani "Derek? Who’s Derek?"

    chace "He’s just my boss. Nosy guy. Annoying. Doesn’t believe in overtime pay. That kind of guy."

    isagani "Yikes. That guy sucks."

    show chace SP1_sad

    chace "Anyway, I remember getting a call from them just a day before it happened. They told me they were going to the cabin up north, like we always did."

    chace "It was supposed to be a quiet holiday getaway, just the three of us. I was planning to join them later."

    chace "But I never made it in time. There was a massive snowstorm, one of the worst in years, and they got caught in it while driving back from town. They didn’t make it."

    chace "The car was found buried in snow the next morning. The authorities said the storm was too sudden, too strong. There was no way they could have made it out."

    isagani "Oh god…"

    chace "I wasn’t there. I was stuck at work, going through emails, while they..."

    narrator "{i}My voice cracked. I stopped for a moment, my throat tight, trying to keep my composure.{/i}"

    isagani "You don’t have to continue, Chace. I understand."

    chace "Nah, it’s fine. It’s just… It’s my first Christmas without them. I didn’t know how I’d handle it, so I came here, to the Philippines to finally see Maja."

    narrator "{i}There was a long silence, only the sound of the ocean and the distant laughter of our friends. Isagani didn’t say anything for a moment, and then he placed a gentle hand on my shoulder, his grip comforting and steady.{/i}"

    isagani "I’m so sorry. I didn’t know it was that bad. I can’t imagine how hard that must’ve been for you."

    chace "it’s strange, you know? They were such a big part of Christmas for me. Every year, we’d decorate the house together, put up the tree, and do all the things that made the holidays feel magical."

    show chace SP1_normal

    chace "Now, everything just feels... empty without them."

    isagani "Losing the people you love... it’s never easy. If you ever want to talk about them, or anything else, I’m here. You don’t have to carry all of that alone."

    narrator "{i}Talking to Isagani made me realize how much I still missed my parents. Mom. Dad. And this trip is one way to cope with losing them.{/i}"

    narrator "{i}I’m here, in the Philippines, with Maja, who I’ve barely seen since I was a kid, and I can’t help but feel like I’m still trying to piece together why they left her here.{/i}"

    isagani "You know, Father Alon might be able to help with some of those questions you have about your parents and Maja."

    isagani "He might know more than I do about what happened back then. I don’t think Maja knows everything either, or if she does, she’s never shared it."

    chace "I hope so. It’s been eating at me for a while. I don’t want to talk about my parents to her, especially now that we’re just starting to reconnect."

    isagani "I get that. It’s a… pretty delicate situation. But sometimes, getting answers can help with healing. If you want, I can set up a time for you to meet Father Alon when I go to see him later."

    chace "Thanks, Isagani. Come to think of it, I’ll tell you when I’m ready."

    isagani "No rush. Just take it at your own pace."

    narrator "{i}We sat in silence for a few minutes, just listening to the waves crashing against the shore, the weight of the conversation slowly lifting as we watched our friends in the shallow.{/i}"

    stop music fadeout 1.0

    play music boracay_beach_xmas

    narrator "{i}Perla approached us, smiling.{/i}"

    show isagani S_normal at center with move

    show perla S_normal at right with dissolve

    perla "Hey guys, the milk tea’s ready! Let’s go! I ordered the halo-halo milk tea for all of us!"

    narrator "{i}I glanced at Isagani, and we exchanged a quick look of shared amusement. Neither of us seemed particularly excited about milk tea right now, but it was impossible to say no.{/i}"

    narrator "{i}Before I could respond, she was already calling for the others.{/i}"

    perla "Joon-ho! Maja! Liang! Come on!"

    show chace SP1_normal at left_1
    show isagani S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    with move

    show white S_normal at right_1
    show liang S_normal at Position(xcenter=0.80, yalign=1.0) 
    show maja S_headband at right_3
    with dissolve

    narrator "{i}Joon-ho approached us, shaking his head and massaging his temple.{/i}"

    joonho "Finally. That’s over. I don’t think I’m cut out for all this dancing."

    liang "Relax, Joon. It’s done. Don’t worry."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 126.ogg"
    maja "You were amazing! I love it!"

    joonho "Really? Well, thanks, Maja."

    isagani "C’mon, Chace. Let’s go."

    show bg milktea_shop with dissolve

    narrator "{i}We made our way to the booth and, as promised, the halo-halo milk tea was already prepared. Perla came forward – with her own cup, adorned with colorful layers of sweetened fruits and creamy toppings.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 05 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 05
    with dissolve

    perla "Guys, you have to try this! It’s the perfect blend of flavors!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 127.ogg"
    maja "OMG! That does look good! Let’s try it, kuya!"

    narrator "{i}Maja took hers as she clutched my arm. I can’t help but stare at mine. It looked strange in the cup — like a fusion of so many flavors and textures all crammed into one drink.{/i}"

    isagani "Mmm… It’s delicious! I love it! Thanks, Perla!"

    show liang S_happy

    liang "Delicious as always, sis!"

    narrator "{i}I took a sip, savoring the blend, but something about it felt… right. The sweetness of the ube, the chewy tapioca pearls, chunks of jelly, and other mix-ins swirling around in there.{/i}"

    narrator "{i}It’s delicious!{/i}"

    show liang S_normal

    chace "I mean, it’s delicious! I like it. But, why don’t we just get the real dessert? I mean, we’re in the Philippines! Halo-halo is everywhere. Why mess with perfection?"

    narrator "{i}Maja wrinkled her nose playfully before taking another sip of her milk tea.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 128.ogg"
    maja "Eh, not everyone likes crushing the ice, kuya. It gets messy! Not to mention that It’s tiring. I’m a lazy girl."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 129.ogg"
    maja "Plus, I’m more of a kakanin girl. Bibingka, suman, kutsinta are just heavenly! Don’t let me get started on puto bumbong during Simbang Gabi!"

    isagani "Honestly, I don’t really like desserts in general."

    narrator "{i}He flexed his arm slightly, not really showing off but just making his point. He took another sip.{/i}"

    show chace SP1_blush

    narrator "{i}I blushed. Hide it Chace, damn it!{/i}"

    isagani "Too much sugar, bad for the muscles. I’m more of a savory guy."

    show chace SP1_normal

    chace "Seriously? Halo-halo is another gem of Filipino food!"

    liang "Not every Filipino is the same, you know. Some of us like to keep our six-pack abs intact."

    narrator "{i}He flexed his own muscles, trying to match Isagani’s earlier display. Joon-ho touched Liang’s “abs”.{/i}"

    joonho "I don’t know about you, but I wouldn’t call this a six-pack, Liang."

    liang "Joon, hey! C’mon!"

    show perla S_wink

    perla "Hahahaha! He’s got you, bro!"

    show perla S_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 130.ogg"
    maja "Well, I think kuya’s got a point. I suppose we can at least try the halo-halo dessert later. Since kuya’s here."

    isagani "Yeah. I won’t take a bite. But I’ll be there."

    show chace SP1_smile

    narrator "{i}I laughed, raising my cup in a mock toast.{/i}"

    chace "To Filipino culture!!"

    allChara "To Filipino culture!"

    show chace SP1_normal

    narrator "{i}After finishing our drinks, Isagani put his arm around Joon-ho and Liang.{/i}"

    isagani "Hey, before we go, let’s get a group picture by the beach!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 131.ogg"
    maja "Ooh! Great idea! Let’s post it!"

    show bg beach_parasol

    narrator "{i}We all gathered near the parasols, the soft sand beneath our feet still warm from the sun’s rays. The ocean stretched out before us, its crystal-blue waters shimmering.{/i}"

    liang "I’ll set the camera on timer mode."

    isagani "Everyone in position!"

    narrator "{i}But as we posed for the shot, I noticed the sky darkening rapidly.{/i}"

    stop music fadeout 1.0

    chace "Uh… guys? Is it just me, or did it get really dark all of a sudden?"

    narrator "{i}The others turned their heads, and the cheerful mood quickly shifted. A mass of dark clouds appeared.{/i}"

    joonho "The storm… It’s back. The forecast was true."

    perla "Oh no…"

    play music thunderstorm

    show bg beach_parasol_thunder with fade

    narrator "{i}The parasols around us flapped violently, some of them toppling over as the wind gained strength.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 132.ogg"
    maja "Ahhh!! Oh god…"

    joonho "Run! Back to the hotel!"

    narrator "{i}Without wasting any time, we sprinted across the beach, sand kicking up behind us as the rain continued to pour.{/i}"

    narrator "{i}We could see people at sprinting to find some shelter from the rain. Families clutched their belongings and ran, we could see some kids struggling to keep up.{/i}"

    narrator "{i}As we reached the hotel entrance, we stumbled through the doors, gasping for air. I could feel my hair plastered to my forehead, and my swim trunks clung uncomfortably to my legs.{/i}"

    show bg hotel_reception
    hide chace SP1_normal 
    hide isagani S_normal 
    hide perla S_normal  
    hide white S_normal 
    hide liang S_normal
    hide maja S_normal
    show recep_juan normal
    with dissolve

    recep_juan "Mr. Hwang and Mr. Liang! You look wet! Wait um, let me give you and your guests some towels!"

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show white S_normal at right_1
    show liang S_normal at Position(xcenter=0.80, yalign=1.0) 
    show maja S_headband at right_3
    with dissolve

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 133.ogg"
    maja "Ugh! We’re all wet! Oh no…"

    narrator "{i}She glanced at her phone and winced.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 134.ogg"
    maja "And so is my phone! This is bad!"

    joonho "Just put it on some rice, Maja. I’ll ask the receptionist for some."

    liang "Good thing we’re all wearing swimwear! At least we won’t ruin our clothes!"

    perla "Yeah, but this isn’t exactly the refreshing ocean."

    isagani "But at least we got our milk tea before the storm hit, right?"

    joonho "And we got to swim in the ocean, brother."

    liang "Well, this storm totally ruined our plans for the banana boat ride later. Guess that’s off the table!"

    narrator "{i}The receptionist hurried towards us. He quickly handed a towel to Joon-ho, and then, one by one, to the rest of us—including Perla, who wasn’t even a guest.{/i}"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide perla S_normal  
    hide white S_normal 
    hide liang S_normal
    hide maja S_normal
    show recep_juan normal
    with dissolve

    recep_juan "Here you go, sir!"

    show perla S_normal at left with dissolve

    show recep_juan nervous

    perla "Oh, wow. Thank you, but I’m not a guest here—"

    recep_juan "N-No, it’s fine, ma’am. As long as you’re with Mr. Joon-ho, you’re more than welcome. Anything for his, uh, company."

    show recep_juan normal

    show white S_normal at right

    joonho "Can you bring some rice? My friend’s phone took a hit from the rain."

    show recep_juan smiling

    recep_juan "Of course, sir! I’ll arrange it right away. Please give me just a few moments."

    show recep_juan normal

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show white S_normal at right_1
    show liang S_normal at Position(xcenter=0.80, yalign=1.0) 
    show maja S_headband at right_3
    with dissolve

    narrator "{i}Isagani turned to the group with a yawn, running a hand through his damp hair.{/i}"

    isagani "I think we’re gonna head back to our room now. I’m so tired."

    chace "Some rest sounds pretty good right about now. I’m beat."

    joonho "Can’t argue with that. Storm or no storm, I could use a break myself."

    narrator "{i}Maja, busy fiddling with her phone inside the container of rice, glanced up.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 135.ogg"
    maja "Yeah, see you later, kuya! I might do the same after I make sure my phone isn't completely dead."

    isagani "Alright then, we’ll catch up with you later. Probably after we’ve dried off and had a nap."

    chace "See you guys later. We’re out."

    joonho "Rest up, you two."

    perla "Have a good rest."

    narrator "{i}We nodded and quickly made our way to the elevator, both of us just as eager to get out of our wet clothes and into some dry ones.{/i}"

    hide perla S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal 
    show isagani S_normal at right 
    show chace SP1_normal at left 
    with dissolve

    show bg hotelRoom_lightsOn with dissolve

    narrator "{i}After we headed back to the room with Isagani, both of us were still soaked from the downpour. The storm outside continued to rage, with heavy rain splattering against the windows.{/i}"

    narrator "{i}Once inside, we wasted no time grabbing fresh clothes.{/i}"

    show chace CP1_normal at left 
    show isagani C_normal at right 
    with dissolve

    isagani "Man, this weather really knows how to kill a vibe."

    narrator "{i}I glanced at the clock on my phone—it was 12:39 p.m.{/i}"

    chace "Feels like it should be nighttime already. It’s still early, but I’m wiped out."

    isagani "It’s like this storm sucked all the energy out of us."

    narrator "{i}We didn’t need to say much more. The exhaustion from the day, combined with the storm’s relentless fury, made sleep an easy decision.{/i}"

    narrator "{i}Both of us laid down on the beds, hugging the comforter.{/i}"

    narrator "{i}The room was cool, with the backdrop of the heavy rain as white noise…and before I knew it, we had knocked out completely.{/i}"

    narrator "{i}No alarms. No plans. Just sleep, with the storm humming its lullaby outside.{/i}"

    stop music fadeout 1.0
    
    scene bg hotelRoom_lightsOn with fade

    play music isagani_theme

    show chace CP1_normal with dissolve

    narrator "{i}I woke up to the sound of relentless rain pounding against the window, like the sky was falling apart. The room was dimly lit by the gray storm clouds outside, and the howling wind made the rain hit the glass harder than before.{/i}"

    narrator "{i}I glanced at my phone - 3:40 p.m. I stretched and turned to see Isagani already awake, doing push-ups on the floor.{/i}"

    show chace CP1_normal at left with move

    show isagani C_normal at right with dissolve

    isagani "Morning, sunshine. Or, well, afternoon. *grunts*"

    show chace CP1_sleeping

    narrator "{i}I stretched my arms above my head.{/i}"

    chace "*yawns* You're making me feel lazy. You’ve been up long?"

    show chace CP1_normal

    isagani "Not too long. Figured I’d make the most of the time that we have here. According to the news, the storm will last all night until tomorrow."

    chace "All night? Yikes, I guess that means you won’t be meeting with Father Alon."

    isagani "Afraid so. Don’t worry. Maybe tomorrow then."

    narrator "{i}Before I could respond, there was a knock on the door. The sound barely cut through the storm. I opened the door to see Joon-ho standing there.{/i}"

    show isagani C_normal at center with move

    show white at right with move

    joonho "Hey, Chace. Just wanted to give you a heads-up. Liang’s meeting his family for dinner, and Maja’s helping with the family dinner plans too. So, it’s just you two tonight."

    narrator "{i}He entered and sat on the carpeted floor. I exchanged a look with Isagani, who had stood up and wiped sweat from his forehead.{/i}"

    isagani "You mean Perla?"

    joonho "Yeah. He has other relatives living here as well."

    narrator "{i}He smirked, looking at me.{/i}"

    joonho "Keef’s here as well."

    chace "Oh, Keef? Isn’t he from Germany? Don’t tell me Liang has some German blood."

    joonho "Keef is a god father to Perla’s daughter. A ninong, so to speak. So he does pass as family."

    isagani "Wait, hold up—Perla’s a mother? Since when?"

    joonho "Wait, I thought you knew. Didn’t she tell you?"

    isagani "That’s... surprising. I didn’t even know Perla was... well, you know."

    narrator "{i}Keef is Perla’s daughter’s godfather. Who knew?{/i}"

    joonho "That’s why he’ll be there. The dinner might take a while and might last all night."

    chace "That’s cool. We can just grab room service then."

    joonho "Yeah, I figured you might want to. The storm’s not letting up, and it’s a mess outside. I think it’s better if you guys stay in. Besides, the room service here is top-notch."

    joonho "And don’t worry about the cost. I gotchu guys."

    chace "What? I can shell out money if you-"

    joonho "No worries, Chace. It’s on me."

    isagani "Thanks, man. We’ll just chill here."

    joonho "Anytime. You guys enjoy."

    narrator "{i}Joon-ho turned to leave but paused, looking back.{/i}"

    joonho "If you need anything, just hit me up. I’ll be at the family dinner, but I’ll sneak away if things get boring. You know how it is."

    narrator "{i}With a final wave, he disappeared down the hallway, the sound of the storm swallowing his footsteps. The door clicked shut behind him.{/i}"

    hide white with dissolve

    show isagani C_normal at right with move

    chace "Guess it’s just us tonight."

    isagani "Yeah, seems like it. You cool with room service?"

    chace "Absolutely. Besides, I don’t think we’re going anywhere in this storm."

    call extra_rainy_hotel_evening from return_extra_rainy_hotel_evening

    narrator "{i}I booted up my laptop, ready to dive back into Reflection Link, the visual novel I hadn’t finished yet. Since the others will be busy all night, might as well have an all-night gaming session.{/i}"

    isagani "That again, huh? You're going to play all night?"

    chace "Yeah. I haven't finished it yet, but I’m getting close. I might play all night if I have to."

    stop music fadeout 1.0

    play music don_and_donya

    narrator "{i}As the game loaded, my screen suddenly lit up with multiple notifications. My heart sank. Tons of missed calls from Derek.{/i}"

    narrator "{i}Groaning, I clicked on the voicemail tab. There were several messages waiting for me, all from Derek.{/i}"

    chace "Oh, great. Derek left me a bunch of voicemails. Yippee."

    isagani "Let me guess—he's not too happy with your little vacation."

    narrator "{i}VOICEMAIL 1:{/i}"

    derek "Chace, it's Derek. Again. I know you're on holiday, but it’s really important that you get back to me. We’ve got deadlines, man, and I need to know if you’ve talked to the guy yet."

    narrator "{i}VOICEMAIL 2:{/i}"

    derek "Chace, listen, I’m serious. We can’t afford for you to drop the ball on this one. Don’t make me come looking for you, alright? Just... check in, for both our sakes."

    narrator "{i}VOICEMAIL 3:{/i}"

    derek "Hey, it’s Derek again. Still haven’t heard from you. I know you’re probably having fun with the LADIES, but this is getting urgent. You can’t keep dodging this. Call me back. ASAP."

    narrator "{i}Isagani raised an eyebrow as Derek’s increasingly frantic voice filled the room.{/i}"

    isagani "Wow, this guy really doesn’t know when to let go."

    chace "Tell me about it."

    narrator "{i}VOICEMAIL 4:{/i}"

    derek "Chace, I am at my wit’s end here. You’ve got deadlines, you’ve got things to do. You have to pull it together and get back to me. This isn’t some game!"

    derek "This is your job. Your future, Chace! Get it together."

    narrator "{i}VOICEMAIL 5:{/i}"

    derek "I… I can’t believe this. You’ve gone completely off the grid, huh? What am I supposed to tell people? That you’ve abandoned your work?"

    derek "That you’re too busy playing video games in the Philippines to care about your actual life? You’re letting me down, Chace. Big time."

    narrator "{i}VOICEMAIL 6:{/i}"

    derek "Chace! If you don’t call me back in the next hour, I’m coming to find you! I swear! I’m not letting you off the hook this time! I’ll call your parents if I have to! Just—please—get back to me!"

    narrator "{i}Now he’s dragging my parents into this? I already told him that my parents are dead. But then again, this is Derek. He probably forgot.{/i}"

    narrator "{i}VOICEMAIL 7:{/i}"

    derek "Chace! I can’t breathe! If you don’t answer, I’ll—wait, I’m going to get my car keys. I’m coming to Boracay right now! I can’t take this anymore! Just—please—call me back! I’m freaking out!"

    show isagani C_smile

    narrator "{i}As the last message ended, I looked over at Isagani, who was laughing.{/i}"

    isagani "That dude. Oh man. Should we really be concerned?"

    chace "I think I need to call him back before he actually does come here. But honestly, what a drama queen!"

    show isagani C_normal

    narrator "{i}I dialed Derek’s number, rolling my eyes as the phone rang. Isagani glanced at me, raising an eyebrow.{/i}"

    isagani "Good luck, man."

    narrator "{i}I picked up my phone and dialed Derek's number, half-expecting him to be in full panic mode. It didn’t take a minute for him to answer.{/i}"

    derek "Chace! Hey, finally! My star performer! How’s it-"

    chace "Uh, Derek? About those voicemails… I-"

    derek "Oh, don’t worry about that. Anyway, I wanted to talk to you about the Jenkins-Harper project."

    narrator "{i}I blinked, still thrown off by how he brushed past the whole mini-meltdown.{/i}"

    show chace CP2_angry

    chace "Right, the project. You mentioned that like... several times. I’m on vacation. You do remember that, right?"

    derek "I was hoping you could just take a quick look at it. There’s a couple of things I need your input on. You’re still in front of your laptop, right? It’s nothing big, I swear."

    narrator "{i}I glanced over at my laptop, which was booted up with Reflection Link ready to go. I sighed.{/i}"

    chace "Fine. But just for today. After this, I’m officially back in vacation mode. You get no more favors until I’m back in the office. Deal?"

    derek "Deal, deal, deal! You’re a lifesaver, Chace. Oh god. Did you hear that Liz? Chace is going to fix your mess you godda-"

    chace "Derek, seriously—next time, just... relax. I’m fine, and the world won’t end because I’m on holiday."

    show chace CP1_normal

    derek "I know! I know! No worries!"

    derek "So the Jenkins-Harper project. There’s a small issue with the API integration, and I thought you could take a look at it. Shouldn’t take more than an hour."

    narrator "{i}I rolled my eyes again.{/i}"

    chace "Right. Well, I’ll get to it now."

    narrator "{i}I hung up, glancing over at Isagani, who was already smirking.{/i}"

    isagani "What was that all about? Don’t tell me you’re actually gonna do it."

    chace "Well, I can’t just let the project go downhill. We’ve been working on the Jenkins-Harper project for quite some time now."

    chace "I have to check on it at some point. Might as well check on it now so I won’t have to hear from him again."

    isagani "Good thing you told him ‘just for today.’ At least he’ll leave you alone after this, right?"

    chace "He better. After this, I’m definitely going back to gaming mode. This’ll be done in a few hours."

    isagani "That’s what I’m talking about! A few hours!"

    narrator "{i}A few hours.{/i}"

    stop music fadeout 1.0

    jump part6

label part6:
    scene bg black with fade

    "DECEMBER 21, 2023 (5 days to go until Christmas)"

    show bg hotel_lounge

    play music beachfront_hotel

    narrator "{i}A few hours! A FEW HOURS! It didn’t take a few hours.{/i}"

    narrator "{i}SEVEN DAYS. I worked on this for seven days.{/i}"

    narrator "{i}It’s no wonder the Jenkins-Harper project was in deep trouble. They only said it had a UI issue!{/i}"

    narrator "{i}Turns out it was more than just a UI issue. First, there was the API integration problem and then the errors with the UI/UX, it had a problem with security, the performance lag and the list goes on.{/i}"

    narrator "{i}I have been working non-stop on this project. I really just wanted it to end so I can continue my holiday.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 21 at truecenter 
    with dissolve
    

    narrator "{i}Throughout these days, I found myself gravitating toward the lounge, where I could enjoy the beautiful Christmas decorations and a stunning view of the beach.{/i}"

    narrator "{i}Isagani often joined me, offering moral support.{/i}"

    pause
    hide 21 
    with dissolve

    show 22 at truecenter 
    with dissolve
    pause

    isagani "Don’t stress too much! You got this, Chace!"

    isagani "Hmm… Should I eat dessert or not? Maybe not. I need to look like Father Alon!"

    narrator "{i}He would often do workouts with Joon-ho, and on a rare instance, Liang.{/i}"

    narrator "{i}I’m just very thankful that he’s there. Thank you, Isagani.{/i}"

    hide 22 
    with dissolve

    narrator "{i}Maja would pop in and out, always with a snack in hand. Classic Maja.{/i}"

    show 23 at truecenter 
    with dissolve
    pause

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 136.ogg"
    maja "Kuya! You’ve been glued to that screen forever! Plus, look at this shot I just took for my socials."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 137.ogg"
    maja "Want a candy cane, kuya Chace? Joon-ho got me this! Ooh! I need to take a pic of this first!"

    narrator "{i}Getting these little moments with Maja while I worked… it meant more to me than she probably knew.{/i}"

    hide 23 
    with dissolve

    narrator "{i}Liang would often chime in too, walking by and snickering.{/i}"

    show 24 at truecenter 
    with dissolve
    pause
    
    liang "Come on, it’s not like you’re in the office! Lighten up! There are tons of girls here, man! I-"

    liang "WAIT. You’re not into girls?! Really? Whaaaaaaaat?!?!"

    liang "Nah, just kidding. I know that you’re into guys."

    narrator "{i}I felt my face heat up—H-huh? How does he always know?!{/i}"

    hide 24
    with dissolve

    narrator "{i}Sometimes, I’d chat and hang-out with Joon-ho at the lounge, who was always ready with a random trivia here and there.{/i}"

    show 25 at truecenter 
    with dissolve
    pause

    joonho "You know Christmas Day isn’t really the exact day when Christ was born, right? Historians think it’s closer to spring. Most people don’t know Christmas was adapted from old pagan festivals."

    joonho "Hm? You wanna talk about my streams? Which one?"

    joonho "The Aokigahara incident? You saw that, huh? Nah, we’re not gonna talk about that one. We took that down for a reason. Nice try, though."

    narrator "{i}Any chance to talk with the White Devil while working? Absolute win.{/i}"

    hide 25
    with dissolve

    narrator "{i}BeBot would often come, delivering me food. Ordered by Joon-ho himself.{/i}"

    show 26 at truecenter 
    with dissolve
    pause

    bebot "Hello, sir! I have your order of adobong manok and a refreshing mango smoothie! Courtesy of the White Devil himself. Enjoy!"

    bebot "My sensors detect high levels of boredom. Initiating humor mode: Why did the robot cross the road? To optimize traffic flow with efficient algorithms. Ha. Ha."

    bebot "Subject is not laughing. ERROR. Reporting to system operator for humor mode recalibration."

    narrator "{i}Bebot’s jokes would help… I think… Hmm….{/i}"

    narrator "{i}I mean, the jokes… Who programmed them?{/i}"

    narrator "{i}At least Bebot tried. Bebot really did.{/i}"

    hide 26
    with dissolve

    narrator "{i}There was also a time when Perla came with a refreshing cup of bubble tea – this time Wintermelon flavored.{/i}"

    show 27 at truecenter 
    with dissolve
    pause

    perla "Here, this will perk you up! Trust me; it's the best way to fuel those brain cells!"

    perla "I… hope you like Wintermelon, though. I gave the same one to Isagani."

    narrator "{i}They tasted great! I preferred the Taro one that she brought the next day though. Just sayin. Just sayin.{/i}"

    narrator "{i}She would talk about how her kids love the stuff and she would bring some home… sometimes.{/i}"

    hide 27 
    with dissolve

    narrator "{i}Oh… Keef also came when he auditioned for Hotel Hernan. He tried to perfect the lyrics of his original song in front of me.{/i}"

    show 28 at truecenter 
    with dissolve
    pause

    keef "I didn’t know you were a programmer, Chace. I just hope you love what you’re doing."

    keef "Should I go with Always Christmas with you? Or should I go with When I’m with you, it’s Christmas?"

    keef "Hmmm… You really think so? Well, Never Christmas Without You does have a better ring to it! Perfect. Thanks, Chace."

    narrator "{i}Too bad he didn’t perform the entire song though. I would have loved to hear all of it. But he did sing snippets of it!{/i}"

    narrator "{i}Keef kept me entertained. Who knew live music could be such a productivity hack?{/i}"

    hide 28 
    hide white_overlay
    with dissolve

    show bg hotelRoom_lightsDimmed with fade

    show chace CP1_normal at center with dissolve

    narrator "{i}The seven whole days I had spent glued to my laptop had taken their toll on me. My fingers were practically numb from typing, my eyes sore from staring at the screen, and my brain... well, I was pretty sure it had short-circuited at some point.{/i}"

    narrator "{i}Derek's voice, however, was full of joy and relief.{/i}"

    derek "It’s finally working! By the sweet mother of Jesus himself! IT’S FINALLY WORKING!"

    derek "Chace! You did it! The program is running perfectly. I can’t thank you enough. You’ve saved us. Seriously. This project would've been dead in the water without you."

    narrator "{i}I mumbled, pinching the bridge of my nose.{/i}"

    chace "Yeah, great. Just... don't bother me again, okay? I wanna spend the holidays in peace."

    derek "Yes yes yes!! Ohhh I’ll do so much more than that! I could kiss you! I could kiss you!!"

    show chace CP1_angry

    chace "WHAT? Hell no! Will you just leave me alone?! No more emergency calls, man."

    chace "No more work. Just... let me have my vacation."

    show chace CP1_normal

    derek "I promise. No more calls. You’ve earned this, and then some. Oh man… The boss is gonna love this. Just you wait, I tell you!"

    derek "I’m actually getting a break too now that everything’s sorted, so... You deserve it."

    derek "And, uh, really... thanks again. Have a great holiday, Chace."

    chace "Yeah. Happy Holidays, Derek. Enjoy your time off too."

    narrator "{i}I hung up before he could say another word. I just sat there for a moment, staring blankly at my screen.{/i}"

    narrator "{i}Rubbing my eyes, I set the mug of coffee down with a dull clink and leaned back, finally allowing myself to relax.{/i}"

    narrator "{i}I stood up and stretched, the crack in my back making me groan. I looked around the room and realized Maja was sitting on the couch, wrapped up in a blanket, watching something on TV.{/i}"

    narrator "{i}A holiday movie, by the looks of it... it has snow all around, and has some wreaths. But it also has eerie music. A scary holiday movie? I don’t know.{/i}"

    stop music fadeout 1.0

    hide chace CP1_normal with dissolve

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 29 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 29
    with dissolve
    window show

    narrator "Desperate to find help, the mother approached the priests!"

    mother "Father Karrash, I need your help! My daughter is... possessed!"

    father_karrash "Have you tried singing “Jingle Bells” to her? It works wonders."

    narrator "And so, Father Marcust and Father Karrash tried to exorcise the spirit using the power of “Jingle Bells”."

    father_marcust "Let’s exorcise this spirit with the power of Christmas cheer!"

    father_karrash "Jingle Bells, Jingle Bells, Jingle All the Way!"

    father_marcust "Oh what fun it is to ride on a one horse open sleigh!!"

    reagen "I PREFER JOY TO THE WORLD!! (demonic)"

    allChara "AHHHH!!!"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja casual_teddy_with_teddy_normal at right
    with dissolve

    chace "Maja? What are you doing in here? Don't you have your own room?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 138.ogg"
    maja "AHHHH!!! Oh my god, kuya Chace! You scared me!"

    narrator "{i}She jumped, clutching the blanket tighter. Her eyes were wide, and she pointed at the TV.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 139.ogg"
    maja "This movie is intense. I didn’t want to watch it alone."

    chace "A scary holiday movie? That’s a thing? What’s the title?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 140.ogg"
    maja "T-The Christmas Exorcism… and it's really creepy, okay? I thought I’d come here and hang out with you, but you were busy working. So, I just... camped out here."

    narrator "{i}Christmas Exorcism? Really? I chuckled inside.{/i}"

    chace "I just didn’t realize you were here. I was so zoned out from that project. But it’s done now. I’m officially on vacation."

    play music sleeping_at_hotelroom

    narrator "{i}I flopped back onto the bed, letting out a sigh of relief.{/i}"

    chace "By the way, do you know where Isagani is?"

    narrator "{i}Before she could respond, there was a knock at the door. Maja jumped up and opened it, revealing Liang and Joon-ho standing there in their swimsuits.{/i}"

    show maja casual_teddy_with_teddy_normal at Position(xalign=0.30, yalign=1.0) with move
    show liang alternate_pose_1_shirt_normal at Position(xalign=0.70, yalign=1.0)
    show white alternate_pose_1_sando_normal_v2 at right
    with dissolve

    liang "Maja! Time to change into your swimsuit! We’re leaving in a few minutes!"

    narrator "{i}Maja looked between them and then back at me.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 141.ogg"
    maja "Kuya Chace, come with us! You’re free now, right?"

    narrator "{i}Joon-ho looked at me, surprised.{/i}"

    joonho "You finished the project already? Good for you."

    liang "Nice! You should totally join, then! It’s an invitation from Isagani, after all! Better hurry before he thinks you’re bailing."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    narrator "{i}I felt my cheeks flush at the thought.{/i}"

    chace "H-He invited all of us?"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    liang "Yeah, he did! Apparently, he’s been called for a gig! One of them called in sick, apparently."

    joonho "Maja, go to your room and get changed."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 142.ogg"
    maja "I’ll be quick! Gimme a few minutes!"

    narrator "{i}She dashed to her room next door, leaving me with the two guys.{/i}"

    hide maja C_normal with dissolve

    joonho "You should get changed too, Chace."

    liang "To the Wave Bar! Isagani said he’s going to be dancing!"

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_shocked
    chace "Dancing? I didn’t know Isagani could dance."

    joonho "Neither did we. I was honestly surprised. Who knew?"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}I quickly changed into my swimsuit. After a few minutes, Maja popped back out wearing her swimsuit.{/i}"

    show chace SP1_normal
    show maja S_headband at midleft 
    with dissolve

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 143.ogg"
    maja "Ready! Let’s go!"

    liang "Alright, let’s hit the beach!"

    narrator "{i}Liang lead the way as we followed him and Joon-ho out of the room.{/i}"

    stop music fadeout 1.0

    show bg wave_club with fade

    play music waveclub_night

    narrator "{i}As we made our way to the Wave Bar, excitement bubbled inside me. I hadn’t realized how much I needed this break, and now that my work was done, I was FINALLY ready to enjoy this.{/i}"

    narrator "{i}The walk to the WAVE Bar was serene. The beach was calm, the sound of gentle waves lapping against the shore like a soft lullaby.{/i}"

    narrator "{i}The moon hung high in the sky, casting a silvery glow across the sand, while stars twinkled brightly like tiny diamonds scattered in the night.{/i}"

    narrator "{i}A few people strolled along the shoreline, talking and chatting.{/i}"

    narrator "{i}As we neared the bar, the calm of the beach quickly gave way to the loud thumping of music, vibrant beats pouring from the speakers, drawing in a crowd of tourists and locals alike.{/i}"

    narrator "{i}Neon lights flashed, illuminating the open-air bar, which was buzzing with people laughing, drinking, and swaying to the music.{/i}"

    narrator "{i}We found a table just off the main dance area, a little closer to the water where the breeze was fresher. Perla was waiting for us, also in her swimsuit, approaching us as we sat down.{/i}"

    show chace SP1_normal at left
    show maja S_headband at midleft
    show liang S_normal at center 
    show white S_normal at midright
    show perla S_normal at right 
    with dissolve

    perla "Chace!! I’m so happy that you’re here! How’s the project?"

    joonho "He’s a free man. He just finished it a while ago."

    chace "Hey, Perla! Yeah, I just finished it. It’s officially my vacation now."

    show perla S_wink

    perla "Congrats! I’m so proud of you!"

    show perla S_normal

    liang "Working non-stop for seven days! Talk about boring. Makes me want to order a drink right about now."

    joonho "Oh, let’s order drinks."

    liang "What do you want, Chace?"

    chace "I’ll have a mango smoothie, please."

    narrator "{i}Liang, Joon-ho, and Perla headed to the bar to place our orders.{/i}"

    hide perla S_normal 
    hide white S_normal 
    hide liang S_normal 
    with dissolve

    show maja S_headband at right with move

    show chace SP1_normal at left with move

    stop music fadeout 1.0

    narrator "{i}As the music pumped from loudspeakers, I spotted Maja walking toward the ocean, her silhouette framed by the moonlight.{/i}"

    window hide

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 30 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 30 
    with dissolve

    window show

    show bg beach_night with dissolve

    play music moonlit

    narrator "{i}I decided to follow her. She paused at the water’s edge, the waves lapping at her feet as she looked up at the night sky.{/i}"

    chace "It’s beautiful, isn’t it?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 144.ogg"
    maja "Oh, kuya! You’re here too."

    narrator "{i}Maja kept glancing between me and the moon. She let out a small sigh.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 145.ogg"
    maja "Remember when we would stare at the night sky? When we were both in Caticlan?"

    narrator "{i}I nodded, a lump forming in my throat. Memories of our childhood came rushing back—those quiet nights when we’d sneak out to look at the stars.{/i}"

    narrator "{i}I would always tell her that I would love to be an astronaut, how she would love to be a singer, how we rode the small toy tricycles we had.{/i}"

    chace "Yeah. You would tell me about how you wanted to be a singer when you grow up."

    narrator "{i}Maja chuckled.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 146.ogg"
    maja "We would always talk about our dreams… we would make jokes… have fun."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 147.ogg"
    maja "We used to do this, remember? Before everything changed. Before we were… separated."

    chace "Yeah... I remember. I was 8. You were 4. It’s a miracle you still remember that."

    narrator "{i}Maja smiled, looking at me.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 148.ogg"
    maja "I honestly can’t believe we’re here, kuya. Together, after all these years."

    narrator "{i}I looked at her, and a lot of thoughts swam through my mind.{/i}"

    narrator "{i}The separation, the unanswered questions about why our parents left her behind, and now, here we were, reunited on this peaceful beach, under the same sky we used to marvel at as kids.{/i}"

    narrator "{i}We exchanged a quiet glance, then turned to look back at the others. The music was getting louder.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 149.ogg"
    maja "Hmm… It seems like the dancing is about to begin."

    narrator "{i}She smiled at me.{/i}"

    chace "Well, shall we, Maja? Wanna head back?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 150.ogg"
    maja "Yep! I can’t wait to see Isagani!"

    narrator "{i}The night was still young, and the sound of the music from WAVE Bar pulled us back to the group.{/i}"
 
    show bg wave_club with dissolve

    stop music fadeout 1.0

    play music waveclub_night

    narrator "{i}As we walked back toward the bar, I noticed everyone was gathered around the table, each holding what looked like a fruit shake.{/i}"

    show maja S_headband at midleft with move

    show perla S_normal at center
    show liang S_normal at midright
    show white S_normal at right 
    with dissolve

    perla "Hey guys! Your shakes are on the table!"

    narrator "{i}When I got closer, I caught the distinct scent.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 06 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 06 
    with dissolve


    chace "Wait… are those all durian shakes?"

    liang "Yep! You heard right. We all need to be healthy, and durian is absolutely packed with nutrients."

    chace "Yeah and the… smell is absolutely packing too…"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 151.ogg"
    maja "Three cheers for healthy shakes!"

    narrator "{i}I raised my eyebrow.{/i}"

    chace "Healthy, huh?"

    joonho "These shakes aren’t that healthy, though. All this sugar…"

    narrator "{i}He shrugged, rolling his eyes.{/i}"

    joonho "Never mind. Forget I said anything;."

    liang "Hey, it’s better than downing beer all night."

    joonho "Debatable."

    perla "Well… Durian is something… I guess."

    stop music fadeout 1.0

    play music firedancing_gani

    narrator "{i}The lights dimmed and the people around us cheered. As the sound of drums filled the air, a group of fire dancers emerged, their silhouettes highlighted by the flickering flames.{/i}"

    narrator "{i}They gathered in a circle and the crowd buzzed with excitement, and I felt a thrill run down my spine.{/i}"

    narrator "{i}The dancers moved in perfect harmony, twirling flaming poi and staffs that cast glowing trails through the night sky.{/i}"

    narrator "{i}I felt a knot of anticipation tighten in my stomach. It was Isagani’s turn.{/i}"

    narrator "{i}He strode confidently to the center of the circle, his bronzed skin glowing under the light of the fire.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 31 at truecenter
    with dissolve

    narrator "{i}I held my breath as he began his routine. The fire staff he held twirled effortlessly in his hands, spinning in complex patterns that made it seem as if he was controlling the flames themselves.{/i}"

    narrator "{i}The crowd watched in awe as he moved, the fire creating trails of light that followed his every spin.{/i}"

    narrator "{i}Every movement was fluid, precise, and captivating. He captivated.{/i}"

    narrator "{i}And then, Isagani brought the fire staff to his lips and breathed out, sending a huge plume of fire into the air. The flames roared, bright and fierce, illuminating the entire beach.{/i}"

    hide white_overlay
    hide 31
    with dissolve

    show chace SP1_blush at left

    narrator "{i}The crowd gasped, and I could feel my cheeks burning—not just from the heat, but from the way Isagani looked while he did it.{/i}"

    narrator "{i}He looked powerful, graceful, and in complete control of the elements. It was… hot. Literally hot.{/i}"

    narrator "{i}I could feel my heart racing as he finished his performance, and I turned to Maja, only to see her smirking knowingly at me.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 152.ogg"
    maja "Somone’s blushing…"

    chace "I’m not! It’s just the fire…"

    narrator "{i}Maja giggled, taking another sip of the durian shake. She makes a face.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 153.ogg"
    maja "Bleh… Oh god that’s awful. Sure, sure. I mean, he did just breathe fire. But that’s not why your face is turning red, right?"

    narrator "{i}I shot her a look, but the blush on my cheeks only deepened. She was right, and I knew it. Isagani was… he… well…{/i}"

    narrator "{i}Look, I just couldn’t tear my eyes away from him, okay?{/i}"

    narrator "{i}As the performance came to an end, the crowd erupted into applause. Isagani and the fire dancers gave a humble bow, wiping the sweat from his forehead before making his way back to the bar.{/i}"

    narrator "{i}He went around the tables across from us, getting tips.{/i}"

    hide chace SP1_blush
    hide maja S_normal
    hide perla S_normal
    hide liang S_normal
    hide white S_normal
    with dissolve

    show isagani fire_normal at center with dissolve

    isagani "Thank you so much. Thank you, sir."

    male_tourist "Oh man that guy was amazing!"

    male_tourist_2 "Did you even give him a tip?"

    male_tourist "I sure did! You should also give him a tip!"

    male_tourist_2 "You’re absolutely right. Wait, lemme go grab my wallet."

    narrator "{i}After a few minutes, he joined us.{/i}"

    hide isagani
    show chace SP1_normal at left_1
    show maja S_headband at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with fade

    stop music fadeout 1.0

    play music isagani_theme

    show liang S_laugh

    liang "Bro, that performance was on FIRE! Literally!"

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 154.ogg"
    maja "You were amazing, Isagani!"

    perla "Spectacular! Bravo!"

    show chace SP1_happy

    chace "That was incredible, Isagani!"

    show liang S_normal

    narrator "{i}Joon-ho stood up, handing Isagani the durian shake we had saved for him.{/i}"

    joonho "Nice job, man. Here’s your prize."

    isagani "Thanks, guys. I really appreciate you being here. It means a l-"

    show chace SP1_normal
    show maja S_headband

    narrator "{i}Isagani reached for the drink, only to recoil slightly when he caught a whiff of it. He scrunched his nose.{/i}"

    isagani "Wait, this is durian, isn’t it?"

    show perla S_sad

    perla "Liang, I told you nobody would like the durian shake. You wouldn’t listen!"

    liang "What? You afraid of a little durian? Thought you could handle the heat, Isagani!"

    show perla S_normal

    narrator "{i}Isagani shook his head, smiling but still eyeing the shake warily.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 155.ogg"
    maja "Apparently, it’s part of Liang’s health plan for all of us."

    liang "Hey, it’s good for you! Maybe not for your taste buds, but it’s packed with nutrients."

    joonho "Don’t pressure him, Liang. Besides, the shake is not really that nutritious."

    show maja S_annoyed

    narrator "{i}Maja giggled, taking a sip of her own durian shake and recoiled.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 156.ogg"
    maja "Come on, it’s part of the experience! Just give it a try!"

    show maja S_smile

    liang "Just take a sip, Isagani!"

    narrator "{i}With an exaggerated sigh, Isagani finally took a tentative sip. The moment it hit his tongue, his expression turned sour. He immediately composed himself.{/i}"

    isagani "I can handle fire, but this... this is something else. T-Thank you for this, though. I appreciate it."

    perla "See, Liang? This is what you get for not listening to me!"

    joonho "Haha. Listen to your sister, Liang."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 157.ogg"
    maja "Yeah. You need to ask the others first before putting in an order. Especially if it’s Durian."

    show liang S_angry

    liang "Look, it’s an acquired taste, okay?"

    show liang S_normal
    show chace SP1_blush

    narrator "{i}Isagani approached me and gave me a warm smile, making my heart skip a beat.{/i}"

    isagani "Chace! I didn’t think you’d be here! I’m so glad! I thought you’d still be busy with your project."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 158.ogg"
    maja "Kuya Chace is officially on vacation!"

    chace "Yeah, it’s finally done. No more coding for a while."

    show maja S_headband
    show chace SP1_normal

    call extra_wave_club_encore from return_extra_wave_club_encore

    liang "Now that you’re free, we should hit the beach! Night swim, anyone?"

    perla "I don’t know... swimming at night sounds kind of risky. Besides, isn’t it bad luck or something?"

    joonho "Yeah, it’s better to stick to the hotel pool. Safer too."

    liang "Come to think of it, I did heard that there will be some live singers performing at this time of night."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 159.ogg"
    maja "Live performers? Ooh! Count me in! Are you with us, Perla?"

    perla "You bet I am!"

    joonho "Alright then. To the pool it is. One last swim before we call it a night."

    isagani "Wait… what about our durian shakes?"

    joonho "Leave them? Throw them away?"

    liang "That’s just wasteful, boss. Tsk."

    chace "How about one last sip? Let’s have a toast with them before we go."

    narrator "{i}We all raised our glasses in agreement, clinking them together in a final toast before making our way back to the hotel. We didn’t finish them, though.{/i}"

    show bg pool_night with dissolve

    stop music fadeout 1.0

    play music xmas_w_friends

    narrator "{i}As we were walking back to the hotel, the soft hum of live music drifted through the air from a small stage set up near the beach path.{/i}"

    narrator "{i}A lone performer is singing a holiday tune. The beach nightlife was still buzzing in the distance, but here, it felt peaceful.{/i}"

    narrator "{i}Liang, always on the lookout for more fun, glanced at the performer.{/i}"

    liang "Hmm… isn’t that the receptionist?"

    perla "Yeah. That’s the guy who brought me towels!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 160.ogg"
    maja "He’s the one who brought me rice!"

    narrator "{i}It was him. There’s no mistaking it. He’s wearing the hotel uniform, topped by a Santa hat. He was singing a lively version of \"Deck the Halls.\"{/i}"

    chace "Yeah, that’s him."

    narrator "{i}Joon-ho chuckled.{/i}"

    joonho "They might be a tad understaffed."

    stop music fadeout 1.0

    recep_juan "Deck the halls with boughs of holly, falala lalala lalala."

    recep_juan "Tis’ the season to be jolly, falala lalala lalala"

    recep_juan "Don we now our gay apparel, falala lalala lalala"

    recep_juan "Join the ancient yuletide carol, falala lalala lalala"

    female_1 "Such magnificent singing! I love it! Bravo!"

    male_1 "Please, continue! Please!"

    male_2 "I can feel the holiday vibes!! Yes!!"

    narrator "{i}We clapped. The audience are clearly enjoying the singing.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 161.ogg"
    maja "Ooh! I didn’t know he had it in him!"

    isagani "Good for him! Didn’t know he had a talent for singing."

    joonho "Well, who knew?"

    recep_juan "Fa la la la la, la la la laaaaaa!!!"

    female_1 "That deserves a handsome tip!"

    male_1 "Encore! Encore!"

    recep_juan "Thank you, our dear guests! Thank you!"

    play music xmas_w_friends

    narrator "{i}Liang glanced over at the stage and nudged Isagani with his elbow.{/i}"

    liang "What do you think? Maybe we should grab some food before swimming. We’ve got all night, right?"

    narrator "{i}I looked around, seeing the street vendors near the hotel serving up fresh skewers, grilled meats, and various snacks. My stomach grumbled just at the sight of it.{/i}"

    chace "Not a bad idea…But swimming sounds pretty good right now too."

    joonho "Or… Maybe some of us get food first while the others go swimming now."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 162.ogg"
    maja "I wouldn’t say no to some barbecue sticks. But I'm also ready for the water!"

    isagani "Joon-ho’s right. A few people should order for the people already in the pool. It won’t take too long anyway."

    narrator "{i}The hotel pool was serene, the water illuminated by soft lights, giving it a calm, inviting glow.{/i}"

    narrator "{i}Maja smiled, tilting her head slightly as she reached into her bag and pulled out her phone.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 163.ogg"
    maja "The pool is soooo beautiful! I need to upload this to my story!"

    narrator "{i}Isagani steps in front of the camera, blocking the view. He poses.{/i}"

    isagani "Make sure to get a good pic of me, alright?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 164.ogg"
    maja "Hahaha! Isagani! Hey! Move over!"

    perla "Wow the pool looks good! I can’t wait to take a dip after we get some food. I’m starving."

    liang "Me too. Don’t worry, guys. I’ll be sure to order some food for all of us."
    
    stop music fadeout 1.0

    play music joonho_theme

    narrator "{i}The pool was absolutely calling my name. It’s been a while since I went swimming. Who should I invite to swim already?{/i}"

    menu:
        "Invite Joon-ho to a cannonball.":
            $joonho_rel+=1

            narrator "{i}I look at Joon-ho, calm and collected, was standing next to me, stretching out his arms as if warming up for a swim.{/i}"

            narrator "{i}I had a feeling he wouldn’t pass up a chance for some playful competition.{/i}"

            chace "Joon-ho! What do you say we kick off the night with a cannonball? You in?"

            narrator "{i}Joon-ho shook his head slightly.{/i}"

            joonho "A cannonball? Maybe later. I’m gonna join Liang to buy some food. You know how picky I am, and last time, Liang didn’t add any spice."

            chace "Oh okay. Take care."

            joonho "Thanks. I’ll make sure that what we buy is enough for all of us."

            narrator "{i}I could tell he wasn’t budging, and for a second, I thought about letting it go. But then a mischievous idea crossed my mind.{/i}"

            chace "Oh, I get it. Maybe you just… don’t know how to do a cannonball."

            narrator "{i}I sighed dramatically and glanced over at Isagani.{/i}"

            chace "Guess I’ll just ask Isagani. He seems more up for it."

            joonho "???"

            narrator "{i}Joon-ho, who had already started walking toward Liang, froze for a moment. His shoulders tensed, and I caught the briefest flicker of surprise in his eyes.{/i}"

            joonho "What did you just say?"

            joonho "You think I don’t know how to do a cannonball?"

            chace "Hey, I just figured. If you’re too busy buying food and all…"

            narrator "{i}Joon-ho narrowed his eyes at me, clearly not one to back down from a challenge. He crossed his arms and smirked.{/i}"

            joonho "Alright, you want to see a cannonball? Fine. But don’t cry when I outdo you."

            narrator "{i}Joon-ho took a few steps back from the edge of the pool. He gave me a smirk before taking a deep breath and leaping into the air.{/i}"

            joonho "CANNONBALL!"

            narrator "{i}The splash that followed was massive, water spraying up in every direction, earning a few impressed whistles from other guests around the pool.{/i}"

            narrator "{i}I took a running start and launched myself off the poolside. Midair, I tucked in my legs, feeling the rush of wind for just a second before crashing into the water.{/i}"

            chace "CANNONBALL!"

            narrator "{i}I could hear the laughter of Maja and Isagani from the sidelines.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 165.ogg"
            maja "Wow! Look at you two!"

            narrator "{i}Without hesitation, Maja jumped in next, her splash not as big as ours. She resurfaced with a playful grin, her wet hair slicked back.{/i}"

            joonho "Cute. But can’t beat ours!"

            isagani "Can’t let you guys have all the fun!"

            narrator "{i}With impressive form, Isagani jumped in, creating another massive splash that sent waves rolling through the pool.{/i}"
                    
            jump common6
        "Invite Isagani to do a cannonball.":
            $isagani_rel+=1

            narrator "{i}I turned to Isagani, who was casually walking beside me.{/i}"

            chace "Hey, Isagani. How about we hit the deep end with a cannonball? Let’s show them how it’s done."

            isagani "A cannonball, huh? Well, you just asked the expert!"

            isagani "I’m game. Let’s make a splash."

            narrator "{i}Maja laughed, clearly amused at the sight of Isagani getting ready to cannonball with me.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 166.ogg"
            maja "You two are gonna flood this whole place, kuya."

            narrator "{i}As we stood at the edge of the pool, Isagani grinned at me. He reached out his hand.{/i}"

            isagani "Let’s hold hands while doing the cannonball."

            narrator "{i}I blinked, feeling my face heat up instantly.{/i}"

            chace "W-What? Hold hands? W-Why?!"

            isagani "Come on, it'll be fun."

            narrator "{i}He insisted, stepping closer, his hand brushing mine. Before I could argue further, he took my hand.{/i}"

            isagani "Ready? Three… two… one…"

            narrator "{i}We both leaped into the air, and I squeezed my eyes shut as we hit the water with a loud splash. As we resurfaced, I heard Maja giggling from the poolside.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 167.ogg"
            maja "I just got wet! Hey!"

            isagani "We've gotta get Joon-ho in on this! C’mon, join us for a cannonball!"

            joonho "Nah, I’m good. I don't want to get wet right now. I’m gonna go join Liang to get some food."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 168.ogg"
            maja "Pleaaaaseee, Joon-ho? Please? We’ll do it together."

            narrator "{i}He sighed heavily, like he was trying to be tough, but the way his lips quirked up betrayed him.{/i}"

            joonho "Fine…"

            narrator "{i}Maja cheered, clapping her hands together.{/i}"

            narrator "{i}As Joon-ho stepped toward the pool, Maja jumped in first, pulling him along with her. They both hit the water with a double splash, sending waves everywhere.{/i}"

            show chace SP1_happy

            narrator "{i}Isagani and I exchanged amused glances before laughing again.{/i}"

            joonho "You’re all crazy."

            chace "Look who’s talking, Joon-ho! Hahaha!"

            show chace SP1_normal
            
            jump common6
        "Invite Maja to do a cannonball.":
            $maja_rel+=1

            chace "Maja, come on! Let’s do a cannonball together!"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 169.ogg"
            maja "Omg really? Wait, hold on."

            narrator "{i}She raised her phone for a quick selfie before any of us got into the water.{/i}"

            narrator "{i}She positioned herself with the pool behind us, flashing a peace sign as she took the selfie.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 170.ogg"
            maja "I needed to take a pic before I get wet, kuya."

            narrator "{i}She slipped her phone back into her waterproof pouch.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 171.ogg"
            maja "Ready! Let’s go, kuya!"

            narrator "{i}Maja simply strolled to the edge of the pool, posed again with a peace sign, and jumped in with a graceful splash.{/i}"

            chace "Wait, what? That’s not a cannonball!"

            narrator "{i}Maja laughed, swimming around like a mermaid, her hair fanning out in the water.{/i}"

            chace "Well, if Maja’s not going to do a cannonball, guess I’m going to have to make up for it."

            narrator "{i}I launched myself into the air and tucked my knees, the classic cannonball pose. I crashed into the water with a huge splash, sending waves rolling across the pool.{/i}"

            chace "Hey, Isagani, Joon-ho, you’ve gotta get in on this! What’s the hold-up?"

            narrator "{i}Joon-ho was standing near the pool’s edge, his arms crossed. He was looking at me and smiling.{/i}"

            joonho "Nah, I’m good. Liang and I are supposed to go grab some food anyway."

            chace "C’mon, please! Just one jump!"

            narrator "{i}Isagani turned to me, smiling mischievously and then leaned in and whispered something to Joon-ho.{/i}"

            narrator "{i}I couldn’t hear what was said, but Joon-ho immediately blushed, his eyes darting toward Maja, who was still floating in the pool, completely oblivious.{/i}"

            narrator "{i}Joon-ho’s face became a bit flustered.{/i}"

            joonho "Is that true, brother?"

            narrator "{i}Isagani winked at him. Joon-ho glanced back at Maja, who was now swimming in long, graceful strokes.{/i}"

            joonho "Alright, fine. But only because you won’t stop nagging."

            narrator "{i}Before Joon-ho could jump in, though, he and Isagani shared a look. Suddenly, both of them flexed their muscles. Maja giggled.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 172.ogg"
            maja "Hahaha! What are the two of you doing? Get in the water already!"

            narrator "{i}And with that, they both took a running start and jumped in at the same time, creating a huge double splash that sent water flying everywhere.{/i}"

            narrator "{i}When they resurfaced, Joon-ho slicked his hair back. Isagani was laughing, clearly enjoying himself.{/i}"

            isagani "Now that’s how you make an entrance!"

            narrator "{i}He grinned at me as he wiped the water from his face.{/i}"
                    
            jump common6
        "Do a cannonball on your own.":
            narrator "{i}As we stood by the pool, everyone seemed focused on food and catching their breath after the walk back. I glanced at the water, the surface glistening under the lights from the hotel. It was so tempting, and I couldn’t resist any longer.{/i}"

            narrator "{i}Without giving anyone a heads-up, I took a step back and sprinted towards the pool’s deep end.{/i}"

            show chace SP1_happy

            chace "I don’t know about you guys, but… CANNONBALL!"

            narrator "{i}I shouted at the top of my lungs, leaping into the air. I tucked my knees up tightly, just like when I was a kid, and launched myself as high as I could.{/i}"

            narrator "{i}Splash! I hit the water with a loud explosion, the pool sending waves rippling in every direction.{/i}"

            liang "Dude! You just went for it, huh? Not even a second thought!"

            perla "Someone’s in the mood to swim."

            show chace SP1_normal

            narrator "{i}Isagani laughed, clapping his hands.{/i}"

            isagani "Damn! Amazing!"

            narrator "{i}Joon-ho shook his head.{/i}"

            joonho "Wow, Chace. That cannonball was… impressive."

            narrator "{i}Maja put her hand on her hip, looking down at me with an amused grin{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 173.ogg"
            maja "Really, kuya? You couldn’t wait for us? Now look at you, soaked all alone."

            show chace SP1_happy

            chace "Come on, you guys! The water's perfect!"

            show chace SP1_normal

            narrator "{i}The three of them took a step back in unison, their eyes locked on the deep end of the pool.{/i}"

            joonho "Ready, guys?"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 174.ogg"
            maja "Ready!!"

            isagani "Let’s make a real wave."

            narrator "{i}I watched in excitement as they jumped all at once, their bodies soaring into the air.{/i}"

            narrator "{i}They hit the water with a synchronized crash, sending another wave of water flying across the pool deck.{/i}"
                    
            jump common6
    
    label common6:
        narrator "{i}Liang and Perla, still dry and standing at the edge of the pool, exchanged glances. Liang sighed dramatically, shaking his head with mock disapproval.{/i}"

        liang "Well, looks like we’re the only responsible ones here."

        perla "Let's go grab that food before they get even hungrier."

        liang "Fine, but I’m getting something extra spicy for Joon-ho."

        narrator "{i}As they left, the four of us stayed in the pool, enjoying the moment. Maja floated lazily beside me, smiling.{/i}"

        hide liang S_normal
        hide perla S_normal
        with dissolve

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 175.ogg"
    maja "You know. I can’t remember the last time I had this much fun."

    joonho "I’ll say. Hey Isagani, let’s race!"

    stop music fadeout 1.0

    play music festive

    narrator "{i}A few minutes passed, and Liang and Perla finally arrived, their hands filled with brown paper bags and plastic containers.{/i}"

    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    with dissolve

    liang "Look what we got! A little something for everyone."

    narrator "{i}He dropped the bags on a poolside table. A little something for everyone.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 07 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 07 
    with dissolve

    liang "We’ve got kwek-kwek, isaw, taho, balut if you’re feeling adventurous, and even some turon for sweet tooth."

    joonho "Balut? Seriously?"

    narrator "{i}Joon-ho raised an eyebrow. Perla chuckled as she placed down more food.{/i}"

    perla "Come on, it’s not that bad. Balut is a Filipino delicacy."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 176.ogg"
    maja "Umm… not every Filipino enjoys balut, Perla. Some of us just don’t like it."

    liang "You’ve had worse, Joon-ho. Remember when you had to eat cockroaches?"

    chace "What? He did? That’s disgusting!"

    joonho "It’s different. Never mind. I’ll just eat another thing."

    narrator "{i}Joon-ho eyed the balut warily before reaching for some kwek-kwek instead.{/i}"

    joonho "Deep-fried eggs, huh? Interesting."

    isagani "I thought you ate all kinds Filipino food before, brother."

    liang "Yeah, but not street food. Joon-ho and I frequently visit remote places. Most of the kainan there don’t serve street foods like these."

    joonho "Also, I honestly prefer meals with rice."

    narrator "{i}He furrowed his brow, taking a bite out of the kwek-kwek. His expression changed to one of pleasant surprise.{/i}"

    joonho "Okay, these are actually really good."

    narrator "{i}Maja was already munching on a piece of turon when she joined in.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 177.ogg"
    maja "This is the real taste of the Philippines. Sweet turon! I was expecting Maja Blanca though."

    stop music fadeout 1.0

    narrator "{i}As we continued tasting and bantering about the various flavors, a hush fell over the area. We looked toward the small stage set up near the pool, where a live singer had just taken his place.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 33 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 33 
    with dissolve
    window show

    chace "Wait, is that… Mr. Keef?"

    narrator "{i}It was Mr. Keef, guitar in hand. Perla’s face lit up with excitement.{/i}"

    perla "Keef! It’s Keef! He finally got a gig!"

    joonho "Won’t you look at that."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 178.ogg"
    maja "OMG! I’m so happy for him!"

    $ renpy.movie_cutscene("videos/Never Christmas without you - Keef.webm")

    narrator "{i}Mr. Keef strummed the final chord, and the small crowd gave an applause.{/i}"

    keef "Thank you, everyone."

    narrator "{i}Mr. Keef gave us a shy smile, nodding in gratitude before stepping off the stage.{/i}"

    play music chace_theme

    narrator "{i}He looked both relieved and proud, and when he joined us at the poolside, Perla immediately threw her arms around him in a congratulatory hug.{/i}"

    perla "That was amazing, Keef! I’m so proud of you!"

    liang "Yeah! Nice singing there!"

    joonho "Not half bad, Keef."

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show keef 
    with dissolve

    keef "Thanks, guys. Really. I didn't think I'd ever perform in front of you all."

    keef "I wasn’t sure anyone would even listen since most people would be too busy drinking."

    hide keef
    show chace SP1_normal at left_1
    show maja S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with dissolve

    show chace SP1_smile

    chace "Are you kidding? That song was beautiful, man. We’re all super proud of you."

    joonho "Yeah, dude. That was a solid performance. You’ve got real talent."

    show chace SP1_normal

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show keef 
    with dissolve

    keef "I’ve been working on some new songs, too. Maybe I’ll get a chance to perform them here next time."

    hide keef
    show chace SP1_normal at left_1
    show maja S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with dissolve

    narrator "{i}Liang leaned forward, a playful grin on his face.{/i}"

    liang "Hey, maybe we should start calling you ‘Keef the Rock Star’ now."

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show keef 
    with dissolve

    keef "I’m just Keef, your friendly neighborhood struggling musician. No rock star here!"

    keef "I was honestly worried about singing my original song. I wasn’t sure if this was the right crowd for it, but I figured I’d give it a shot."

    narrator "{i}Before I could respond, a familiar cheery electronic voice came chiming in.{/i}"

    hide keef
    show bebot normal 
    with dissolve

    bebot "Greetings, guests! Bebot at your service! How are you enjoying the live performance?"

    narrator "{i}It was BeBot, rolling up with a tray of a glass of cold iced tea.{/i}"

    bebot "I see you all need some complimentary refreshments after that emotional performance!"

    hide bebot normal
    show chace SP1_normal at left_1
    show maja S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with dissolve

    liang "Hey, I remember you! You’re that omelette robot!"

    narrator "{i}It turned to me, offering a drink.{/i}"

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show bebot normal 
    with dissolve

    bebot "Yes, I am. Here’s your complimentary drink, sir."

    narrator "{i}It offered a drink to all of us, including Mr. Keef.{/i}"

    hide bebot normal
    show keef 
    with dissolve

    keef "Thank you, Bebot. You’re too kind. I hope my kids see you soon."

    hide keef
    show chace SP1_normal at left_1
    show maja S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with dissolve

    narrator "{i}Joon-ho took a drink from the tray.{/i}"

    joonho "Finally not a durian shake."

    isagani "Bebot, what are you doing here? I thought you were just for breakfast service?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 179.ogg"
    maja "Yeah, isn’t your job to hand out omelettes and coffee in the morning?"

    narrator "{i}Bebot’s screen flashed, its little LED eyes lighting up.{/i}"

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show chace SP1_normal at left
    show bebot normal at right
    with dissolve

    bebot "Management at the resort has optimized my operational range to increase my utility beyond breakfast services."

    bebot "They’ve integrated a multi-phase functionality expansion protocol to maximize guest interaction opportunities throughout various dining experiences."

    bebot "In simpler terms, my duties have been expanded. I now assist across all meal services, including the evening performances, to ensure guest satisfaction."

    narrator "{i}I raised an eyebrow, impressed.{/i}"

    chace "Really? They’re using advanced resource reallocation techniques to improve efficiency, huh?"

    chace "That multi-phase protocol... so you’ve been upgraded to handle more tasks dynamically, like a task manager driven by an artificial intelligence?"

    narrator "{i}Bebot beeped affirmatively.{/i}"

    bebot "Precisely! The resort’s central system now allows for real-time task optimization. I was programmed to adjust my performance metrics based on demand, ensuring seamless integration across various functions."

    chace "I take it that you are also capable of logging guest preferences and adapting future interactions based on those metrics."

    bebot "Affirmative!"

    chace "Amazing…"

    hide bebot normal
    show chace SP1_normal at left_1
    show maja S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with dissolve

    perla "Come again?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 180.ogg"
    maja "I-I didn’t understand half of that… Sorry."

    isagani "What did it say, Chace?"

    chace "Basically, Maja, Bebot is working smarter now. He’s not just handing out omelettes; he’s working round the clock to make sure guests are satisfied."

    liang "So in other words: Bebot’s workload is increased with no increase in pay. Yey!"

    joonho "I gotta hand it to the hotel management, though. They’re really squeezing every bit of service they can out of this bot."

    isagani "If Bebot starts playing the guitar next, I’m out."

    perla "Well, I think it’s cute. Multifunctional and adorable. What more could we ask for?"

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show keef 
    with dissolve

    keef "Hey, maybe Bebot can help me find some more gigs."

    narrator "{i}Perla and Keef laughed.{/i}"

    call extra_poolside_eggnog from return_extra_poolside_eggnog

    hide keef
    show chace SP1_normal at left_1
    show maja S_normal at left_2
    show perla S_normal at Position(xcenter=0.40, yalign=1.0) 
    show liang S_normal at right_1
    show white S_normal at right_2
    show isagani S_normal at right_3
    with dissolve

    joonho "Guys, let’s have a toast!"

    narrator "{i}We all raised our drinks in a toast, some more enthusiastic than others. Liang grimaced as he held his drink up.{/i}"

    joonho "To Keef and his next gig... Cheers!"

    allChara "Cheers!"

    hide chace SP1_normal 
    hide maja S_normal 
    hide perla S_normal 
    hide liang S_normal
    hide white S_normal 
    hide isagani S_normal
    show keef 
    with dissolve

    narrator "{i}Mr. Keef stepped forward, his guitar still in hand.{/i}"

    keef "Alright, everyone! How about I sing another song? This one’s for all of you who’ve supported me tonight!"

    allChara "Yeah!"

    stop music fadeout 1.0

    jump part7

label part7:
    scene bg black with fade

    "December 22, 2023, 11:45 AM (4 Days Until Christmas)"

    narrator "{i}The night before was filled with laughter, music, and lots of late-night fun. After Mr. Keef’s performance, we stayed at the pool much longer than we expected. We danced, ate, drank, and laughed until the early hours, soaking in the holiday atmosphere.{/i}"

    "-PHONE RINGING-"

    show bg hotelRoom_lightsOn with dissolve

    play music sleeping_at_hotelroom

    show chace CP1_normal with dissolve

    narrator "{i}I woke up groggily, yawning as I get up the bed. I glanced at my buzzing phone— Maja was calling me. I look at the top left of my phone. 11:45 AM.{/i}"

    narrator "{i}Great. I skipped breakfast. Again.{/i}"

    show chace CP1_normal at left with move

    show maja C_normal at right with dissolve

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 181.ogg"
    maja "Kuya, you’re awake. Good."

    chace "Just woke up. I *yawn* missed breakfast."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 182.ogg"
    maja "That makes both of us, kuya. I tried contacting Joon-ho and Liang but they won’t answer."

    chace "They’re probably still sleeping. Isagani’s still here counting sheep."

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 183.ogg"
    maja "Hahaha. Classic Gani. B-By the way…"

    show maja C_normal

    narrator "{i}I yawned again. I need some coffee to function better. Ugh.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 184.ogg"
    maja "Umm… Do you have any money on you? I’m kinda… starving."

    chace "Me too. Where do you want to go? It’s on me."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 185.ogg"
    maja "Yey! Thanks, kuya! There’s this place in Boracay everyone’s been talking about."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 186.ogg"
    maja "How about we check out Sunny Side Café? They’ve got all-day breakfast."

    chace "Sounds good. Give me a few minutes, and we’ll head out."

    narrator "{i}I quickly got dressed, making sure not to wake Isagani as I tiptoed out of the room. Maja met me in the lobby and we made our way to the cafe.{/i}"

    show bg sunny_side_cafe with fade
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show maja pink_dress_normal_face

    stop music fadeout 1.0

    narrator "{i}The air was warm, and the island was buzzing with life. As we arrived at Sunny Side Café, I realized it wasn’t that packed—surprising, given the rave reviews.{/i}"

    narrator "{i}They were famous for their chori-burgers and pulled pork eggs benedict, but I had my eye on those pancakes too.{/i}"

    manager "Welcome to the Sunny Side Café!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 187.ogg"
    maja "I’ve heard their Bacon and Mango Grilled Cheese is a must-try. And the Chorizo and Eggs!"

    narrator "{i}I scanned the menu. They all look so delicious.{/i}"

    chace "Hmm… Is it me or that they all look so delicious?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 188.ogg"
    maja "Probably just us, kuya. We’re staaaarviing."

    chace "Let’s order a bunch of stuff and share."

    narrator "{i}Maja wanted the ube pancake, while I’m wanting to try the pulled pork eggs benedict.{/i}"

    narrator "{i}I motioned for the waiter for him to take our order. The waiter smiled, noticing us.{/i}"

    narrator "{i}As he approached our table, his eyes widened with recognition.{/i}"

    show noel alternate_outfit_new_outfit_jeans at center with dissolve
    show noel alternate_outfit_new_outfit_jeans_thinking
    noel "Maja?"

    show noel alternate_outfit_new_outfit_jeans
    narrator "{i}A warm smile spread across his face. He had short black hair, a lean build, and wore a name tag that read Noel.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 33_2 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 33_2
    with dissolve
    window show

    play music maja_theme

    show maja pink_dress_normal_face
    narrator "{i}A fitting name for the season, I thought. Maja's eyes lit up too.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 189.ogg"
    maja "Noel! Oh my God, it's been so long!"

    narrator "{i}Noel chuckled.{/i}"

    noel "I never thought I'd see you here! It's been a year already!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 190.ogg"
    maja "Small world! I didn’t know you work here!"

    show maja pink_dress_normal_face
    noel "I’ve been working here since last year! You know, I run into Isagani from time to time. He would always come by here when he has the time."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 191.ogg"
    maja "Oh yeah! I saw it on your post! You still play basketball, right?"

    noel "Yep. My wife tells me that it’s a form of stress relief. Isagani and I would play with the guys back at the orphanage."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 192.ogg"
    maja "Ooh that’s wonderful! How’s Jethro? Do you still keep in contact with him?"

    noel "Yep! We actually had a basketball game just yesterday! What about Nancy? Do you still keep in touch with her?"

    narrator "{i}I watched as they chatted with such familiarity. Noel seemed genuinely pleased to see her. I’m happy Maja kept some friends aside from Isagani since her time at the orphanage.{/i}"

    noel "How’s everything been? You look gorgeous as always."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 193.ogg"
    maja "You look handsome! Oh, by the way…"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 194.ogg"
    maja "This is Chace, my brother."

    narrator "{i}Noel’s eyes brightened.{/i}"

    noel "No… No way. So you’re the brother she’s always talked about! Finally! It's so great to meet you!"

    chace "N-Nice to meet you, Noel."

    noel "Nice to meet you. I’m Noel. Maja and I were close friends during our time at the orphanage."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 195.ogg"
    maja "Yeah. When I was adopted by my father Emmanuel, we still kept in contact. He would still like my posts up to this day!"

    noel "It’s amazing that you're both reunited. Praise the Lord. Family is everything."

    narrator "{i}I couldn’t help but smile, moved by his words.{/i}"

    chace "Thanks, Noel. I didn’t realize you and Maja went that far back. I’m happy she has friends like you and Isagani."

    noel "I’m just very happy she’s doing well."

    narrator "{i}He looks at her, smiling.{/i}"

    noel "I always knew you had this strength in you. The Lord has been good to us, hasn’t He?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 196.ogg"
    maja "Yes, he has."

    narrator "{i}As Noel took our orders, Maja quickly sneaked in a quick selfie.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 197.ogg"
    maja "Just for our post! I’ll be tagging you, okay?"

    noel "Haha of course!"

    narrator "{i}It felt comforting to see Maja connect with someone from her past. It feels me with relief. She’s doing very well.{/i}"

    hide noel with dissolve
    
    narrator "{i}As he walked away, I turned to Maja.{/i}"

    chace "You two were close, huh?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 198.ogg"
    maja "Yeah. All of us at the orphanage went through a lot together. It's nice to see he's still the same, full of faith."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 199.ogg"
    maja "He reminds me of… Father Alon."

    narrator "{i}I nodded, trying to keep my expression neutral. Now’s the time to dig for more info.{/i}"

    chace "Father Alon? Who’s that?"

    narrator "{i}Maja let out a sigh, her gaze lowering to the table.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 200.ogg"
    maja "He’s the priest who took care of me after…"

    narrator "{i}She swallowed, her fingers fidgeting with the edge of the napkin.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 201.ogg"
    maja "After you guys left me here in the Philippines. When our parents… when they took you back to the States and left me behind."

    narrator "{i}I felt a pang in my chest, but I stayed quiet, letting her speak.{/i}"

    narrator "{i}I’m sorry, Maja.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 202.ogg"
    maja "He was the one who gave me shelter, who taught me how to survive when I didn’t know what to do. He raised me. Looked after me. Gani too, for a while. Until I got adopted."

    chace "You… look troubled. You ever talk to him?"

    narrator "{i}Maja shook her head, biting her lip. Her voice dropped.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 203.ogg"
    maja "No... I didn’t. Not after I left the orphanage. I might not talk to him anymore."

    chace "Do you… do you hate him?"

    narrator "{i}Her eyes snapped up to meet mine, wide and startled.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 204.ogg"
    maja "What? No!!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 205.ogg"
    maja "I absolutely don’t hate him. It's just... He knows something. Something important."

    chace "What does he know?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 206.ogg"
    maja "I don't know exactly. But it’s something about our family. About why we were separated."

    chace "Do you think you’ll ever ask him?"

    show maja pink_dress_normal_face
    narrator "{i}She shrugged, her shoulders tense.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 207.ogg"
    maja "I did… He never answered me. I remember asking him before."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 208.ogg"
    maja "Even if I cried, but he would never answer."

    narrator "{i}The weight of her words hung between us. There was silence. The only sound was the warm relaxing music that the café’ plays.{/i}"

    show maja pink_dress_normal_face
    stop music fadeout 1.0

    play music chilling

    show noel alternate_outfit_new_outfit_jeans at center with dissolve
    narrator "{i}As Noel returned with our food, Maja's entire demeanor shifted. Her melancholy melted away, replaced by a cheerful smile as she greeted him warmly.{/i}"

    narrator "{i}Noel set down the plates, and I couldn’t help but be impressed by the plating.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 09 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 09 
    with dissolve

    narrator "{i}The scrambled eggs were fluffy and golden, accompanied by thick slices of crispy bacon. The garlic rice was cooked to perfection, topped with a sunny side up egg.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 08 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 08 
    with dissolve

    narrator "{i}On the side, we had slices of fresh mango and a stack of pancakes drizzled with maple syrup, crowned with a dusting of powdered sugar.{/i}"

    noel "Oh, by the way, Maja. Tomorrow, there’s going to be a Christmas outreach event for the kids. It’s a big thing every year."

    noel "Lots of families and volunteers come to give gifts and have some fun with the kids. You should join us!"

    narrator "{i}Maja tilted her head, curious.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 209.ogg"
    maja "What kind of event is it?"

    noel "Well, it’s more of a gift giving and a feeding program. The kids will be fed a meal and some drinks, and be given some gifts."

    noel "This year, we’re doing something special. We’re having anime cosplayers come and put on a show. It's going to be amazing!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 210.ogg"
    maja "Ooh!! Anime!! Which anime are they going to cosplay?"

    narrator "{i}Noel shrugged nonchalantly.{/i}"

    noel "Eh. They’ll be cosplaying a small unknown anime game called Dragon’s Heart. I was hoping they’d cosplay something more well-known though."

    narrator "{i}Maja’s eyes widened at the mention of Dragon’s Heart.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 211.ogg"
    maja "NO WAY! DRAGON’S HEART!! OMG! OMG! OMG!"

    narrator "{i}Her voice jumped a few octaves, and she nearly knocked over her water glass in her excitement.{/i}"

    chace "Eh. Really? Why Dragon’s Heart? Can’t they pick something more popular like Berse-"

    narrator "{i}Maja whipped her head towards me, her jaw practically on the floor.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 212.ogg"
    maja "Kuya! Dragon’s Heart is a game! I have posters of it at my house!"

    narrator "{i}Noel, however, was clearly less enthused.{/i}"

    noel "Well… I just hope the children like it. That’s all that matters. Hahaha!"

    noel "Anyway, please enjoy your meals."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 213.ogg"
    maja "Aww… It was so lovely to see you again, Noel."

    noel "Same here. I wish we could have had more time to talk. But, I can’t stay too long at a table unless they order me like, food or something."

    noel "If you need anything, I’ll be over there. I’ll be happy to assist you."

    hide noel with dissolve

    narrator "{i}As soon as he stepped away, Maja’s mood dimmed again. I glanced at her, noticing the way she watched Noel return to his work.{/i}"

    menu:
        "Mind my own business. Just dig in my food!":
            narrator "{i}I focused on my food, cutting into my breakfast. The crispy bacon was to DIE for. The scrambled eggs were creamy and delicious.{/i}"

            narrator "{i}Soooo damn delicious!{/i}"

            narrator "{i}Maja poked at her ube pancakes quietly, her usual chatter absent. I glanced up occasionally, noticing how her gaze kept drifting toward Noel, watching as he moved from table to table.{/i}"

            narrator "{i}I focused on my meal, trying to keep the mood as light as possible.{/i}"

            chace "This is pretty good, huh?"

            show maja pink_dress_normal_face
            narrator "{i}She nodded and smiled.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 214.ogg"
            maja "Yeah, it’s good, kuya. Thank you so much for bringing me here. I appreciate it."

            narrator "{i}Maja and I continued to talk about the food. No wonder this place is so popular.{/i}"

            show maja pink_dress_normal_face
            show maja pink_dress_normal_face
            narrator "{i}By the time we finished our meal, Maja stood up and looked around for Noel. She looked sad.{/i}"

            manager "Oh? You looking for Noel? He’s not here. He took his lunch break. Kid was hungry."

            show maja pink_dress_normal_face
            chace "Oh. So he hasn’t eaten yet?"

            manager "Yeah but don’t worry. There’s a lot of canteens here that sell cheap food. He’ll be fine."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 215.ogg"
            maja "That’s too bad. Thank you, sir."

            manager "Any time! Come back again soon!"

            jump common7
        "Order more food and invite Noel to eat with you.":
            $maja_rel+=1
            $noel_rel+=1

            stop music fadeout 1.0

            play music stanislaw_manansala

            narrator "{i}As Noel turned to leave, I called out to him.{/i}"

            chace "Hey, Noel! Why don’t you join us? Let me order something else for you."

            narrator "{i}Maja’s face brightened instantly, looking at me.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 216.ogg"
            maja "Kuya, are you sure?"

            chace "Yeah, that would be nice! You can take a break, right?"

            narrator "{i}Noel hesitated for a moment, glancing around the café. Three other customers aside from us are there.{/i}"

            show noel alternate_outfit_new_outfit_jeans at center with dissolve
            noel "I don't know if I can... I'm still on duty. I guess I could if the manager doesn’t mind."

            narrator "{i}I raised a hand to call over the manager, explaining our request.{/i}"

            chace "We'd like to order more food and have Noel join us, if that's okay."

            narrator "{i}The manager considered it for a moment before nodding.{/i}"

            manager "As long as you're ordering more, I suppose it's fine."

            narrator "{i}I ordered another serving of my order, plus the Beef Tapa from the Sunny Side Café’s special for Noel. He yells the order to the manager, who happily jots it down.{/i}"

            manager "Got it! Will be there in a few minutes."

            noel "It’s one of our signature dishes. It’s also my favorite."

            narrator "{i}A few moments later, Noel returned with a second helping of food for us and a plate for himself.{/i}"

            narrator "{i}He beamed, pulling up a chair next to Maja. She seemed to brighten instantly, her eyes sparkling with gratitude.{/i}"

            noel "Thanks for inviting me."

            chace "No problem. Anything to help out Maja’s old friends."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 217.ogg"
            maja "Ooh Noel! So tell me more! Do you remember the time when you, me and Maloi were-"

            show maja pink_dress_normal_face
            narrator "{i}Maja and Noel began reminiscing about their time at the orphanage experiences, sharing stories that made them both laugh and occasionally tear up.{/i}"

            show noel alternate_outfit_new_outfit_jeans_talking
            noel "Remember when Father Alon made Isagani lead the prayer right before the anime we were always watching?"

            chace "Isagani?"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 218.ogg"
            maja "Yeah! I remember that! Hahaha. Gani was praying so quick!"

            noel "Our Father who art in heaven holy be your name, your kingdom come *fast*"

            show noel alternate_outfit_new_outfit_jeans
            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 219.ogg"
            maja "Hahahaha! Like that! Like that! OMG! Hahaha!"

            noel "Hahaha! Oh man."

            show maja pink_dress_normal_face
            narrator "{i}I chuckled. I feel like I learned something new about Isagani right about now.{/i}"

            narrator "{i}They also began talking about their time after the orphanage, Maja’s online blunder, Noel’s basketball games, etc.{/i}"

            noel "So our team lost three consecutive matches. It’s a bit of a shame, though."

            narrator "{i}We all dug in the food, enjoying the meal and each other's company.{/i}"

            noel "Thanks again for inviting me to join you guys. It’s been really nice catching up."

            show maja pink_dress_normal_face
            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 220.ogg"
            maja "Thank you, Noel. I’m soooo happy to see you again!"

            narrator "{i}Maja and Noel hugged each other tightly.{/i}"

            show maja pink_dress_normal_face
            noel "So will I see you at the Christmas outreach tomorrow?"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 221.ogg"
            maja "Definitely. I’ll see you tomorrow"

            narrator "{i}We said our goodbyes, and Noel waved as we headed toward the exit.{/i}"

            noel "See you tomorrow, Maja! And Chace, it was great meeting you. Take care!"
            
            hide noel with dissolve

            chace "Thanks, Noel! See you around!"

            jump common7

    label common7:
        stop music fadeout 1.0

        show bg beach_parasol with dissolve

        narrator "{i}Just as we were about to head back to the hotel, my phone buzzed.{/i}"

        "-PHONE RING-"

        narrator "{i}It was Joon-ho.{/i}"

    joonho "Hey, Chace. Where are you and Maja?"

    chace "Umm… We just finished eating. Aw man, I forgot to buy you some food. Do you want us to get you some?"

    joonho "Don’t worry. We’re about to head out"

    narrator "{i}I raised a brow, exchanging a glance with Maja.{/i}"

    chace "Head out? For what?"

    joonho "We’re going island hopping. Isagani’s getting the boat ready. We’re waiting for you two. Don't keep us waiting."

    narrator "{i}Maja’s eyes lit up when she heard. She jumped up with glee.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 222.ogg"
    maja "Island hopping? Yes!"

    joonho "We’re directly at the beach in front of the hotel. Just get here soon."

    narrator "{i}He hung up. I turned to Maja.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 223.ogg"
    maja "We need to change into our swimsuits now."

    narrator "{i}We rushed back to the hotel, quickly slipping into our beach attire. Maja was still beaming with excitement, and I couldn’t help but smile at her energy.{/i}"

    show chace SP1_normal at left
    show maja S_headband at midleft 
    with dissolve

    narrator "{i}When we arrived, we saw Liang at the beach, looking at Isagani’s boat bobbing gently on the clear turquoise water{/i}"

    narrator "{i}Isagani stood on at the boat, adjusting the plank, ropes and securing everything for the ride.{/i}"

    show isagani S_normal at center with dissolve

    isagani "There you are, guys! Hello! Are you guys ready?"

    narrator "{i}Before I could answer, Joon-ho appeared from behind Isagani, his arms crossed over his chest{/i}"

    show white S_normal at midright with dissolve

    joonho "Took you long enough. Let’s not waste more time."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 224.ogg"
    maja "We’re here now, aren’t we?"

    narrator "{i}She nudged me, then gave Isagani a thumbs-up. Liang laughed as he got on the boat.{/i}"

    show liang S_normal at right with dissolve

    liang "Let’s get going!"

    show bg boat_morning with fade

    narrator "{i}We climbed aboard, the boat rocking slightly beneath our feet. Maja went straight to the bow, leaning over the edge to feel the breeze as Isagani started the engine.{/i}"

    narrator "{i}Joon-ho stood near the helm, keeping his eyes on the horizon.{/i}"

    show chace SP1_happy

    chace "Finally! We’re going island hopping!"

    liang "All of us are ready, Isagani!"

    show chace SP1_normal

    chace "Wait. Where’s Perla?"

    liang "Oh? She’s working. She already missed three days hanging out with us, so she’s gotta make up for it."

    chace "Guess that’s fair. I forgot what it’s like to have regular work shifts."

    narrator "{i}Liang said, leaning back casually. He smiled at me, his white lean body covered in sunscreen.{/i}"

    liang "Want some sunscreen?"

    narrator "{i}I couldn’t help but chuckle.{/i}"

    narrator "{i}Isagani mentioned me to come sit next to him.{/i}"

    isagani "Good thing your boss Derek’s finally taking a break too. You finally have a real chance to unwind."

    narrator "{i}I took a deep breath, inhaling the sea breeze as the boat continued on its course.{/i}"

    chace "After finishing the Jenkins-Harper program, I feel like I missed half of Christmas already."

    narrator "{i}Isagani laughed softly.{/i}"

    chace "Speaking of enjoying things, where island are we headed to, Isagani?"

    isagani "We’re making our first stop at Crystal Cove Island. It’s one of my favorite spots."

    chace "Huh? Why’s that?"

    isagani "Well, it’s great for cave exploring, chilling by the beach, snorkeling. Besides, it’s not too crowded this time of year."

    joonho "Perfect place to clear your mind after all that coding."

    chace "Yeah, I need that. Plus, it sounds like Maja’s gonna love it."

    liang "Really, Chace? All that partying yesterday and it still wasn’t enough?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 225.ogg"
    maja "Oh Liang. Kuya more than deserves it!"

    isagani "Just wait till we get there. It’s gonna be worth it."

    show bg crystal_cove_beach with dissolve

    play music oh_crystal

    narrator "{i}As we arrived at Crystal Cove Island, I was immediately stunned by the beauty of the place.{/i}"

    narrator "{i}The soft white sand stretched along the shore, meeting the crystal-clear turquoise water that shimmered under the bright sun. Some people were already swimming in the water.{/i}"

    narrator "{i}Jagged rocks surrounded the coves, where the waves gently lapped against the shore.{/i}"

    narrator "{i}Palm trees swayed gently in the breeze. The breeze hit me. I breathed out, taking it all in.{/i}"

    show chace SP1_smile

    chace "Wow… This place is something else."

    isagani "Right? Told you it’s worth waking up for!"

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 226.ogg"
    maja "Ahhh! This place looks amazing! I need to take a lot of pictures!"

    show liang S_happy

    narrator "{i}Liang stretched his arms.{/i}"

    liang "Man! I could get used to this. Brother, you were right! I feel like I’ve walked straight into a postcard."

    chace "Or a desktop wallpaper…"

    narrator "{i}He playfully slapped Isagani on the back. Isagani chuckled and rubbed his back.{/i}"

    isagani "This is actually a tourist spot, so I always come here. Normally during summer, this place gets a lot of visitors."

    narrator "{i}He smiled modestly, adjusting the boat's anchor.{/i}"

    show liang S_normal

    isagani "The tourists would often ask me to take pictures of them."

    show maja S_annoyed

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 227.ogg"
    maja "Really? Hmph. How rude of them. I would never do that."

    show maja S_smile

    narrator "{i}She said as she took an aesthetically pleasing picture of the island followed by a selfie including myself.{/i}"

    narrator "{i}Yes you would, Maja. Yes you would.{/i}"

    joonho "It’s peaceful. Reminds me of the calm before a storm."

    narrator "{i}Maja, already eager to explore, started bouncing on her toes.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 228.ogg"
    maja "I’m so excited! Come on, let’s go check out the caves!"

    chace "Hold your horses, Maja. Let’s take a moment to soak it all in."

    narrator "{i}I jumped immediately out of the boat and into the shore. My toes could feel the cold, refreshing water of the beach. The others followed.{/i}"

    liang "Man, that’s cold! So… where to, Isagani?"

    narrator "{i}Isagani grinned widely as he jumped out of the boat.{/i}"

    isagani "I hope you guys love flowers and a wonderful view!"

    show maja S_blush

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 229.ogg"
    maja "Kuya! Omg! Flowers! We better take lots of selfies! You too, Joon-ho!"

    narrator "{i}Maja giggled and hugged mine and Joon-ho’s arm. Joon-ho shrugs.{/i}"

    joonho "I’m not interested…"

    liang "Onward march!"

    show chace SP1_normal
    show maja S_headband

    show bg crystal_cove_nipahuts with dissolve

    narrator "{i}We walked deeper into the Crystal Cove Resort, the vibrant colors of tropical flowers surrounding us. The clear blue sky stretched endlessly overhead, with the sun illuminating the sparkling sea.{/i}"

    narrator "{i}We approached a serene spot near the edge of a cliff where there was a breathtaking view of the ocean. The waves crashed gently against the rocks, and the sun cast a shimmering path across the water.{/i}"

    narrator "{i}The view was perfect. Spectacular.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 230.ogg"
    maja "Wow! Amazing! I love it so much!"

    joonho "It’s… beautiful."

    stop music fadeout 1.0

    play music festive

    narrator "{i}As we got closer, we could see that it was a man in a tank top and shorts, showing off a very muscular build. He was standing under a gazebo overlooking the beach. Isagani squinted his eyes.{/i}"

    narrator "{i}Isagani’s face lit up. Without hesitation, he ran up to him.{/i}"

    isagani "Father Alon!!"

    narrator "{i}Fr. Alon turned, a broad smile spreading across his face as he recognized Isagani, pulling him into a bear hug.{/i}"

    show chace SP1_normal at left_1
    show maja S_headband at left_2
    show isagani S_normal at left_3
    show white S_normal at right_1
    show liang S_normal at right_2
    with move

    show alon ST_normal at right_3 with dissolve

    alon "Isagani, my boy!"

    narrator "{i}Maja stood a little behind me, her expression torn as she took in the sight of Father Alon. Her eyes widened in surprise, her mouth half open. She looked at me.{/i}"

    narrator "{i}I nudged her gently.{/i}"

    chace "Go on. You should talk to him."

    narrator "{i}Maja hesitated for a moment longer but then smiled, gathering her courage. She walked over to Father Alon, her steps tentative.{/i}"

    narrator "{i}A hesitant smile broke across her face as she approached him.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 231.ogg"
    maja "Hello Father Alon. It’s been a while."

    narrator "{i}Father Alon turned to her, his face confused for a second as he took her in. It was clear he didn’t recognize her at first. He furrowed his brow.{/i}"

    alon "I’m sorry. Have we met before?"

    narrator "{i}Maja swallowed hard, a small smile tugging at her lips.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 233.ogg"
    maja "It’s me, Father. You used to know me as Mateo."

    narrator "{i}A moment passed where the recognition washed over Father Alon’s face. His eyes widened, and his expression softened immediately.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 234.ogg"
    maja "You can call me Maja…"

    alon "Wait… Is that?"

    alon "God above… It’s really you."

    narrator "{i}He reached out and pulled her into a tight embrace, holding her close.{/i}"

    alon "I almost didn’t recognize you! Look at you now…"

    narrator "{i}Maja hugged him back, closing her eyes and smiling.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 235.ogg"
    maja "Yes, it’s me. It’s really been a while."

    alon "I haven’t seen you ever since you were adopted."

    narrator "{i}Liang, standing off to the side, looked between all of us and scratched his head in confusion.{/i}"

    liang "Wait, wait, wait. Why do you all keep calling him Father? If you don’t mind me asking. Is it because he raised you?"

    alon "No, no. It’s nothing like that. I’m a priest. I’m part of the Carmelite Missionaries."

    alon " I’ve been working with the orphanage for many years now, helping to provide a home and education for children in need."

    alon "I usually wear my robes at the church but robes and the beach don’t jive well together. If you know what I mean."

    narrator "{i}Joon-ho stepped forward and offered a respectful nod.{/i}"

    joonho "It’s an honor to meet you, Father."

    narrator "{i}Father Alon returned the nod.{/i}"

    alon "Ah, I’ve heard quite a bit about the two of you from Isagani."

    alon "You’re the daredevil streamer, aren’t you? The one who sailed through storms just to make it to Boracay?"

    narrator "{i}He glanced at Liang.{/i}"

    alon "And you must be his companion. It’s a pleasure."

    liang "Cameraman and co-star, to be frank. A pleasure too, Father."

    narrator "{i}Then his gaze shifted to me, his expression curious as if trying to place my face.{/i}"

    stop music fadeout 1.0

    alon "And you, young man? Do I know you? You look… familiar."

    narrator "{i}I swallowed, feeling a bit of nervousness. Keep your voice steady, Chace.{/i}"

    chace "I’m Chace. Chace McShane."

    narrator "{i}Father Alon’s eyes widened, and his smile disappeared. He glanced over at Maja, then back at me.{/i}"

    alon "McShane... You’re Belen McShane’s son?"

    narrator "{i}His reaction caught me off guard. I didn’t expect him to know my mother, but there was recognition in his eyes, a deep connection that ran beyond simple acquaintanceship.{/i}"

    chace "Yeah... Belen was my mom."

    narrator "{i}Father Alon’s eyes shifted between Maja and me. By the time he opened his mouth, a group of people, several in beachwear and sunglasses, approached, their laughter filling the air.{/i}"

    woman_2 "This view is like totally to die for! Wow!"

    man_extra_2 "Woah! Totally Maganda, bro!"

    man_extra_1 "Yeah! We should take totally pictures here, pare!"

    narrator "{i}Father Alon glanced over his shoulder, then turned back to us with an apologetic smile.{/i}"

    alon "Hrmph. I’d love to talk to you both more, but I have some guests to attend to."

    isagani "Why so many people? What’s going on, Father?"

    narrator "{i}Father Alon clasped his hands together and sighed, half-smiling.{/i}"

    play music stanislaw_manansala

    alon "Some of the visitors are donors. They’ve made financial contributions to the charity event we’re hosting tomorrow, and as a thank-you, they’re treating me to this outing today."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 236.ogg"
    maja "Oh that makes sense, Father…"

    narrator "{i}I furrowed my brow, confused.{/i}"

    chace "So as a thank-you for their contributions, they get the chance to treat you to this trip?"

    alon "Matthew 10:41-42, my child."

    show chace SP2_normal

    narrator "{i}I scratched the back of my head.{/i}"

    chace "Huh?"

    isagani "Um… Does anyone have a Bible? Maja, do you have a Bible app?"

    show maja S_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 237.ogg"
    maja "I have an app here… Wait… Oh sorry. I deleted it to make space for my app version of Dragon’s Heart and InstaGlam."

    liang "Why on earth, Brother Isagani, do you suppose that anyone would bring a large Bible in the middle of an island?"

    joonho "The prophet’s reward."

    chace "Huh?"

    joonho "The one who receives a prophet because he is a prophet will receive a prophet's reward."

    joonho "And the one who receives a righteous person because he is a righteous person will receive a righteous person's reward."

    joonho "And whoever gives one of these little ones even a cup of cold water because he is a disciple, truly, I say to you, he will by no means lose his reward."

    show chace SP1_normal
    show maja S_headband

    alon "Hoho! Outstanding! I’m pleased that one of you is keeping the Holy Scriptures close to their heart."

    joonho "Always, Father. It sustains me, just like daily bread."

    woman_1 "Oh is that Father Alon?"

    man_extra_2 "That’s him! Hello Father Alon! Can we go swimming now?"

    man_extra_1 "Father, let’s go!"

    narrator "{i}Father Alon clasped his hands together and sighed, half-smiling.{/i}"

    alon "Don’t worry. We’ll talk later. I presume you’ll be spending the holidays here in Boracay, correct?"

    chace "Yes. Isagani is staying at the hotel with us."

    alon "Perfect. Let’s talk soon. Isagani, see you later, my boy."

    narrator "{i}As the visitors came closer, Father Alon excused himself, giving us a parting nod before heading off to greet the group.{/i}"

    hide alon ST_normal with dissolve

    show chace SP1_normal at left
    show maja S_headband at midleft 
    show isagani S_normal at center 
    show white S_normal at midright 
    show liang S_normal at right 
    with move

    woman_1 "OMG that’s him! That’s the White Daredevil! We love you!"

    woman_2 "Girl, his name is the White Devil, not the Daredevil. Tsk bandwagon…"

    man_extra_2 "Sir, I’m a big fan of your work! Can I take a picture?"

    joonho "Sure. Go for it."

    man_extra_1 "Liang! You’re so funny! I love you!"

    liang "Thank you thank you. You’re all too kind."

    narrator "{i}Their phones were out in a flash. Joon-ho was just doing a half smile, while Liang flashed exaggerated grins and peace signs.{/i}"

    narrator "{i}I turned to Maja, catching her gaze. Her brow furrowed slightly, her lips pressing into a thoughtful line.{/i}"

    chace "Do you think he... knows something more about mom and dad?"

    narrator "{i}Maja hesitated, glancing over at the gathering crowd.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 238.ogg"
    maja "I-I know he does, kuya. I’m sure of it. What should we do though?"

    chace "We’ll wait for him. Don’t worry, Maja."

    man_extra_1 "Thank you! Aw man, my sons love you! They got so jealous when they saw your stream!"

    woman_2 "Thank you Joony!!! Ahhh my fangirl heart. I love your streams!"

    man_extra_2 "I’m one happy fanboy! Ahhh!"

    liang "Thank you, my fans! We appreciate your support! Please stay tuned!"

    narrator "{i}Joon-ho just stayed quiet and continued to give a half-smile. As the group dispersed after their selfies, Liang turned us with an idea.{/i}"

    liang "Hey, I heard there’s cliff diving here at Crystal Cove. You up for it?"

    joonho "Cliff diving, huh? Sounds like my kind of challenge. What about you, Chace? You in?"

    narrator "{i}They all looked at me expectantly, but I shook my head, offering a small smile.{/i}"

    chace "I-I’ll pass. I don’t think I can do anything that extreme."

    joonho "What about you, bro? Wanna come?"

    isagani "You guys go ahead. I’ll catch up later, bro. Sound good?"

    joonho "No worries, bro. What about you, Ma-"

    narrator "{i}Maja perked up, already hopping from one foot to the other.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 239.ogg"
    maja "I want to try it too! I haven’t done anything like that in forever!"

    hide maja S_normal
    hide liang S_normal
    hide white S_normal
    with dissolve

    show chace SP1_normal at left
    show isagani S_normal at right
    with move

    narrator "{i}As Maja and the others headed off toward the cliff diving area, Isagani leaned in closer to me.{/i}"

    isagani "If you’re not up for diving, I know a spot here I’m certain you’ll like."

    narrator "{i}Curious, I nodded, and we made our way across the cove.{/i}" 

    stop music fadeout 1.0

    show bg crystal_cove_lagoon with dissolve

    show chace SP1_smile

    chace "Woah… It’s beautiful."

    narrator "{i}The view took my breath away. We arrived at a hidden spot nestled between two towering rock formations—an almost secret lagoon.{/i}"

    narrator "{i}The water was crystal clear, shimmering in shades of blue and green, and the sunlight reflected off the calm surface{/i}"

    narrator "{i}The air smelled fresh and salty, with the distant sound of waves crashing gently against the rocks.{/i}"

    play music chace_determination

    isagani "This place… has always been where I go to think. It’s peaceful. You can just... think."

    isagani "A place to breathe, to remember, and to let go, even if only for a little while."

    show chace SP1_normal

    narrator "{i}I stood there, staring down at the serene waters of the hidden lagoon, the weight of my thoughts heavier than ever. Isagani’s eyes remained lingered on me.{/i}"

    isagani "Is something wrong, Chace?"

    narrator "{i}I sighed and sat beside him, letting the sound of the waves soothe me for a moment before I spoke.{/i}"

    show chace SP1_sad

    chace "I don’t even know if I want to know why Mom and Dad left Maja here in the Philippines."

    chace "I mean, at first I want to know. But now…"

    narrator "{i}He didn’t interrupt or rush me to continue. He just listened. Just like last time. When I told him about my parents and how they passed away.{/i}"

    chace "I… Maja’s the only family I have left. I’m spending time with her right now but I feel like the truth... whatever it is... might hurt her."

    chace "And I don’t want that. I want to protect her from that pain. I don’t want her to ever feel like she wasn’t wanted."

    narrator "{i}My chest tightened as I said it out loud, the fear of what the truth might do to her—what it might do to us. Just say it, Chace.{/i}"

    chace "I don’t want to lose her again…"

    narrator "{i}Isagani shifted closer, his leg brushing against mine. He looked into my eyes.{/i}"

    show chace SP1_normal

    isagani "I understand. But protecting her from the truth… it’s not always the same as protecting her. She’s strong, Chace. Ever since we’ve been together at the orphanage. I know she’s strong."

    narrator "{i}I looked at him, my heart pounding in my chest. There was something about the way he was looking at me. I couldn’t help but blush.{/i}"

    chace "But… What if it changes everything? What if it changes how she sees me, how she sees mom and dad?"

    narrator "{i}Isagani reached out and gently placed his hand over mine, his touch warm and reassuring.{/i}"

    isagani "Whatever it is, you and Maja have been through so much already. And you’ve still got each other. All you can do is let go. Whatever happens, happens."

    narrator "{i}He gave my hand a soft squeeze, his thumb brushing lightly over my skin.{/i}"

    isagani "And you’re not in this alone, okay?"

    show chace SP1_blush

    narrator "{i}My heart fluttered at his words, and I felt a blush creeping into my cheeks. His presence, his warmth—it was overwhelming… in the best way of course.{/i}"

    narrator "{i}The lagoon was beautiful. The color of the water was soothing.{/i}"

    show chace SP1_normal

    narrator "{i}Also, I can hear the waves from the ocean… All white noise. The waves crashing.{/i}"

    narrator "{i}I hadn’t realized how much I needed this moment, how much I needed him right now.{/i}"

    isagani "You don’t always have to be the strong one, Chace. It’s okay to lean on someone, to let someone else carry the weight with you."

    narrator "{i}I felt a deep, familiar ache. It hit me. Dead center.{/i}"

    chace "T-Thank you, Isagani. You don’t know how much I needed to hear that."

    chace "Ever since Mom and Dad died, I had been alone at the States—no family to lean on. I only had myself to rely on."

    chace "I would always look at the only family photo I had and stare at them. Then, back to the grind."

    narrator "{i}Mom… Dad… Maja… they felt like memories. Distant memories of a life that I wasn’t sure I belonged to anymore.{/i}"

    show chace SP1_smile

    narrator "{i}I looked over at Isagani, smiling. There was something about him, something so steady and grounded, that made me feel safe.{/i}"

    isagani "In the small span of time that we’ve been together, I see that you’re always so strong. But that doesn’t mean you have to do it all on your own now."

    narrator "{i}I turned my gaze back to the water, watching the small waves bob left and right.{/i}"

    show chace SP1_sad

    chace "I just… I don’t want Maja to get hurt. She’s been through so much already, and I don’t know if I’m strong enough to handle the truth. For her sake."

    isagani "You don’t have to protect her from everything, Chace. Sometimes, the strongest thing you can do is be there with her, even when it’s hard."

    isagani "Especially now, since it’s Christmas."

    show chace SP1_smile

    narrator "{i}He chuckled, and then held my hand tigher. He looked me in the eyes and smiled.{/i}"

    narrator "{i}For the first time in what felt like forever, I allowed myself to relax, to lean into the warmth of Isagani’s words and presence. I wasn’t alone.{/i}"

    narrator "{i}We sat in the quiet of the lagoon for a period of time.{/i}"

    stop music fadeout 1.0

    narrator "{i}Isagani and I must have drifted off to sleep, hugging each other, lulled by the soothing sounds of the lagoon.{/i}"

    narrator "{i}Suddenly, a soft chuckle pulled me out of my slumber. I opened my eyes, and saw a familiar figure standing in front of us.{/i}"

    show chace SP1_normal

    show keef S_happy at center with dissolve

    keef "Morning, lovebirds."

    show chace SP1_shocked

    narrator "{i}I shot upright, startled. Unknowingly, I woke up Isagani too.{/i}"

    play music chace_theme

    chace "M-Mr. Keef?! Why are you here?!"

    keef "Umm… Island hopping. Just like you."

    isagani "H-how long have you been here?"

    narrator "{i}Mr. Keef stifled another chuckle.{/i}"


    keef "Too long… Tsk tsk. I found the others while you two were catching up on some beauty sleep. They’re grabbing food at the stalls right now."

    show chace SP1_blush

    narrator "{i}I exchanged a glance with Isagani, both of us quickly looking down at the time. We had slept for way too long.{/i}"

    isagani "Aw. I slept for that long? Some kind of tour guide I am."

    keef "Don’t be too down on yourself, kid. I’ve missed way too many gigs by oversleeping."

    show keef S_normal

    show chace SP1_normal

    chace "We gotta move!"

    stop music fadeout 1.0

    show bg crystal_cove_nipahuts with dissolve

    play music oh_crystal

    narrator "{i}As we approached the nipa huts at Crystal Cove, the air was filled with the aroma of grilled seafood, spiced meats, and the sweet scent of tropical fruits.{/i}"

    narrator "{i}The nipa huts, scattered along the coastline, were decorated with native lanterns and twinkling lights. The thatched roofs of the huts provided shade as they gathered around a long table.{/i}"

    narrator "{i}The soft crash of waves against the shore was accompanied by the hum of holiday songs playing in the background, along with the sounds of laughter and chatter.{/i}"

    narrator "{i}As we reached the gathering spot, I spotted Maja, Joon-ho, Liang, and Perla already gathered around a long table laden with a feast of local delicacies.{/i}"

    hide keef S_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_normal at lowerleft
    with fade

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 240.ogg"
    maja "Kuya Chace! It’s time to eat! Look at all of this food!"

    joonho "Hey you two. You missed out on the fun. We just got back from the activities and met Keef there. We invited him to join us."

    keef "Yeah, I was there. But I didn’t participate. There’s only so much a middle-aged man could do."

    narrator "{i}Apparently, Joon-ho had arranged a food provider who brought a selection of local delicacies, ensuring we’d get a real taste of the Philippines.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 35 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 35 
    with dissolve
    window show

    narrator "{i}Perla, along with Noel helped the provider deliver the food, bringing trays of pakbet, caldereta, vegetable kare-kare, lumpiang shanghai, ensaladang talong, grilled squid and pancit canton. They also had bibingka and puto bumbong—traditional rice cakes usually eaten during Christmas.{/i}"

    isagani "Perla? You’re here too? I thought you were at work. Why are you in your swimsuit?"

    narrator "{i}Perla gave me and Isagani a sly grin, pointing to a large cooler filled with milk-tea.{/i}"

    perla "This is work. Got an order, didn’t I?"

    narrator "{i}I raised an eyebrow, amused. I chuckled.{/i}"

    chace "Fair enough. What about you, Noel?"

    narrator "{i}I looked at Noel, already wearing board shorts, in flipflops and wearing board shorts.{/i}"

    noel "I’m here too because there was a huge order from the Sunny Side Café. All in the name of Hwang Joon-ho. I just had to help delivering it!"

    noel "Maja introduced me to Joon-ho and Liang. And Mr. Keef too. It’s a pleasure to see you again too Isagani bro."

    isagani "Bro! We get to eat together again! Yeah!"

    liang "By the way. Where were the two of you? It’s a good thing Keef found you."

    chace "We… We umm… We fe-"

    keef "I found them editing pictures and taking lots of selfies at the lagoon."

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 241.ogg"
    maja "Oh really? Omg! I knew it! Kuya’s also obsessed with taking pictures!"

    show chace SP1_shy

    chace "Y-Yes! That’s exactly what happened!"

    narrator "{i}I glanced at Mr. Keef, who was making his way over me and Isagani with a relaxed smile. He gave us a wink, whispering.{/i}"

    show keef S_happy

    keef "Your secret’s safe with me, Chace and Isagani."

    show keef S_normal

    show chace SP1_normal
    show maja S_headband

    narrator "{i}As the food was laid out, everyone started serving themselves, making playful comments about the rich flavors.{/i}"

    narrator "{i}I grabbed my paper plate, scanning the colorful spread of food in front of me.{/i}"

    narrator "{i}Oh god… They’re all so good. Which one should I try first?{/i}"

    menu:
        "Pakbet and some grilled squid with some rice.":
            $isagani_rel+=1

            narrator "{i}I wandered over to where the grilled squid was being served, neatly placed next to a heaping bowl of pakbet—a traditional Filipino vegetable dish cooked in shrimp paste.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show food 10 at truecenter 
            with dissolve
            pause
            hide white_overlay
            hide food 10 
            with dissolve

            narrator "{i}The squid, glistening with a light soy glaze, looked perfectly charred, the smell alone making my mouth water. I could see the smoky juices seeping out as I scooped a piece onto my plate.{/i}"

            narrator "{i}The pakbet, filled with squash, eggplant, and ampalaya looked very delicious. There were some bits of pork in the portions I added to my plate.{/i}"

            narrator "{i}To complete my meal, I added a scoop of rice.{/i}"

            narrator "{i}As I took a seat, Isagani and Liang were already in conversation nearby, their plates equally fully loaded.{/i}"

            liang "Going for the health-conscious choices, huh Chace?"

            narrator "{i}He teased, pointing his thumb at my pakbet and grilled squid.{/i}"

            chace "The grilled squid is calling my name."

            narrator "{i}Isagani took a bite of his squid and nodded approvingly.{/i}"

            isagani "He's got a point. The grilled squid here is something else. They must've caught it fresh this morning."

            narrator "{i}I looked over at him. He was as handsome as ever, even when chewing squid.{/i}"

            liang "I’m more of a lechon kawali fan, but I respect the squid choice. Especially if it’s not rubbery."

            chace "The squid has a lot of tomatoes and onions inside! Delicious!"

            isagani "It sure is! Father Alon used to make this when I was a kid. Only, his version had more spice. We’d have it during weekends by the beach."

            liang "Wait… Father Alon used to cook? He looked like a bodybuilder more than a chef!"

            isagani "He sure did. He cooked for all of us kids when we were at the orphanage."

            narrator "{i}His voice softened with a hint of nostalgia, and for a moment, I could almost picture a young Isagani by the shore, carefree and happy.{/i}"

            narrator "{i}Maybe I should tell him what my mom and dad makes for me… Come to think of it… What did my they normally make?{/i}"

            chace "My mom and dad just ordered takeout when they were alive. No homemade squid for me."

            liang "At least you had parents. Right, Isagani? Hahaha!"

            narrator "{i}We all laughed heartily. I finished the squid in only a few minutes.{/i}"

            liang "So, what's the deal with this squid? You’ve got some culinary knowledge hidden away in that muscle-bound head of yours, Isagani?"

            liang "I wanna replicate it! Show me how, please!"

            isagani "It’s simple, really. Just soy sauce, a bit of garlic, and a hot grill. But it’s the quality of the squid that makes the difference."

            isagani "If it's fresh, it basically cooks itself. Also, don’t try to overcook it. If you overcook it, it gets all rubbery."

            narrator "{i}I nodded, appreciating his insight, while Liang dramatically sighed and poked his fork into his pakbet.{/i}"

            liang "I don’t think I can do it. Sounds too hard."

            liang "Eat the pakbet, Chace. It’s very delicious."

            narrator "{i}As I took my first bite of the pakbet, the flavors danced on my palate. The bitterness matched the shrimp paste perfectly.{/i}"

            chace "Wow, this is fantastic! You were right, Liang!"

            narrator "{i}Isagani grinned, clearly pleased to see me enjoying my meal.{/i}"

            liang "By the way, we need to eat the veggies. We need to continue being healthy. Remember the durian shake from last night?"

            narrator "{i}Isagani and I burst into laughter, remembering how everyone recoiled at their first taste of the notorious fruit.{/i}"

            chace "Why did you even order that thing, Liang? Geez."

            isagani "I swear. I remember finishing my firedancing routine and Joon-ho giving me that thing."

            liang "Well we need to stay healthy, right? I figured that-"

            narrator "{i}Before Liang could continue, he was interrupted by Father Alon, who was singing karaoke.{/i}"

            jump common8
        "Vegetable kare-kare with some ensaladang talong, rice and bibingka.":
            $joonho_rel+=1
            $keef_rel+=1
            $noel_rel+=1

            narrator "{i}The vegetable kare-kare immediately caught my eye—its rich, golden peanut sauce glistened under the sunlight, with perfectly cooked eggplants, string beans, pechay and puso ng saging.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show food 11 at truecenter 
            with dissolve
            pause
            hide white_overlay
            hide food 11
            with dissolve

            narrator "{i}Right next to it was ensaladang talong, a roasted eggplant salad with diced tomatoes and onions, all tossed with some vinegar dressing.{/i}"

            narrator "{i}Noel quickly came up to me, holding his own plate. He looked at mine.{/i}"

            noel "Oh, make sure to add some rice! You’ll need it!"

            narrator "{i}I added a scoop of rice, because according to Noel, you can't enjoy these dishes without it.{/i}"

            narrator "{i}To top it off, I placed a small serving of bibingka, the sweet rice cake topped with… grated coconut, I guess?{/i}"

            noel "Bibingka! Nice choice! I’ll put some on my plate as well."

            narrator "{i}As we moved back to the table, we found Joon-ho and Mr. Keef already seated, discussing something while picking at their food.{/i}"

            keef "Well, you know Joon-ho, I’m still looking for inspiration for my next song. Maybe I’ll incorporate some Tagalog words to my next piece."

            joonho "Sounds like a great idea. Can you speak Tagalog fluently though?"

            keef "A little bit. I’ll ask Perla for some advice on that."

            joonho "Maybe you can take some more inspiration on your kids."

            keef "I have. I’ve made a song about my love for them. Being a dad makes you very sensitive, you know? It changes you."

            joonho "I see… That’s amazing."

            keef "I’ll make more songs, Joon-ho. Just you wait."

            joonho "Great. I can’t wait to hear more from you, Keef."

            narrator "{i}I sat down, looking at them both. Noel sat down next to me as well.{/i}"

            joonho "Hey, Chace."

            chace "So, how was your activity earlier?"

            joonho "We went snorkeling. Found some cool spots, saw some jellyfish. But then this guy…"

            narrator "{i}He gestures at Mr. Keef.{/i}"

            joonho "He got distracted by a school of tiny fish and nearly drifted too far out."

            show keef S_happy

            keef "Hahaha! Hey, those fish were cool! You don’t see stuff like that every day."

            noel "Aw man. I guess I missed all the fun!"

            keef "We can still swim after this, you know."

            show keef S_normal

            joonho "Yeah. Me and Keef can join you. I need some additional exercise after this meal."

            noel "Really? Thanks, guys."

            chace "Yeah. Guess I’ll join you guys too. I haven’t swum yet."

            show keef S_happy

            narrator "{i}Mr. Keef chuckles. I was nervous that he might say anything. Good thing he didn’t.{/i}"

            keef "That’ll be a great idea. We can all swim together."

            show keef S_normal

            narrator "{i}I took a bite of the kare-kare. The flavors burst in my mouth—nutty and savory, the vegetables cooked to perfection.{/i}"

            narrator "{i}The ensaladang talong followed, its tang cutting through the richness of the kare-kare.{/i}"

            narrator "{i}Joon-ho raised an eyebrow at me.{/i}"

            joonho "Vegetable kare-kare, huh? Didn’t think you’d go for that."

            keef "Are you in a vegetable diet too, Chace?"

            noel "Wait… Are you telling me you’re vegan, Chace?"

            chace "What? No. I just thought that it looked tasty."

            keef "Oh okay. I thought you didn’t eat meat because all of your dishes are vegan."

            noel "Come to think of it, yeah. All of your dishes don’t have any meat in them."

            noel "You have the veggie kare-kare, the ensaladang talong, the rice and the bibingka. No meat, all of them."

            joonho "Maybe I should reconsider my diet as well. You see, my muscles-"

            narrator "{i}Before Joon-ho could continue, he was interrupted by Father Alon, who was singing karaoke.{/i}"
            
            jump common8
        "Lumpiang shanghai, pancit canton and some rice.":
            $keef_rel+=1
            $noel_rel+=1

            narrator "{i}The lumpiang shanghai caught my eye first. Golden and crisp, each roll was filled with minced meat and vegetables, perfectly fried to a crunch. I do love a good crunch.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show food 12 at truecenter 
            with dissolve
            pause
            hide white_overlay
            hide food 12
            with dissolve

            narrator "{i}Next to it was pancit canton, a stir-fried noodle dish with vegetables and shrimp. The noodles were lightly seasoned.{/i}"

            narrator "{i}I added a generous portion of both to my plate, along with a mound of fluffy white rice.{/i}"

            narrator "{i}Oh damn this looks so good! I’ve heard a lot about lumpiang shanghai from my Filipino friends in the States. So, I hope this tastes good. Too bad there isn’t any sinigang, though.{/i}"

            narrator "{i}As I walked over to Mr. Keef and Noel, who were chatting nearby, I couldn’t help but notice how Mr. Keef looked at the food in appreciation.{/i}"

            keef "Ah, lumpiang shanghai—classic. I remember the first time I had this dish. It was at a Christmas party in Manila. Had no idea whose party it was, though. Had a dozen of these things."

            noel "Yeah, it’s hard to stop with just one. My wife makes these all the time during the holidays. We spend hours just rolling them up together, though she does most of the work, I just fry."

            narrator "{i}I smiled, taking a bite of the crispy lumpia. The filling was perfectly seasoned, and the crunch made it even more satisfying.{/i}"

            chace "Speaking of wives, how did you meet your special someones?"

            noel "I met her through church, actually. We were both part of the choir. She has the voice of an angel, man."

            noel "Honestly, I wasn’t even sure if I stood a chance with her, but here we are. Been married for seven years now, and we have two kids. What about you Keef?"

            show keef S_sad

            keef "I’m actually a single father. I have three kids. I’m working to make ends meet."

            noel "Wow! I’m so proud of you, Keef.  Being a single parent must be rough."

            keef "It is. But we keep fighting, you know?"

            show keef S_normal

            narrator "{i}Just as I was enjoying the food, my phone buzzed on the table. I saw the name Derek pop up on the screen. My boss.{/i}"

            narrator "{i}I frowned for a moment, worried he might have some work-related update, but then I remembered he was on break. Maybe he was just checking in.{/i}"

            narrator "{i}I answered and put him on loudspeaker.{/i}"

            chace "Hey, Derek. What’s up?"

            derek "Hey, Chace! My man! My star player! Just thought I’d check in. How’s your vacation going? What are you up to right now?"

            chace "Yeah, I’m doing great! Just preparing to eat some delicious food. I’m so hungry."

            derek "Really? What food would you be eating? Filipino, Chinese, Italian?"

            narrator "{i}I looked at my plate and grinned.{/i}"

            chace "Actually, I’m having some Filipino food. Lumpiang shanghai, pancit canton, and rice. Pretty classic stuff."

            derek "Nice! Those are some classic choices. I should remember to get some once I arrive at the Philippines tomorrow."

            chace "What?! You’re coming to the Philippines? What part of the Philippines are you talking about?"

            derek "Just coming home to my small hometown. Probably take my parents and nephews out for a little vacation."

            derek "Anyway, I won’t keep you. You’re probably busy. I hope you have your family situation sorted out."

            chace "It’s… It’s going well, Derek. Thank you for asking."

            derek "Anyway, my flight’ll be here in a bit. I’m just stopping by the airport café for a quick fix of coffee. You know how I am with my coffee."

            derek "You wouldn’t believe what that stupid b Liz said to me when we finished that project! She asked for a raise! Really? The audacity."

            derek "Anyway, quick reminder. Please check your work emails.  WORK EMAILS, Chace. We’re shifting from onsite to-"

            noel "Hey, Derek! This is Noel! How’s it going, man?"

            noel "Chace is having a lot of fun here in Boracay! He-"

            narrator "{i}I immediately put my phone on mute. I mouth the words: THIS IS MY BOSS to Noel.{/i}"

            noel "Oh no. I’m so sorry, Chace."

            show keef S_happy

            keef "Hahaha. That’s comedy gold."

            derek "H-Huh? Noel? Hi, I guess? Chace, who is this?"

            show keef S_normal

            chace "Nothing. Just having some connection problems here."

            derek "Sorry. Talk to you after the holidays, Chace! Let’s keep in contact! Again, CHECK YOUR WORK EMAIL. Enjoy the holidays!"

            narrator "{i}I hung up the phone, turning my attention back to the group.{/i}"

            keef "Your boss sounds chill, Chace. Must be nice not having him breathing down your neck while you’re on vacation."

            chace "You know, he wasn’t like that before I helped them. He constantly tried to ta-"

            narrator "{i}Before I could continue, I was interrupted by Father Alon, who was singing karaoke.{/i}"

            jump common8
        "Caldereta with rice and some puto bumbong":
            $maja_rel+=1

            narrator "{i}I scooped up a hearty portion of caldereta, the rich, reddish-brown stew thick with tender chunks of beef, simmered in tomato sauce, liver spread, and a blend of spices.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show food 13 at truecenter 
            with dissolve
            pause
            hide white_overlay
            hide food 13 
            with dissolve

            narrator "{i}I could just smell the bell peppers, potatoes, carrots and peas. Beside it, I placed a small mound of rice, and then added some puto bumbong, purple-hued steamed rice cake topped with freshly grated coconut and a drizzle of melted butter.{/i}"

            narrator "{i}As I walked over to where Maja and Perla were sitting, they waved me over with smiles.{/i}"

            perla "Caldereta, huh? That’s always a solid choice."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 242.ogg"
            maja "I remember having caldereta a lot at the orphanage, though we didn’t have it this good. Father Alon used to make a simple version, just potatoes and carrots mostly."

            chace "You didn’t have meat in it?"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 243.ogg"
            maja "Nope. No meat. Just some veggies. Occasionally he would put some mushrooms. But no meat."

            show perla S_sad

            perla "I can understand that. Before Joon-ho, me and Liang would just eat rice with some salt."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 244.ogg"
            maja "Really? OMG same!"

            show perla S_normal

            perla "But it was delicious, still! I remember having Christmas dinner with Liang and we had to ask for pasta from a neighbor and spaghetti sauce from the other neighbor!"

            chace "Really? All that for spaghetti?"

            perla "Yep. Liang and I didn’t have money and we had to make do. But we had fun. Christmas is all about family, right? Liang and I had each other. And that’s all that matters."

            narrator "{i}She looked at her milktea and took a sip before continuing.{/i}"

            perla "I may not show it a lot but I love Liang and… I would do anything for him."

            liang "Did I hear my name over there?"

            perla "Oh nothing. Just go crawl in a hole, Liang. Sheesh."

            narrator "{i}I took a bite and hummed in appreciation of the bold flavors.{/i}"

            chace "Well, this is definitely delicious! Absolutely fantastic!"

            narrator "{i}Perla nudged Maja playfully, noticing the same treat on Maja’s plate.{/i}"

            perla "I bet you’re just happy because there’s puto bumbong."

            narrator "{i}Maja laughed, brushing off the comment with a wave of her hand.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 245.ogg"
            maja "Hahaha. You know me too well, Perla. It’s not Christmas without it."

            chace "Did you two spend a lot of time together growing up?"

            narrator "{i}Perla grinned, her eyes bright with nostalgia.{/i}"

            perla "Hmm a little bit. I would always see her singing during Christmas!"

            chace "Really, Maja? You sing during Christmas?"

            narrator "{i}Maja smiled, eyeing her puto bumbong.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 246.ogg"
            maja "Yeah. Father Alon would always give me puto bumbong after I sing for the Christmas midnight mass at the church."

            show perla S_sad

            perla "Too bad you quit singing for the midnight mass."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 247.ogg"
            maja "Yeah. It’s been a while. Me and Father Alon haven’t talked in a while ever since I, you know… transitioned."

            show perla S_normal

            perla "I really hope you sing again, girl."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 248.ogg"
            maja "We’ll see about that… Right, kuya?"

            chace "Of course. I remember you telling me when we were kids that it was your dream."

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 249.ogg"
            maja "Aww kuya… Yeah, I remember. We-"

            narrator "{i}Before Maja could continue, she was interrupted by Father Alon, who was singing karaoke.{/i}"

            jump common8

    label common8:
        stop music fadeout 1.0

        play music xmas_w_friends

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon ST_normal at center
    with dissolve

    alon "Before we start, let me remind you all of the season we are in."

    alon "Christmas is not just about gifts or festivities. It’s about remembering the true meaning—the birth of Christ, and the peace, hope, and love that He brings to all of us."

    narrator "{i}Isagani chuckled softly but still clapped his hands in support.{/i}"

    hide alon ST_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_normal at lowerleft
    with dissolve

    isagani "Woo, let’s go, Father!"

    alon "Let us sing a Christmas classic, O Little Town of Bethlehem."

    noel "Bravo! Bravo, Father!"

    isagani "Amazing! Amazing!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 250.ogg"
    maja "You still haven’t lost your touch, Father!"

    narrator "{i}As Father Alon wrapped up the song, the group of donors and visitors he was with started enjoying their food.{/i}"

    narrator "{i}After a few moments, Father Alon made his way over to us, still in his tank top and shorts, looking more like a bodybuilder than a priest.{/i}"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon ST_normal at center
    with dissolve

    alon "Ah, you're all here! What do you say, how about another swim after all this good food?"

    hide alon ST_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_normal at lowerleft
    with dissolve

    isagani "Father, you haven't met everyone yet. This is Keef. He sings at the hotel we’re staying. Keef, this is Father Alon of Carmelite Missionaries."

    keef "Pleasure to meet you father."

    chace "Wait, Father. How are you so bulky? Like, don’t you have church stuff to do?"

    noel "Father Alon is my idol, man. If you think he's strong now, you should see him when he's lifting at the gym. I try to keep up, but..."

    narrator "{i}Noel glanced at his own slim build and shrugged.{/i}"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon ST_normal at center
    with dissolve

    alon "Well, the Carmelite life does involve a lot of reflection and spiritual work, but physical strength is just as important. I’ve always believed in taking care of the body as much as the spirit. It’s all about balance."

    hide alon ST_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_normal at lowerleft
    with dissolve

    chace "I guess that makes sense, Father. But still, it’s kinda crazy seeing someone like you outside of church!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 251.ogg"
    maja "Yeah, Father Alon isn't your average priest, kuya."

    stop music fadeout 1.0

    narrator "{i}As the lively banter and laughter continued around the Crystal Cove Nipa huts, Perla suddenly made an unexpected move. Out of nowhere, she pulled out a brightly colored water gun, grinning mischievously. It glistened in the sun, aimed directly at me and the rest of the guys.{/i}"

    perla "Alright, boys! All of you! No one’s going into the water unless those shirts come off. I gotta make sure all of you are beach-ready!"

    narrator "{i}Maja was already giggling in the background, clearly loving this unexpected turn of events.{/i}"

    narrator "{i}Perla, determined to have her fun, started spraying the air with a fine mist of water as if to remind us she meant business.{/i}"

    play music don_and_donya

    perla "Hands up and shirts off! All of you, boys!"

    joonho "Perla, seriously?"

    narrator "{i}Liang laughed, eyeing the water gun with a bit of caution.{/i}"

    liang "Come on, man. You gotta admit, she means business. That thing looks like it’s fully loaded. Where did you even get that?"

    narrator "{i}Isagani, standing right next to me, nudged me with his elbow.{/i}"

    isagani "You heard the lady, Chace. Don’t want to get drenched before we even make it to the water, right? *chuckles*"

    perla "Yep, that’s right!"

    narrator "{i}Isagani gripped the hem of his shirt and pulled it over his head in one swift motion. He stood beside me, chuckling. He raised his hands in surrender, flexing his arms a little bit.{/i}"

    isagani "I surrender, ma’am!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 252.ogg"
    maja "Hahaha! 10 of 10, Gani!"

    perla "Hmm… Not bad. The rest of you, come on!"

    joonho "I have a rash guard on. Is it okay if I don’t remove it?"

    isagani "Nah, you heard the lady, bro. Look at me!"

    narrator "{i}Joon-ho let out a sigh. Slowly, he tugged off his rash guard, revealing a toned but more modest physique compared to Isagani. He raised his hands in surrender.{/i}"

    joonho "Tsk. This is ridiculous. Happy now?"

    narrator "{i}Liang was next, laughing as he tugged his shirt over his head. He raised his hands in mock surrender, following the others.{/i}"

    liang "This is not how I expected my day to go."

    narrator "{i}Noel looked more hesitant, glancing around nervously. He stripped off his shirt and raising his hands.{/i}"

    noel "I surrender… Please don’t shoot."

    narrator "{i}Keef was next, he slowly pulled off his faded band t-shirt. His build was leaner, raising his hands above his head dramatically.{/i}"

    show keef S_shirtless at lowerleft with dissolve

    keef "Man, this isn't even fair. Alright, alright. Don’t shoot!"

    narrator "{i}With everyone watching, I couldn’t just back out now. Slowly, I pulled my shirt over my head, feeling the cool air against my skin. I awkwardly put my hands up in surrender.{/i}"

    chace "Okay, okay, Perla!"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon SS_normal at center
    with dissolve

    narrator "{i}Father Alon, ever the good sport, chuckled as he pulled off his tank top. His muscles rippled as he moved. I was shocked. I’ve never seen a priest this jacked up before.{/i}"

    narrator "{i}He joined the rest of us, hands up, a broad smile on his face.{/i}"

    alon "Alright, alright, I'm surrendering."

    narrator "{i}We all stood in front of Perla and Maja, hands raised. Perla looked at us with a satisfied grin, water gun at the ready.{/i}"

    window hide
    hide alon SS_normal
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 36 at center 
    with dissolve
    pause
    hide white_overlay
    hide 36
    with dissolve
    window show

    
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_shirtless at lowerleft
    with dissolve

    perla "That’s more like it…"

    noel "NO! PLEASE DON’T KILL US!!"

    narrator "{i}Joon-ho rolled his eyes, his hands still up.{/i}"

    joonho "Dude, you know that’s just a water gun, right?"

    noel "Dude, I’m acting. C’mon. We should all be acting!"

    joonho "Oh, um… Sorry… Please umm… don’t shoot… Is that good?"

    isagani "Please, Perla, have mercy! I’m too young and handsome to die! *crying*"

    liang "Don’t shoot! Please! I have a family! I have a beautiful wife and ten kids!! *fake crying*"

    perla "*tries to stop laughing* Ten kids? Pfft…"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon SS_normal at center
    with dissolve

    alon "Acting, huh? What about this?"

    narrator "{i}Father Alon suddenly dropped to his knees, arms wide open in the air like a character from a dramatic anime scene.{/i}"

    alon "Perla, I beseech thee, spare me from this cruel fate! I have served my people faithfully, do not let it end this way!"

    narrator "{i}He stood up and put his hands up again. He even added a dramatic pause, his head bowed low, as if awaiting judgment.{/i}"

    hide alon SS_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_shirtless at lowerleft
    with dissolve

    narrator "{i}The entire group erupted into laughter at Father Alon’s performance.{/i}"

    noel "Oh man! That was awesome!"

    isagani "You’re the man, Father Alon!"

    show perla S_wink

    perla "Amazing! Amazing! Bravo! Brava!"

    show perla S_normal

    narrator "{i}I stood there, watching all of them with a mix of amusement and dread, realizing that I had to go after Father Alon. Great. How was I supposed to follow that up?{/i}"

    menu:
        "Try to beat Father Alon. Use your extensive knowledge of video games.":
            $isagani_rel+=1

            narrator "{i}A sudden surge of competitive energy rushed through me. No way was I going to let him have the final spotlight.{/i}"

            narrator "{i}I could already see Isagani's amused smirk, and the thought of impressing him and the others lit a fire within me.{/i}"

            narrator "{i}With a deep breath, I squared my shoulders and decided to go all out.{/i}"

            chace "Oh no! The great Chace McShane has fallen to the cruelest of fates!"

            narrator "{i}I placed a hand over my heart as if in pain. Dropping to my knees in the sand, I raised my hands toward the sky in exaggerated desperation.{/i}"

            chace "Perla, take my freedom, but spare my dignity!"

            narrator "{i}Isagani burst into laughter, doubling over.{/i}"

            isagani "Hahahaha!"

            jump common9
        "Surrender and accept defeat.":
            narrator "{i}I decided to accept my fate. There was no beating Father Alon’s anime-style surrender. I raised my hands even higher and gave a defeated sigh.{/i}"

            chace "I umm… surrender."

            isagani "Father Alon, you’re in a league of your own when it comes to these!"

            noel "Amazing acting!"

            jump common9

    label common9:
        stop music fadeout 1.0

        play music oh_crystal

    perla "Okay, boys! Now march! Now!"

    show chace SP1_scared

    narrator "{i}She aimed the water gun at us and pulled the trigger, sending a jet of water our way.{/i}"

    chace "Okay! Okay! We’re marching! We’re marching!"

    joonho "Our hands are up, Perla. You got us right where you want us… *sighs*"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon SS_normal at center
    with dissolve

    alon "Let’s go, boys. Let’s keep our hands up. We don’t wanna get shot."

    narrator "{i}All of us marched to the beach with our hands up. Perla and Maja stayed behind, laughing and threatening us with the water gun if we didn’t keep moving.{/i}"

    hide alon SS_normal
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 36_5 at Position(xalign=0.5, yalign=1.0)
    with dissolve

    perla "C'mon boys!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 253.ogg"
    maja "Hahaha! This would be a funny clip to upload!"

    hide white_overlay
    hide 36_5
    show alon SS_normal at center
    with dissolve

    white "Father Alon, what’s the theological stance on cannonballs into the ocean? Is it considered a sin to cause that much splash?"

    alon "Depends on the size of the splash, Joon-ho. But as long as it’s done with joy and no one’s harmed, I’d say you’re safe from penance."

    hide alon SS_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_shirtless at lowerleft
    with dissolve

    liang "Father, you’re going to have to explain to me how you got those arms. Are you lifting bibles or something?"

    chace "Yeah Father. You look amazing!"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon SS_normal at center
    with dissolve

    alon "Let’s just say the church requires all sorts of heavy lifting—physically and spiritually. I also spend some free-time at the gym."

    hide alon SS_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_shirtless at lowerleft
    with dissolve

    noel "I told you, man. Father Alon’s a legend."

    show bg crystal_cove_beach with dissolve

    narrator "{i}We walked along the curved shoreline, splashing our feet in the warm, shallow waters. Isagani would kick the water as he walked. Along with Noel. Maja wouldn’t stop taking pictures.{/i}"

    show crystal_cove_montage swimming zorder 10 with dissolve

    narrator "{i}Soon we were splashing around in the water, competing over who could swim the fastest or dive the deepest.{/i}"

    hide crystal_cove_montage with dissolve

    narrator "{i}Liang was doing underwater handstands, Joon-ho showed off by swimming way too far out before being called back by a concerned Perla, and Father Alon was engaging in playful wrestling with Noel in the shallows.{/i}"

    show perla S_sad

    perla "Hey! Joon-ho! Oh god. He might go too far! Lifeguard! Lifeguard!"

    show liang S_happy

    liang "Sis, look at me! I’m doing handstands!"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon SS_normal at center
    with dissolve
    show crystal_cove_montage wrestling zorder 10 with dissolve
    alon "Here comes the piledriver!"

    hide alon SS_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show perla S_normal at right_1
    show liang S_normal at Position(xcenter=0.82, yalign=1.0) 
    show noel S_normal at right_3
    show maja S_headband at lowerright
    show keef S_shirtless at lowerleft
    with dissolve

    noel "No!! Ahhh!!"
    hide crystal_cove_montage with dissolve
    show maja S_smile

    narrator "{i}Maja swam effortlessly, like a mermaid as usual, while Joon-ho joined in on a playful water fight with Noel and Keef.{/i}"

    keef "Wow! Maja looks amazing!"

    narrator "{i}Even Father Alon got involved, tossing some seaweed at Keef, who dodged with a mock yelp.{/i}"

    narrator "{i}I swam side-by-side with Isagani, and every now and then, he would splash water at me with a mischievous glint in his eyes.{/i}"

    show chace SP1_smile

    chace "Isagani!"

    isagani "Haha! Splash me with some water too, Chace!"

    show chace SP1_normal

    show crystal_cove_montage pageant zorder 10 with dissolve

    narrator "{i}Maja and Perla did a beauty peageant too… With all of us guys voting. Maja won by a landslide though.{/i}"

    chace "Contratulations, Maja!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 254.ogg"
    maja "Kuya Chace, I won!! Thank you so much, Gani!! Thank you all!"

    hide crystal_cove_montage with dissolve

    show maja S_happy

    show liang S_laugh

    liang "Hahaha! Zero votes?! HAHAHAHA! I told you it would be no contest!"

    show perla S_sad

    perla "Grrrr… You asked for it, Liang!"

    show liang S_shocked

    liang "Hey!! Ahh!! Stop squirting!"

    show liang S_normal

    show maja S_headband
    show perla S_normal

    call extra_crystal_cove_ride from return_extra_crystal_cove_ride

    stop music fadeout 1.0

    narrator "{i}After what felt like hours, Isagani turned to the group, his eyes on the horizon.{/i}"

    isagani "Time to head to the second island, guys."

    narrator "{i}I followed his gaze, and there, looming in the distance, were dark clouds slowly creeping in. The sky was starting to turn a grayish hue, and the once calm breeze picked up, now carrying with it a faint smell of rain.{/i}"

    show maja S_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 255.ogg"
    maja "Omg… Is that… a storm?"

    narrator "{i}Joon-ho looked up at the sky with concern.{/i}"

    joonho "I think we should head back to Boracay before it gets worse. I don't want to get caught in a storm out here."

    chace "But didn’t we ride through the storm when we came to Boracay?"

    liang "That was a stream, Chace. And besides, how can we enjoy the island hopping when we can’t swim at this storm?"

    narrator "{i}As we headed back to the boat, the first few drops of rain hit the sand behind us, and I glanced at Isagani. His eyes met mine, and though he smiled, there was something protective in his gaze.{/i}"

    show perla S_sad

    perla "Take care, Liang. Okay?"

    liang "We will. Please be safe. Noel, take care of her okay?"

    noel "Got it. Let’s go."

    keef "Let’s all hurry before the storm arrives."

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide perla S_normal 
    hide liang S_normal 
    hide noel S_normal 
    hide maja S_normal 
    hide keef S_normal 
    show alon SS_normal at center
    with dissolve

    alon "Due to the storm, we would be heading back to Boracay. Please put on your lifejackets."

    narrator "{i}Father Alon is at the other boat, with the donors. Our gazes briefly meet. He nodded.{/i}"

    hide alon SS_normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve

    show bg boat_thunderstorm with dissolve

    play music thunderstorm

    narrator "{i}As we sped back to Boracay, the storm hit with full force. Rain lashed against the boat, the wind howling around us as waves crashed violently against the hull.{/i}"

    joonho "The storm picked a perfect time to hit. Tsk."

    isagani "Everyone, brace yourselves!"

    narrator "{i}We gripped the sides of the boat, huddling close together as the rain continued to pour.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 256.ogg"
    maja "Kuya, are you okay?"

    keef "I didn’t expect a storm to hit today."

    stop music fadeout 1.0

    play music joonho_theme

    liang "So did we!"

    isagani "Just a little more! We’re getting closer!"

    liang "Ahhhhhh!!! Oh god!!"

    joonho "Liang, calm down. We’re gonna be alright."

    show bg beach_thunderstorm with fade

    narrator "{i}We finally reached Boracay, the boat rocking less as we approached the shore. The rain still poured down in thick sheets, and thunder echoed in the distance.{/i}"

    narrator "{i}As soon as we docked, we scrambled out of the boat and ran for cover, the beach already slick and wet beneath our feet.{/i}"

    liang "RUN! RUN!"

    narrator "{i}We sprinted toward the entrance, rain dripping from our clothes, hair plastered to our faces.{/i}"

    show bg hotel_reception with fade

    stop music fadeout 1.0

    play music thunderstorm

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show recep_juan normal
    with dissolve

    show recep_juan laugh

    recep_juan "Fa la la la la, la la la la. Tis the- wait…"

    show recep_juan normal

    recep_juan "Oh! Welcome back Mr. White Devil! I thought you were supposed to be island hopping. You weren’t supposed to be back until dinner time."

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve
    
    narrator "{i}Joon-ho pointed outside. There was a downpour of rain.{/i}"

    play sound thunder

    joonho "What do you think happened, Juan?"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show recep_juan normal
    with dissolve

    show recep_juan worried

    recep_juan "Oh no! Wait! I’ll grab some towels, sir. Please stay put."

    show recep_juan normal

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve

    joonho "Please do. Thanks."

    narrator "{i}Maja laughed, her hair soaked and sticking to her face.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 257.ogg"
    maja "I’m pretty sure I almost became a fish back there!"

    liang "Oh god. I don’t want to sail through another storm again! Like. Ever."

    liang "I need to text Perla. I sure hope she and Noel got out safely."

    narrator "{i}The receptionist quickly rushed towards us with a stack of warm towels. He was practically throwing them at us.{/i}"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show recep_juan normal
    with dissolve
    
    recep_juan "Towels, right here! Quick, before you catch a cold!"

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve

    chace "Thanks!"

    narrator "{i}I panted, wrapping one of the towels around my shoulders and squeezing the rain out of my hair. Isagani was right behind me, already drying off.{/i}"

    liang "Never thought I’d be this excited for a towel."

    narrator "{i}He grabbed his own and rubbed his arms and body dry. He wasn’t the only one relieved—Maja practically wrapped herself like a burrito in her towel, shivering a little from the cool air now hitting her damp skin.{/i}"

    isagani "Chace, look at Maja. Hahaha."

    narrator "{i}Keef was at the other end, next to Joon-ho. He was shivering a little.{/i}"

    joonho "Now that was an adventure."

    keef "I think we’ve had enough excitement for one day. I could definitely go for some hot soup right now."

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show recep_juan normal
    with dissolve

    recep_juan "Some soup? Would you like some soup? I can tell the ship to whip up some hot soup for all of you."

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve

    liang "Please do. One for all of us, please."

    show bg hotel_buffet with fade

    play music chilling
    play sound thunderstorm loop

    narrator "{i}After a few minutes, the receptionist leads us to the buffet area where we got some chicken tinola.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 14 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 14
    with dissolve

    narrator "{i}Bebot, the ever-helpful server bot, rolled in just then, carrying a tray filled with steaming bowls of chicken tinola. It is accompanied by a middle-aged man with a wide grin and a kind demeanor.{/i}"

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show bebot normal
    with dissolve

    bebot "Soup is served! Perfect for warming up after the storm."

    hide bebot normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve

    chef "A stormy afternoon eh, Sir White?"

    joonho "Afraid so. Tsk. Messed up our island hopping."

    chef "You look positively drenched! Well, not to worry. Nothing a little soup can’t fix."

    narrator "{i}I look at my bowl. It’s filled with tender chicken pieces, ginger, green papaya, and fresh malunggay leaves in a light, savory broth.{/i}"

    chace "It looks delicious."

    chef "Thank you, kind sir. Please, help yourself."

    narrator "{i}I wrapped my hands around the warm bowl, feeling the heat seep into my cold fingers. I took a sip, and the hot broth instantly warmed me from the inside out.{/i}"

    chace "I love it. It’s very delicious."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 258.ogg"
    maja "It’s my favorite, kuya!"

    narrator "{i}Isagani took another sip of the tinola.{/i}"

    isagani "Ugh. This is exactly what we needed."

    liang "Something warm to soothe us."

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show recep_juan normal
    with dissolve

    recep_juan "I also, um, took the liberty of having your rooms cleaned by the housekeeping staff."

    hide recep_juan normal
    show chace SP1_normal at left_1
    show isagani S_normal at Position(xcenter=0.30, yalign=1.0) 
    show white S_normal at left_3
    show liang S_normal at Position(xcenter=0.65, yalign=1.0) 
    show maja S_normal at right_2
    show keef S_normal at right_3
    with dissolve

    narrator "{i}Joon-ho smiled as he took a sip of the hot tinola soup.{/i}"

    joonho "Thanks. We appreciate it."

    chef "I’m glad you’re enjoying the soup! It’s my grandmother’s recipe."

    chace "I could eat this every day!"

    liang "Eh I bet you say that on all the dishes you try. Hahaha!"

    chef "Now, if you’ll excuse me, I need to get back to my duties. Bebot, let’s go."

    liang "Thanks, chef! After this, I’m done. I wanna sleep again."

    hide chace SP1_normal 
    hide isagani S_normal 
    hide white S_normal 
    hide liang S_normal 
    hide maja S_normal
    hide keef S_normal
    show bebot normal
    with dissolve

    bebot "Do I detect drowsiness? I suggest a serving of our hot espresso. Guaranteed to-"

    chef "Bebot. I told you to follow me. Stop pestering our guests."

    narrator "{i}After we finished the soup, we all decided to head back to our rooms and dry off.{/i}"

    show chace CP1_normal at left
    show isagani C_normal at right
    hide white S_normal 
    hide liang S_normal at right_1
    hide maja S_normal at right_2
    hide keef S_normal at right_3
    hide bebot normal
    with dissolve

    show bg hotelRoom_lightsOff with fade

    narrator "{i}Isagani and I made our way back to our room. We were welcomed by a newly made bed. After changing into dry clothes, we both sank into our beds.{/i}"

    isagani "What a day. I’m beat. What about you?"

    chace "*yawns* Same here. Yeah. But it turned pretty great."

    isagani "It did? I’m so happy…"

    narrator "{i}The rain continued to pour against the windows. I closed my eyes. Imagine the rain as white noise. I was almost asleep when Isagani spoke.{/i}"

    stop music fadeout 1.0

    play music moonlit

    isagani "I’m really happy I’m with you, Chace… I… care about you."

    show isagani C_sleeping

    narrator "{i}I turned around and looked at him. His eyes were closed. He’s probably mumbling in his sleep.{/i}"

    chace "Heh. Good night, Isagani."

    isagani "It’s going to be sad when… you leave… I’m scared."

    show chace CP1_sad

    narrator "{i}My heart tightened at his words. I felt a wave of sadness wash over me.{/i}"

    narrator "{i}I have a life in the States.{/i}"

    narrator "{i}I really hadn’t thought much about the fact that I would be leaving soon, that all of this—the beach, the storm, the laughter, the closeness, Maja, Isagani, everyone—was temporary.{/i}"

    narrator "{i}26. I’ll be leaving on the 26th. Dammit, I won’t even be spending New Years here.{/i}"

    narrator "{i}Without thinking, he pulled me closer, hugging me in his sleep as if trying to hold on to something that he knew would slip away soon.{/i}"

    isagani "I… don’t want you to go. Please stay…"

    show isagani C_normal

    chace "Isagani…"

    show chace CP1_normal

    narrator "{i}The storm outside roared even louder, shaking the windows and rattling the walls. Lightning flashed briefly, illuminating Isagani’s face—so peaceful.{/i}"

    narrator "{i}I pressed my face against his chest. His arms around me were comforting, grounding me as the winds howled and the rain poured.{/i}"

    isagani "Thank you… Chace…"

    narrator "{i}Before long, we both drifted off into a peaceful slumber.{/i}"

    stop music fadeout 1.0
    stop sound fadeout 1.0
    
    jump part8
    
label part8:
    scene bg hotelRoom_lightsOff with fade

    "December 23, 2023, 2:00 AM ( 3 Days Before Christmas )"

    play music thunderstorm

    narrator "{i}I groggily opened my eyes, disoriented. It was 2 AM. The pounding of the rain had masked the sound of the knock at first, but there it was again—louder, more insistent this time.{/i}"
    
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 259.ogg"
    maja "Umm… Kuya? Kuya, are you awake?"

    show chace CP1_normal at left with dissolve

    narrator "{i}I reluctantly got out of bed, careful not to wake Isagani, who shifted slightly in his sleep. I drank some water and padded towards the door.{/i}"

    narrator "{i}When I opened it, there was Maja, holding a blanket and a pillow.{/i}"

    show maja C_normal at right with dissolve

    chace "Maja? What are you doing here?"

    narrator "{i}She shrugged, her eyes wide and a little frantic. She stepped inside the room.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 260.ogg"
    maja "I couldn’t sleep. The storm... it’s so loud. I didn’t want to be alone."

    narrator "{i}I nodded, closing the door. The storm was relentless, and even though the walls protected us, it still was terrifying.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 261.ogg"
    maja "Sorry for barging in like this, kuya. I can sleep on the sofa if you want."

    narrator "{i}Before I could say anything, Maja unfolded her Christmas-themed blanket with a dramatic flourish, wrapped herself in it, and laid on the coach. She sighed contentedly.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 38 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 38 
    with dissolve
    window show

    play sound thunder

    show chace CP2_normal

    narrator "{i}I raised an eyebrow at the blanket's bright red and green color scheme.{/i}"

    chace "You seriously brought that with you? You also bought that from your neighbor’s garage sale."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 262.ogg"
    maja "Not a garage sale. An ukay-ukay, kuya. Ten pesos."

    show chace CP1_normal

    chace "TEN PESOS? Seriously? That cheap?"

    chace "Anyway, you know, you can sleep in the bed if you want. Isagani and I can take the floor. I mean, you're-"

    narrator "{i}Maja paused for a second, looking at me with a mischievous glint in her eye. She tilted her head, then pointed at the bed with a teasing grin.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 263.ogg"
    maja "Nah. I don't want to ruin the... lovers’ bed, kuya."

    show chace CP1_blush

    narrator "{i}I blinked, confused at first, then my face went hot as I realized what she was implying.{/i}"

    chace "W-What? Hey, come on, it’s not like that! We’re just sleeping!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 264.ogg"
    maja "Sure, sure. I’m just saying, feel free to... you know... have some fun. I’ll be fine over here."

    chace "We’re not doing that stuff, okay? We’re just... close."

    show chace CP1_normal

    show maja C_smile

    narrator "{i}Maja smiled and rolled her eyes. She yawned.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 265.ogg"
    maja "Whatever you say. But seriously, you two are adorable. Goodnight, kuya."

    show maja C_normal

    hide maja C_normal with dissolve

    show chace CP1_normal at center with move

    narrator "{i}The storm continued to rage outside.{/i}"

    narrator "{i}I checked my phone. Another voicemail. From Derek. Yey.{/i}"

    derek "Hey! What’s up, Chace? My star performer! Just a quick reminder—no pressure—but, you know, it wouldn’t hurt to maybe check your work email. Just a quick peek, if you haven’t already!"

    narrator "{i}I rolled my eyes. Maybe I should respond. Just to get him out of my back.{/i}"

    chace "Yes. I already did. Thank you, Derek."

    narrator "{i}Barely a second passed before his reply came through. Pft. Typical.{/i}"

    derek "You’re the best! Can’t wait to have you back soon, my star performer!"

    narrator "{i}He sends me lengthy texts about his plans for the holidays up until the New Years.{/i}"

    narrator "{i}I ain’t reading all of that. Sorry.{/i}"

    narrator "{i}I tossed my phone to the side of the bed. After that, Me, Isagani and Maja slept peacefully.{/i}"

    hide chace CP1_normal with dissolve

    stop music fadeout 1.0

    show bg hotelRoom_lightsOn with dissolve

    play music thunderstorm

    narrator "{i}At 6 AM, another knock echoed through the room. Isagani, already awake and doing his early morning pushups, immediately rose to answer the door.{/i}"

    show isagani xmas_normal at midleft with dissolve

    narrator "{i}He swung it open. It was Liang, who was standing there in a bright red Christmas top and a Santa hat, holding a massive bag of toys slung over his shoulder.{/i}"

    show liang santa_laughing at midright with dissolve

    liang "Ho ho ho! Merry Christmas!"

    narrator "{i}The bag shifted as he waved at us, the presents inside clinking softly.{/i}"

    show maja xmas_happy at center with dissolve

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 266.ogg"
    maja "OMG! It’s Santa!"

    liang "Ho ho ho! Merry Christmas, girlie! Are you on the good list or on the naughty list?"

    show white xmas_angry at right with dissolve

    narrator "{i}Joon-ho appeared behind Liang, also sporting a Christmas hat, though his expression was far less festive. With his arms crossed and his face frowning, he glanced at Liang and rolled his eyes.{/i}"
    
    joonho "This is ridiculous…"

    narrator "{i}Liang's grin widened as he stepped inside.{/i}"

    show liang santa_happy

    liang "Come on, we need to help wrap presents. Apparently, Noel called me about an outreach program for the orphanage kids today, and he figured we’d be the perfect elves to help."

    narrator "{i}Joon-ho adjusted his Christmas hat with a grimace.{/i}"

    joonho "Elves? Seriously?"

    narrator "{i}Maja, who was already up, practically bounced over to the bag of toys, her eyes wide with excitement.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 267.ogg"
    maja "Yehey! Presents for the kids! Did you bring wrapping paper, Liang?"

    show maja xmas_normal

    show isagani xmas_smile

    isagani "Oh yeah. Father Alon told me that a week ago. I told him I was busy because I was hanging out with you guys."

    show isagani xmas_normal

    show white xmas_normal

    joonho "Noel told me on the phone yesterday."

    show liang santa_laughing

    liang "You should’ve seen the look on Joon-ho’s face! He was like: “We need to go get presents quickly! What about the children?”"

    show white xmas_blush

    joonho "H-Hey! I never said that!"

    show white xmas_normal

    show liang santa_normal

    narrator "{i}I glanced outside the window as they spoke. The storm raged on, even stronger now. The rain slammed against the glass in thick sheets, and the wind howled like a living, angry force.{/i}"

    show maja xmas_smile

    narrator "{i}I looked back, Maja was already knee-deep in the bag, pulling out different colorful presents to inspect them. Isagani was beside her,{/i}"

    narrator "{i}Liang, meanwhile, had set up a small station on the coffee table, filled with wrapping paper, tape, and ribbons, getting ready to turn us all into a wrapping crew.{/i}"

    show liang santa_laughing

    liang "Ho ho ho! Time to get to work, my elves! We need to save Christmas!"

    narrator "{i}Liang tossed a roll of Christmas-themed wrapping paper at Joon-ho, who barely caught it with a grumble. He fumbled with the wrapping paper.{/i}"

    show white xmas_angry

    joonho "You’re enjoying this way too much"

    show liang santa_happy

    liang "You love it. Don’t deny it, boss Joonie."

    joonho "I deny everything."

    show white xmas_normal

    show chace xmas_normal at left with dissolve

    chace "Sure. If it’s for the kids, I guess."

    show chace xmas_smile

    narrator "{i}The sound of laughter and paper rustling filled the room, as we began wrapping presents in the warm glow of the hotel lights.{/i}"

    show isagani xmas_smile

    show maja xmas_happy

    narrator "{i}Isagani, who had finished his pushups, joined in with a playful grin, helping Maja wrap a particularly large gift.{/i}"

    narrator "{i}I grabbed a present from the pile and tried my hand at wrapping, though I was nowhere near as good as Liang, whose gifts were perfect, with every corner creased just right.{/i}"

    show chace xmas_normal

    chace "Do you ever mess up?"

    show liang santa_happy

    liang "Not when Christmas spirit is on the line!"

    narrator "{i}Liang responded with a wink, tying a neat bow around the gift. He grabbed another present and a new Christmas wrapper and began wrapping.{/i}"

    stop music fadeout 1.0

    play music boracay_beach_xmas

    show maja xmas_normal

    show isagani xmas_normal

    show liang santa_normal

    narrator "{i}As we continued working, the wind outside seemed to pick up even more, shaking the windows. The storm was relentless, and I couldn’t help but wonder if we’d be able to make it to the outreach event later.{/i}"

    show chace xmas_scared

    narrator "{i}Outreach? At this storm?{/i}"

    chace "I just hope this storm lets up."

    narrator "{i}I said quietly to Isagani, who was sitting beside me now, fiddling with a piece of ribbon.{/i}"

    show isagani xmas_angry

    isagani "How the hell do you even tie this thing? Pft…"

    show isagani xmas_normal

    show chace xmas_normal

    isagani "Oh yeah. I do hope it lets up soon. The kids are counting on us."

    show liang santa_happy

    narrator "{i}As we wrapped the last of the presents, Liang suddenly paused and grinned mischievously.{/i}"

    liang "You know what would make this even better?"

    narrator "{i}We raised our eyebrows, waiting for his grand reveal.{/i}"

    liang "We should all wear Christmas outfits. Like Joon-ho and me!"

    show white xmas_angry

    narrator "{i}He waved his hand toward Joon-ho, who was still sporting his Christmas hat and scowling like the world’s grumpiest Santa’s helper.{/i}"

    joonho "Please don’t make me the example."

    show white xmas_normal

    narrator "{i}But Liang was already pulling out a variety of festive hats, tops, and accessories from his seemingly endless supply of Christmas gear. He tossed a red Santa hat to me, a candy cane headband to Maja, and an elf hat to Isagani.{/i}"

    liang "Come on! If we’re going to do this outreach properly, we have to look the part!"

    show maja xmas_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 268.ogg"
    maja "Omg! I wanna dress up in a Christmas dress!"

    show isagani xmas_happy

    isagani "An elf? Really? A big guy like me as a Christmas elf? Hahaha! Sign me up!"

    show chace xmas_shy

    chace "This early, Liang? Are you sure?"

    show isagani xmas_normal

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 269.ogg"
    maja "The spirit of the holidays depends on us, kuya."

    isagani "We need to show kids the true meaning of Christmas!!"

    show liang santa_laughing

    liang "Absolutely positive! Now let’s save the Christmas spirit!"

    show chace xmas_shocked

    chace "Eh… what are you guys talking about?"

    show white xmas_angry

    joonho "I’m already regretting this."

    show white xmas_normal

    show chace xmas_smile

    show maja xmas_smile

    narrator "{i}We all changed into the Christmas outfits. Even I had to admit, there was something endearing about it. The goofy hats, the bright red and green colors—it was hard not to smile.{/i}"

    narrator "{i}Once we were all decked out in festive attire, Liang brought back another toy bag.{/i}"

    show liang santa_laughing

    liang "Ho ho ho! Who’s been a good little boy or girl?"

    show maja xmas_happy

    narrator "{i}Maja couldn’t stop laughing, clutching her sides as Liang exaggeratedly pretended to give each of us a wrapped gift.{/i}"

    liang "Now elves, let’s all work together! Santa’s Workshop is now in session!"

    show maja xmas_normal

    show chace xmas_normal

    show liang santa_normal

    narrator "{i}We all did our best to make sure we wrapped each gift. Every toy, every book, school supply was wrapped in a holiday Christmas wrapper and a sticker. Don’t forget a bow on top! {/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 39 at truecenter 
    with dissolve
    pause

    narrator "{i}But just as we thought we were finished with the presents, Liang brought back another bag of toys. And then another. And another.{/i}"

    chace "Are you kidding me? How many presents are there?"

    isagani "At this point, I’m starting to think we’ll never see the end of them."

    liang "Santa’s workshop never closes… We’ll get through this, my elves!"

    narrator "{i}After what felt like an eternity of wrapping presents, we finally collapsed onto the couch, panting slightly from all the work.{/i}"

    narrator "{i}The room looked like a Christmas explosion—presents stacked high, wrapping paper strewn about, and ribbons covering nearly every surface – my laptop, my duffel bag, even our bed.{/i}"

    hide white_overlay
    hide 39
    with dissolve
    window show

    show chace xmas_normal

    chace "What time is the outreach supposed to start anyway?"

    show liang santa_happy

    liang "Ho ho ho! It starts at 10 a.m. And the time now is… 6:45 a.m. Plenty of time to get ready!"

    show chace xmas_shocked

    chace "T-Ten?! And we still have more to wrap?"

    show isagani xmas_sad

    isagani "He’s right, Liang. There’s a lot of presents remaining. Where did we even get all of this?"

    show liang santa_happy

    liang "Well… It’s Joon-ho’s fault!"

    show white xmas_shy

    joonho "H-Hey! It was your idea to dress up as Santa in the first place…"

    liang "Oh no… you were the one who bought all of these toys, books and presents for the kids. You’re the reason we have so many!"

    show white xmas_blush

    show chace xmas_shocked

    show maja xmas_smile

    show isagani xmas_smile

    narrator "{i}There was a collective gasp as we all stared at Joon-ho in disbelief. Joon-ho turned even redder, looking away.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 270.ogg"
    maja "Joon-ho? Really? I thought it was you, Liang."

    liang "Nope. It was all Joon-ho. I was the one who bought the costumes though."

    show liang santa_laughing

    liang "Looks like Santa Joon-ho has been extra generous this year! Ho, ho, ho!"

    show white xmas_normal

    show white xmas_angry

    narrator "{i}Joon-ho scowled.{/i}"

    joonho "L-Let’s just do our best to wrap these presents, okay? For Christmas spirit…"

    show chace xmas_normal

    show isagani xmas_normal

    show maja xmas_normal

    show white xmas_normal

    show liang santa_normal

    call extra_merry_go_round from return_extra_merry_go_round

    narrator "{i}As we finished wrapping a significant portion of the Christmas presents, I looked at the remaining gifts.{/i}"

    stop music fadeout 1.0

    play music thunderstorm

    show liang santa_happy

    liang "How about we watch a holiday movie to get into the Christmas mood? You know, just to lighten up before the outreach?"

    chace "Well, I vote for any movie. I would really watch anything to be honest."

    show chace xmas_shy

    narrator "{i}Lies. I wanted to watch Gnome Alone. It’s a movie of a gnome left in their community during Christmas and he uses his inventions to defeat the bad guys. It’s pretty cool.{/i}"

    show chace xmas_normal

    narrator "{i}But I needed to finish wrapping these presents. This is for the orphanage Isagani and Maja went to. I want to contribute something. Anything.{/i}"

    show bg hotelRoom_lightsDimmed with dissolve

    narrator "{i}We dimmed the lights. We can’t watch it with the lights on, right?{/i}"

    show liang santa_laughing

    liang "Santa says we all need to watch Feng Shui 3: The Christmas Curse. Nothing says Christmas like a haunted Christmas tree, right? You know you want it."

    narrator "{i}I looked around at everyone. The idea of a movie sounded like the perfect thing to do while wrapping Christmas presents. Plus, we still had some time left.{/i}"

    show maja xmas_happy

    narrator "{i}Maja raised her hand. She is giddy with excitement.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 271.ogg"
    maja "I vote for Puso ng Pasko! I wanna see Jolegend Sleighdangal! It’s heartwarming and full of Filipino Christmas traditions. Plus, the ending always gets me."

    show isagani xmas_smile

    isagani "I vote for Four Sisters and a Christmas Ham! It’s a classic! You can’t go wrong with family drama!"

    show white xmas_blush

    narrator "{i}Joon-ho looked away, blushing.{/i}"

    joonho "There’s this movie. It’s called the Princess Switcheroo the Musical. I’m not really into that sort of thing anyway. Forget I said anything."

    show white xmas_normal

    show chace xmas_shocked

    show maja xmas_normal

    show isagani xmas_normal

    show liang santa_normal

    narrator "{i}Everyone turned to me for the final decision. Really? They’re leaving it up to me?{/i}"

    menu:
        "Four Sisters and a Christmas Ham":
            $isagani_rel+=1

            narrator "{i}I decide that we all watch Four Sisters and a Christmas Ham.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show 47 at truecenter 
            with dissolve
            pause
            
            narrator "{i}The film opens at a large family Christmas dinner, the family gathered around a big table covered with food. At the center sits the Christmas ham—glazed, shiny, and perfect. The siblings exchange looks as tension brews.{/i}"

            teddie "Let’s eat! I’ve been slaving over this ham for hours! Isn’t it beautiful?"

            bobbie "(sarcastic) Yes, Teddie, nothing like a store-bought ham to scream family love."

            narrator "{i}Teddie glares at Bobbie, but before they can start arguing, another sibling speaks up.{/i}"

            alexa "You know, this ham kind of looks like the one we had at Auntie Lydia's last year. What did you really slave over, Teddie?"

            narrator "It’s revealed that Teddie didn’t prepare the ham at all. It was pre-ordered, and the siblings start bickering about family affairs."

            bobbie "You always want to act like you're holding the family together, but you can’t even handle a Christmas ham!"

            teddie "I knew what I did was wrong! You don’t have to keep pointing it out again and again that I butchered the Christmas ham!"

            bobbie "See what happened, huh? Instead of us eating Christmas dinner, we don’t have the ham! What a stupid ham!"

            teddie "I know I’m wrong but I’m not stupid, Bobbie!"

            bobbie "I NEVER SAID YOU WERE STUPID! I JUST SAID THAT YOUR HAM IS STUPID!"

            teddie "You just said it!! You just said it!!"

            bobbie "If you would just let me finish, you guys won’t misinterpret what I’m saying!"

            alexa "STOP PLAYING SAFE AGAIN! Just because you went to New York and tasted Christmas ham there doesn’t mean that you’re better than us!"

            bobbie "Oh so this is about me now huh? Me and my ham?"

            teddie "Excuse me, Bobbie, you don't even live here anymore! Don’t come into my kitchen and criticize me—at least I’m trying to make Christmas special!"

            bobbie "Why me? Why are you acting like it’s all my fault? Why me? It’s not my fault that the Christmas ham is ruined!!"

            narrator "Eventually, the conflict reaches a heartwarming conclusion when the siblings realize that Christmas isn’t about perfection or material things (like ham) but about family, love, and making time for each other."

            teddie "Maaa…. I’m sorry maaaaa… When there was a Christmas ham shortage in Spain, I didn’t know what to do. I shouldn’t have put so much pressure on this dinner. What matters is that we’re all here together."

            bobbie "I’m sorry, Teddie. I’ve been so caught up in my career that I forgot what really matters. This ham brought us all together."

            narrator "The sisters all laugh and come together for a big group hug in front of the Christmas tree. And they lived happily ever after… OR DO THEY?"

            hide white_overlay
            hide 47 
            with dissolve

            show maja xmas_annoyed

            show chace xmas_normal

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 272.ogg"
            maja "Why are they all fighting over a piece of meat?"

            show maja xmas_normal

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 273.ogg"
            maja "Also, kuya, are people in the States that intelligent like Bobbie?"

            show chace xmas_shy

            chace "Um… Not all of them, no."

            joonho "I don’t get it. Why is the ham so important?"

            show isagani xmas_sad

            show liang santa_normal

            isagani "*crying* It’s not about the ham. It’s about the emotions the ham represents. You feel that ham. It’s… it’s such a masterpiece."

            liang "Bravo… Bravo… *crying*"

            show white xmas_angry

            joonho "Oh brother…"

            jump common10
        "Princess Switcheroo the Musical":
            $joonho_rel+=1

            narrator "{i}I decide that we all watch Princess Switcheroo the Musical.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show 48 at truecenter 
            with dissolve
            pause

            narrator "Inside a cozy, festive bakery in Chicago, there lived a baker named Gabriella and her assistant Zac."

            zac "WHAT TIME IS IT? It’s Christmas time!"

            gabriella "I know right? It’s totally FABULOUS!"

            zac "Alright, Gabriella. You need to focus. You’ve got a huge Christmas baking competition in Belgravy next week."

            zac "GET YOUR HEAD IN THE GAME, woman!"

            gabriella "I am focused, Zac. This isn’t just a baking competition, it's my dream Christmas escape."

            gabriella "I mean, look at this thing! A royal invitation to Belgravy! It's like winning a ticket to the ultimate Christmas musical!"

            zac "Amazing… You can do it."

            gabriella "It… It’s the START OF SOMETHING NEW. I can feel it."

            narrator "Gabriella arrives in Belgravy with Zac. They walk through the snowy, festive village with big Christmas trees everywhere."

            narrator "Suddenly, they run into Lady Vanessa, the Duchess of Montenegro—who looks exactly like Gabriella."

            gabriella "Whoa. It’s like looking in a Christmas mirror!"

            vanessa "Indeed! You… you look just like me. Except you’re not wearing a tiara. Or, uh, fancy shoes."

            vanessa " I’m the Duchess of Montenegro. I’m set to marry Prince Troy in two days, but… honestly, I’ve been having second thoughts."

            vanessa " I want to live a normal life, if only for a moment. I need to know what it’s like to just… bake cookies."

            gabriella "So you’re saying you wanna BREAK FREE?"

            vanessa " Yes! Yes! Exactly!"

            narrator "Gabriella and Lady Vanessa meet at a Christmas-y royal estate, sitting on a couch with hot cocoa and gingerbread men in hand."

            gabriella "So, you want to be me for two days, just enough time to avoid royal duties and avoid wedding pressure?"

            vanessa "Correct. And in return, you’ll live as me—just long enough for me to escape."

            gabriella "Yes, me too. l GOTTA GO MY OWN WAY."

            vanessa "Exactly."

            narrator "The switch happens. Gabriella, now playing Lady Vanessa, enters the palace kitchen. She’s clearly struggling to act like a Duchess, humming high school tunes while attempting to bake."

            prince_troy "My dear, should you be baking? The royal chefs can handle that, you know."

            gabriella "Oh, no worries! I, uh, prefer to WORK THIS OUT solo."

            prince_troy "You’re certainly in good spirits today. Normally, you’re more… reserved."

            gabriella "I don’t STICK TO THE STATUS QUO, Troy."

            prince_troy "Well, if you need anything, do let me know. Though, may I say, there’s something different about you today, Margaret."

            gabriella "Really, my prince?"

            prince_troy "BET ON IT."

            narrator "Vanessa, Zac, Gabriella, Prince Troy re all at the grand Christmas wedding in Montenegro, complete with festive décor. There’s a huge Christmas tree in the middle of the ballroom. Gabriella has a dance with Prince Troy."

            prince_troy "CAN I HAVE THIS DANCE, Lady Gabriella?"

            gabriella "You know, Troy, this is THE START OF SOMETHING NEW. Who knew I’d end up switching places with a Duchess and almost ruin a royal wedding?"

            vanessa "All’s well that ends well."

            all "WE’RE ALL IN THIS TOGETHER."

            hide white_overlay
            hide 48
            with dissolve

            show maja xmas_happy

            show chace xmas_normal

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 274.ogg"
            maja "Look at her! Isn’t she amazing? She’s so pretty!"

            show white xmas_blush

            joonho "Y-yeah. She’s… fine. I guess."

            show liang santa_laughing

            liang "Oh come on, admit it, Joon-ho! You have a crush on her!"

            show isagani xmas_smile

            isagani "Haha. You’re blushing, dude."

            show isagani xmas_normal

            show white xmas_shy

            joonho "What? No! She’s just... talented. That’s all!"

            jump common10
        "Puso of Christmas":
            $maja_rel+=1

            narrator "{i}I decide that we all watch Puso of Christmas starring Joylina Sleighdangal as Joyline.{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show 49 at truecenter 
            with dissolve
            pause
            
            narrator "Our story begins in a house covered in absurdly bright Christmas decorations, almost blinding. Joyline hums a ridiculous Christmas song while putting up the 10th Christmas tree in the house."

            marco "Joyline, what are you singing? Magandang Buhay?"

            joyline "Isn’t this just magical, Marco? Christmas is in the air! The lights! The love!"

            marco "Yeah, I can feel the electricity bill skyrocketing already."

            joyline "You're just being a Grinch! Christmas is about love, forgiveness, and gifts—LOTS of gifts! And… LOTS of Christmas lights!"

            marco "Doesn’t this feel a little… overkill? There’s too much lights!"

            joyline "Speaking of which, where is Ronnie with the decorations?"

            marco "Ronnie? You trusted Ronnie with something important? You know he once burned down a gingerbread house before even baking it"

            joyline "Nonsense! This year, he promised he'd be careful. I gave him a list. What could go wrong?"

            narrator "Suddenly, the door bursts open and Ronnie stumbles in with a massive box of tangled Christmas lights, a fake reindeer head, and something that's smoking for no reason."

            ronnie "Uh… So... remember how you said to get decorations? Turns out fire and tinsel don't mix. Who knew, right?"

            joyline "*cries* What have you done to Christmas?! Christmas is ruined!"

            ronnie "C’mon, don’t be like that. I tried my best!"

            marco "Joyline, calm down. Ronnie didn’t mean it!"

            narrator "They see an old Christmas ornament that looks suspiciously like a voodoo doll."

            marco "I think this is the Ornament of Christmas Past. If we use it wisely, it will show us the true meaning of Christmas and bring harmony to the family."

            ronnie "But I’m pretty sure that thing cursed our cat last year."

            narrator "They all awkwardly hold hands. Suddenly, there's a gust of wind, and the room grows dark. The Ghost of Christmas Past appears!"

            ghost "What now? Can’t a ghost get some rest? I’ve been summoned like six times this week for family drama."

            joyline "Oh Spirit, we need your guidance to bring peace, love, and joy to this Christmas! What should we do?"

            ghost "Let me guess... too many decorations? Someone overspent on gifts? And that one— BLEW SOMETHING UP? I’m talking bout you Ronnie!"

            ronnie "Ahhhh!! Noooo!!! And Hey! It was only a small explosion this time."

            ghost "Listen, humans. Christmas isn’t about who has the best lights or who buys the most presents. It’s about… well, not stressing me out with your ridiculous requests."

            marco "Finally, some common sense around here! Hear that, Joyline? A ghost is making more sense than you!"

            ghost "Here's what you do—get rid of half these decorations, have a nice meal, and maybe don’t summon me every year."

            joyline "But... but what about the magic of Christmas?!"

            ghost "Just be with your family. That’s the magic. Now, if you’ll excuse me, I’m late for another haunting."

            narrator "Everyone is gathered around a simple Christmas tree now. There are fewer decorations, but the room is warm and cozy."

            narrator "Joyline discovers that they don’t need all those decorations."

            joyline "I guess… we didn’t need all those decorations after all. The Spirit was right."

            marco "Told you. Now pass me that eggnog before Ronnie sets it on fire."

            ronnie "Hey! Excuse me? I’m right over here!"

            narrator "Everyone laughs as they enjoy the peaceful Christmas evening. RONNIE sneezes, knocking over a candle. Everyone jumps."

            ronnie "Woopsie! Merry Christmas?"

            narrator "All’s well that ends well. And they all lived happily ever after… OR DO THEY?"

            hide white_overlay
            hide 49
            with dissolve

            show maja xmas_happy

            show chace xmas_smile

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 275.ogg"
            maja "OMG! That’s such a cute movie! So funny too!"

            show white xmas_angry

            narrator "{i}Joon-ho dramatically rolled his eyes.{/i}"

            joonho "I need something with more action next time."

            show liang santa_normal

            liang "Chace, we should’ve gone with Feng Shui 3: The Christmas Curse. At least there’s a killer tree in that one."

            show maja xmas_annoyed

            narrator "{i}Maja pointed a finger at Liang.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 276.ogg"
            maja "Hey! Liar! You were laughing too! Right, Isagani?"

            show isagani xmas_happy

            isagani "Hahaha. Sorry Maja. I fell asleep."

            jump common10
        "Feng Shui 3: The Christmas Curse":
            $noel_rel+=1
            $keef_rel+=1

            narrator "{i}I decided that we’d all settle in for Feng Shui 3: The Christmas Curse. Liang had been eager to watch it, so I figured—why not?{/i}"

            show white_overlay:
                alpha 0.0
                linear 0.2 alpha 0.5
            show 50 at truecenter 
            with dissolve
            pause

            narrator "{i}Besides, it seemed like just the kind of film mature guys would go for… or at least, I imagined Noel and Keef would have had a blast with it, too.{/i}"

            narrator "{i}Too bad they’re not here though.{/i}"

            narrator "The holidays are here once again, a time of joy, family… and deadly Christmas decorations."

            narrator "But for some, this season comes with a curse—an ancient curse that awakens every Christmas…"

            carlo "Great, another year, another set of decorations I have to put up. I swear, if it wasn’t for the family reunion, I’d skip this whole Christmas thing."

            narrator "Carlo picks up a beautiful parol that glows ominously red."

            stall_owner "That parol… is one of a kind. It’s said to be blessed."

            carlo "Blessed, huh? Does it make my mom stop nagging me? Or will it bring me a girlfriend?"

            stall_owner "Some say it grants wishes… but at a terrible price."

            carlo "Sure. Whatever. I’ll take it. How much?"

            stall_owner "Oh, you’ll pay… in time. Hahahaha!!"

            narrator "Carlo finishes setting up the decorations, including the giant Christmas tree in the living room. The parol now hangs by the window, glowing faintly."

            carlo "What the hell? Did I buy an earthquake parol?"

            ghost "YOU HAVE AWAKENED THE CURSE!"

            carlo "HOLY! NO!!!!"

            narrator "{i}The Christmas tree’s branches shoot out and start wrapping around Carlo’s legs. He desperately fights back, but the tree pulls him closer to its sharp pine needles.{/i}"

            ghost "The curse… This Christmas tree will rock you around…"

            carlo "Is this a joke?! A haunted Christmas tree?! What’s next, killer ham?!"

            narrator "{i}A giant Christmas ham on the counter started to bubble and growl. The ham starts twitching, and it begins to sprout teeth and legs. It leaps off the counter, making its way toward Carlo.{/i}"

            carlo "This is not how I’m going out! I won’t be taken down by a damn tree!"

            narrator "{i}He grabs a Christmas star topper from the ground and stabs the tree’s trunk. The tree howls in pain, but its grip only tightens.{/i}"

            carlo "I should’ve just bought a plastic tree!"

            narrator "{i}Just as Carlo is about to be crushed, the Christmas ham charges into the room, growling ferociously. It leaps at him, but he dodges, and the ham crashes into the tree, knocking it over.{/i}"

            narrator "{i}The tree releases him, groaning. Carlo conveniently sees a sword lying on the floor!{/i}"

            carlo "Alright, Christmas hammy, time to carve you up!"

            ghost "You… will… never… be free… the curse… is eternal…"

            carlo "HADOUK- Wait, wrong show. HASAK- Wrong… Never mind. HAYAAAA!!"

            narrator "With one final slash, the ham explodes into a mess of meat and glaze, covering Carlo in Christmas dinner leftovers."

            carlo "I’m never eating ham again."

            narrator "Exhausted, Carlo collapses onto the couch. The tree is down, the ham is cooked, and the parol still glows menacingly. What will Carlo do?"

            carlo "Okay… so the tree tried to kill me. The ham tried to kill me. What’s next? The parol gonna come to life too?"

            narrator "{i}Suddenly, the parol begins to spin, faster and faster. It shoots off the wall and flies toward Carlo, glowing like a burning star.{/i}"

            ghost "You like that? RAPID SPIN ATTACK!"

            carlo "ARE YOU KIDDING ME!?"

            narrator "{i}Carlo grabs a nearby broom and swings it at the parol. The broom cracks against it, but the parol keeps spinning. Carlo leaps behind the couch as the parol smashes into the wall, leaving a smoking crater.{/i}"

            carlo "Sorry, but the only stars I like the ones you put on top of Christmas trees!"

            narrator "{i}The parol spins back around, but just as it’s about to strike, Carlo snatches a bucket of holy water from his aunt’s altar. He throws the water at the parol, and it instantly bursts into flames, screeching like a banshee.{/i}"

            ghost "Ahhhhhh!!!!"

            carlo "Take that, you glowing death frisbee."

            ghost "I’ll be BACK! I would have gotten away with it if it wasn’t for you! Ahhh!!"

            narrator "Carlo learned that in a town where Christmas brings more than just gifts, beware the cursed decorations… for they might just be the last thing you unwrap."

            narrator "And they lived happily ever after… OR DO THEY?"

            narrator "THE END. BWAHAHAHA."

            hide white_overlay
            hide 50 
            with dissolve

            show liang santa_laughing

            show chace xmas_shocked

            liang "See? This is what Christmas is all about! A cursed parol and a killer ham. Iconic"

            narrator "{i}Isagani stares at the screen in disbelief.{/i}"

            show isagani xmas_angry

            isagani "That… was ridiculous. Why was the ham even cursed in the first place?!"

            chace "Is… that really what happens during Noche Buena?"

            show isagani xmas_normal

            show maja xmas_shy

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 277.ogg"
            maja "N-n-no…. T-That’s not really what happens in Noche Buena, kuya. The movie is just exaggerating…"

            show white xmas_smile

            joonho "The showdown with the Christmas tree was kind of epic… even if it made no sense."

            show chace xmas_smile

            narrator "{i}I roll my eyes at the whole thing, but deep down, I’m entertained.{/i}"

            jump common10

    label common10:
        show chace xmas_normal

        show isagani xmas_normal

        show maja xmas_normal

        show white xmas_normal

        show liang santa_normal

        narrator "{i}By the time we finished the movie, it was 8:50 AM—just enough time to rush through the remaining presents before the outreach at 10 AM.{/i}"

        show bg hotelRoom_lightsOn with dissolve

    narrator "{i}We quickly gathered everything together, stuffing the last few toys into bags, with Liang still wearing his Santa hat and taking every opportunity to act like Santa.{/i}"

    show chace xmas_scared

    narrator "{i}As we peered outside, the storm was still raging. The wind howled, rain came down in heavy sheets, and the sky was an ominous gray.{/i}"

    chace "We’re seriously heading out in this?"

    show maja xmas_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 278.ogg"
    maja "Kuya is right. The storm is practically pouring."

    show chace xmas_normal

    show liang santa_normal

    liang "You’re right. As much as I hate cancelling, the storm might make it hard for the kids to go."

    narrator "{i}I turned to Isagani, who immediately pulled out his phone.{/i}"

    isagani "Hold on, let me check with Noel."

    narrator "{i}After a few seconds, Noel picked up, his voice muffled by the storm on his end.{/i}"

    noel "Isagani? Hey bro. Yeah, the kids are here, but..."

    isagani "But what?"

    noel "Th-There’s a problem. The church we were going to use is flooded. The kids have nowhere to go."

    show isagani xmas_sad

    show liang santa_shocked

    show white xmas_sad

    show chace xmas_sad

    narrator "{i}I felt my heart sink. The thought of those kids waiting for the outreach, excited for a day of fun and gifts, only to be stranded in the storm with no shelter was heartbreaking.{/i}"

    chace "Wh-What are we supposed to do?"

    show chace xmas_normal

    show maja xmas_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 279.ogg"
    maja "I hope the kids are alright… I’m a little worried."

    show liang santa_normal

    liang "Can the kids be escorted back to their homes? Maybe we-"

    show maja xmas_normal

    narrator "{i}Joon-ho suddenly began speaking into his phone with an air of authority that caught me off guard.{/i}"

    show white xmas_normal

    joonho "Yes, this is Hwang Joon-ho. The White Devil."

    joonho "We need the hotel’s help. The church for the outreach is flooded. Can we get a space for the kids? Something large enough to accommodate them—ballrooms, lounges, anything."

    show liang santa_shocked

    narrator "{i}Liang leaned in, whispering.{/i}"

    liang "I rarely see him this passionate. Don’t tell him I said this, okay?"

    show isagani xmas_normal

    isagani "Really? Damn. This must be getting to him."

    narrator "{i}I chuckled.{/i}"

    show white xmas_angry

    narrator "{i}Joon-ho paused, listening to the person on the other end, then responded.{/i}"

    joonho "Yes, I know the weather’s bad, but this is for the children. I’m sure your hotel would love the publicity of helping orphans in need during a Christmas storm."

    narrator "{i}His pitch was solid, persuasive, and I could see the gears turning in his plan. Maybe this could work.{/i}"

    show white xmas_normal

    narrator "{i}After what felt like an eternity, Joon-ho gave a small nod.{/i}"

    show white xmas_smile

    joonho "Great. Thank you. We’ll be there shortly."

    narrator "{i}He hung up and turned to us, hands on his pockets.{/i}"

    show white xmas_normal

    joonho "The hotel’s giving us the closed off lounge. We need to get the kids here as soon as possible."

    narrator "{i}A collective sigh of relief went through the room. Isagani clasped Joon-ho’s shoulder.{/i}"

    show isagani xmas_smile

    isagani "Good job, man. You really came through."

    show maja xmas_happy

    show chace xmas_smile

    show liang santa_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 280.ogg"
    maja "Yes! We’re still doing this! Let’s go!"

    show bg hotel_reception with fade

    stop music fadeout 1.0

    play music boracay_beach_xmas

    narrator "{i}All the kids were picked up by the hotel staff in vans. The staff were handing out blankets and assuring them that we were taking them somewhere safe and dry.{/i}"

    narrator "{i}As the vans arrived back at the hotel, the doors slid open, and one by one, the kids began to step out. Their eyes grew wide as they saw the entrance of the hotel, the towering Christmas tree lit up in the lobby, and the decorations that sparkled under the soft lights.{/i}"

    narrator "{i}I stood by the entrance, watching in awe as child after child emerged.{/i}"

    show chace xmas_shocked

    chace "Wow. There… so many of them."

    show isagani xmas_smile

    isagani "Yeah. It’s like a whole village of them."

    narrator "{i}Just then, Maja ran past us, nearly tripping over herself in her excitement.{/i}"

    show maja xmas_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 281.ogg"
    maja "OMG they’re so adorable, guys!"

    narrator "{i}The receptionist bounced over to where a group of younger children stood, looking shyly around.{/i}"

    hide chace xmas_normal 
    hide isagani xmas_normal 
    hide liang santa_normal  
    hide maja xmas_normal
    hide white xmas_normal
    show recep_juan normal
    with dissolve

    show recep_juan smiling

    recep_juan "Hi there! Do you want to come inside? Come here! The party is this way!"

    show recep_juan normal

    hide recep_juan normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft 
    show liang santa_normal at midright 
    show maja xmas_normal at center 
    show white xmas_normal at right 
    with dissolve

    narrator "{i}Two little boys approached Isagani. One was in front of the other. The other was playing with the sleeve of his shirt.{/i}"

    little_b1 "Hey hey mister! Do you work out?"

    show isagani xmas_smile

    isagani "Yeah, buddy. Why do you ask?"

    little_b1 "This is me and my buddy Kevin. We want to work out but we not allowed in da gym."

    little_b2 "Yeah, mister. Can you help us? *sneeze*"

    show isagani xmas_happy

    isagani "Buddies, come on. Let’s go to the lounge. You’re too young to be bodybuilding."

    show maja xmas_smile

    narrator "{i}Isagani winked at me as he led them to the lounge to meet with the other kids. Maja giggled.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 282.ogg"
    maja "Bodybuilding? Oh god. They must have seen Father Alon bodybuilding."

    show maja xmas_normal

    show chace xmas_happy

    chace "Hahaha! Did Isagani pick it up from him?"

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 283.ogg"
    maja "You bet! Ever since, Father Alon would always bodybuild. He never changed."

    narrator "{i}A group of boys rushed over to where Isagani and I were standing. One of them, a scruffy-haired kid with a mischievous grin, tugged on Isagani’s shirt.{/i}"

    little_b3 "Are you the Santa guy?"

    show isagani xmas_shy

    isagani "Uh, not quite Santa. I’m… an elf! I’m here to help!"

    narrator "{i}The boy frowned slightly.{/i}"

    little_b3 "Do you give out presents?"

    show chace xmas_smile

    chace "Later! Yeah! We’ve got tons of toys for you guys today!"

    narrator "{i}The boy’s eyes widened, and he let out a little cheer with his friends before running to the lounge.{/i}"

    little_b3 "Yey! Guys, we’re gonna get presents!"

    narrator "{i}The other kids giggled nervously, some hiding behind each other, while others gave Maja a shy smile. A little girl with pigtails stepped forward and tugged on Maja’s dress.{/i}"

    little_g1 "Miss, can we really play with the toys?"

    show maja xmas_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 284.ogg"
    maja "Of course! But later, okay? Now you run along with your friends to the lobby, okay?"

    little_g1 "Okay, miss! By the way you’re so pretty!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 285.ogg"
    maja "Thank you! You as well!"

    narrator "{i}Another girl, a bit older, came up to me next, her long hair plastered to her face from the rain.{/i}"

    little_g2 "Do you have toys for the older kids too?"

    show chace xmas_smile

    chace "Oh of course! We didn’t forget you guys. Please head to the lounge."

    narrator "{i}Her lips twitched into a smile, and she gave me a quick nod before running to join her group.{/i}"

    narrator "{i}The energy in the room was infectious. All around us, kids were really energetic. Like. REALLY energetic. They were acting like the storm outside didn’t exist.{/i}"

    play sound thunder

    little_b2 "Thank you! I’ll go now. See you later!"

    show maja xmas_normal

    show chace xmas_normal

    show isagani xmas_smile

    narrator "{i}Isagani finished talking to a kid. The kid smiles and gives Isagani a hug before going back. I nudged his arm lightly. He smiles at me.{/i}"

    show chace xmas_smile

    chace "You’re good with kids."

    show isagani xmas_shy

    isagani "I think they’re rubbing off on me. I’m not as good as your sister though."

    show isagani xmas_normal

    show chace xmas_shy

    chace "I’d say you’re both pretty good. Me on the other hand, sheesh."

    narrator "{i}We both laughed before turning our attention to Maja, who was bouncing from one group of kids to another, engaging them in animated conversation.{/i}"

    narrator "{i}On particular kid, tugged at her dress.{/i}"

    little_g1 "Is the lady from Dragon’s Heart coming, miss?"

    show maja xmas_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 286.ogg"
    maja "Dragon’s Heart? What do you mean?"

    little_b1 "We can’t wait to see some action!"

    little_b3 "I don’t really know that game. Can you tell me about it?"

    little_g2 "I don’t know either but I bet they’re gonna look so good!"

    narrator "{i}I blinked. Oh, right. The cosplayers. The outreach had been planning to bring in a few actors cosplaying the characters from the Dragon’s Heart universe to entertain the kids.{/i}"

    show liang santa_normal

    show chace xmas_normal

    liang "Guys, we need to come quick. Father Alon wants to talk to us."

    stop music fadeout 1.0

    play music fatherAlon_reveal

    narrator "{i}Father Alon was standing by the window a little off to the side. His brows were furrowed. His hands clutched together as if he were deep in prayer.{/i}"

    narrator "{i}Liang, Joon-ho, Maja, Isagani, and I could feel the tension even from afar.{/i}"

    show chace xmas_sad

    chace "Father, are you alright?"

    narrator "{i}Father Alon sighed, glancing out the window where the storm continued to rage, sheets of rain pounding against the glass.{/i}"

    show chace xmas_normal at left_1
    show isagani xmas_normal at left_2
    show liang santa_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja xmas_normal at Position(xcenter=0.55, yalign=1.0) 
    show white xmas_normal at right_2
    show alon C_sad at Position(xcenter=0.90, yalign=1.0) 
    with dissolve

    alon "I’m worried about the church. It’s flooded, and some of the windows are broken. I don’t know how we’ll manage."

    alon "We have a midnight mass tomorrow night. I don’t know how-"

    show isagani xmas_sad

    isagani "Noel is handling the situation with the church, Father. If there’s any damage, he’ll take care of it. And as for the Mass, I’m sure we’ll find a way. People will understand—it’s a storm, after all."

    joonho "Proverbs 3:5-6, Father. Trust in the Lord with all your heart and lean not on your own understanding. We can take care of the Mass tomorrow. We need to focus on the kids first."

    narrator "{i}Father Alon paused, visibly taking in Joon-ho’s words. He sighed.{/i}"

    alon "Thank you, Joon-ho. You’re right. The kids come in first."

    show liang santa_happy

    liang "Don’t worry about the food, Father. Perla’s on top of the food. She’ll be here in an hour with everything ready for the kids. There’ll be enough food to feed an army"

    show alon C_normal at Position(xcenter=0.90, yalign=1.0)

    alon "Thank you. I appreciate it. But there’s one more thing that’s missing."

    show chace xmas_normal

    chace "Hmm? And that is?"

    alon "The performers. It’s the cosplayers, the entertainment for the children. They’ve been so excited. And the donors… their kids were supposed to be here too, to see the cosplay production."

    stop music fadeout 1.0

    show maja xmas_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 287.ogg"
    maja "The donor’s kids, Father? Why are they here?"

    alon "Oh. Speaking of which, here they come."

    narrator "{i}A sudden buzz rippled through the hotel staff. We turned to see two well-dressed children walking into the lobby, their entourage of bodyguards and personal assistants trailing behind them.{/i}"

    play music don_and_donya

    narrator "{i}I blinked in surprise as they came closer. Judging from what they were wearing and their entourage, these were no ordinary kids.{/i}"

    show isagani xmas_normal

    isagani "These are from two of the wealthiest families in the region. Why are they here, Father?"

    alon "Their parents thought it would be \"an educational experience\" for them to see a local outreach event—something that would help them \"connect with the less fortunate.\""

    show chace xmas_shocked

    chace "What? Umm… That’s great. I suppose. Did they really want to come though?"

    alon "They didn’t. They threw a tantrum. That’s why the donors’ opted for a performance of their kid’s choosing."

    show maja xmas_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 288.ogg"
    maja "Oh so the kids chose the game to be cosplayed?"

    narrator "{i}Father Alon nodded.{/i}"

    show isagani xmas_angry

    isagani "So the donors’ children had arrived to SOLELY watch the cosplay performance. Got it. Yikess."

    show white xmas_angry

    joonho "They don’t seem like the type of people that would love to donate to charity."

    narrator "{i}That’s rich coming from you, Joon-ho.{/i}"

    narrator "{i}Father Alon pointed at the girl with the diamond tiara and dressed in all pink.{/i}"

    show alon C_smirk

    alon "That’s Princess Payapa Pamplona from the Pamplona family. She is a little bit of a diva. She often gives a side-eye to people she deems beneath her status."

    show maja xmas_annoyed

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 289.ogg"
    maja "Ugh. Really? I really hate girls like that."

    show alon C_normal

    narrator "{i}Father Alon pointed at the boy wearing a well-tailored suit. He carried a leather-bound notebook in his hand.{/i}"

    alon "Then there’s Stanislaw Manansala of the Manansala family. He’s a little… precocious for his age. He can come across as slightly arrogant, often using big words that leave other people confused."

    alon "He sees himself as a future world leader."

    hide alon C_normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show isagani xmas_smile

    isagani "Hmm… Doesn’t seem to bad. Maybe we can go greet them."

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 290.ogg"
    maja "Surely they’ll understand, right? They look cute."

    show liang santa_normal

    liang "I… don’t really know about that Maja. We’ll see."

    narrator "{i}As we gathered around to greet them, Princess Payapa tilted her head slightly and asked in a surprisingly mature tone.{/i}"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    princess "Will the performers be arriving soon? My father told me this would be the highlight of the day"

    show stanislaw bored

    narrator "{i}Stanislaw looked around, his eyes scanning the hotel lobby with mild disinterest.{/i}"

    stanislaw "I hope there are intellectually stimulating activities planned for today. I was not informed of any significant educational benefits from this outing."

    show stanislaw normal
    
    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve
    
    narrator "{i}Liang furrowed his brows. He then motioned us to come over.{/i}"

    liang "Guys, come along with me!"

    show bg hotel_lounge with fade

    stop music fadeout 1.0

    play music stanislaw_manansala

    narrator "{i}Before I could even think of backing out, Maja was already pulling me and Isagani toward the makeshift stage area. Liang was close behind.{/i}"

    narrator "{i}As Liang adjusted his Santa hat and waved a bag of fake presents, Maja took the lead as one of Santa’s helpers, twirling.{/i}"

    show liang santa_laughing

    liang "Ho ho ho! Hit it Joon-ho!"

    show white xmas_angry

    joonho "Fine…"

    show liang santa_happy

    show white xmas_normal

    liang "Jolly old St. Nicholas, lean your ear this way. Don't you tell a single soul what I'm going to say."

    narrator "{i}He pranced around with exaggerated steps, pretending to hand out invisible presents to the kids.{/i}"

    show isagani xmas_smile

    narrator "{i}Isagani spun in a circle beside me, grinning widely as he danced as Santa’s helper, while Maja did lots of twirls.{/i}"

    show maja xmas_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 291.ogg"
    maja "Join in, kuya!"

    narrator "{i}My feet tapped clumsily, and my arms waved in a clunky rhythm, but it was fun. Really fun.{/i}"

    show isagani xmas_normal

    narrator "{i}I exchanged a glance with Isagani, who shrugged and followed along, moving in sync with Maja’s steps. I couldn’t help but laugh at how ridiculous we all looked.{/i}"

    show liang santa_laughing

    show chace xmas_smile

    liang "Christmas Eve is coming soon now, you dear old man! Whisper what you'll bring to me, tell me if you caaaan!"

    narrator "{i}I glanced over at our \"audience,\" some of the kids are joining us in the dance.{/i}"

    little_b1 "Yeeeyy!!"

    little_g2 "This is so fun!!"

    little_b1 "Join us, ate!"

    little_g2 "Okay fine!"

    little_b1 "Christmas is so fun!"

    narrator "{i}But… some of the kids. Well, the donor’s kids obviously didn’t like it.{/i}"

    narrator "{i}Stanislaw Manansala stood there, arms crossed, looking thoroughly unimpressed. His sharp eyes followed our every move, but there wasn’t an ounce of joy on his face.{/i}"

    narrator "{i}His lips curled in disapproval as he adjusted his bow tie.{/i}"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess mean at left
    show stanislaw normal at right
    with dissolve

    show stanislaw bored

    stanislaw "My parents said there would be professionals. This is not what I expected."

    show stanislaw normal

    narrator "{i}Meanwhile, Princess Payapa Pamplona, who had sat down on a nearby cushioned chair, raised an eyebrow as if we were putting on the worst performance of the century.{/i}"

    narrator "{i}Her face was scrunched up in clear annoyance.{/i}"

    princess "This is… quite beneath me."

    hide princess mean
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    narrator "{i}Liang, not missing a beat, strode over to the two rich kids and crouched down, putting on his best Santa voice.{/i}"

    show liang santa_laughing

    show maja xmas_smile

    liang "Ho ho ho! Santa’s helpers are here to spread Christmas cheer, kids!"

    narrator "{i}Liang pulled out a small box filled with a collection of colorful pens with a festive topper. Some have Santa Claus, others have Christmas trees, and some feature reindeer or snowmen. {/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 40_5 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 40_5 
    with dissolve
    window show

    narrator "{i}We each take one and give it to the kids as we are dancing.{/i}"

    show chace xmas_happy

    chace "One pen for you! One pen for you! Ho ho ho!"

    little_b3 "Thank you! Wow I got Santa!"

    little_g2 "I got a reindeer!"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    narrator "{i}Stanislaw rolled his eyes.{/i}"

    stanislaw "I’m twelve, not six."

    narrator "{i}Princess Payapa sighed dramatically, crossing her legs as she turned away from Liang.{/i}"

    princess "Father promised something… more sophisticated and professional looking."

    narrator "{i}At that moment, Stanislaw’s gaze shifted. His eyes widened slightly as he seemed to recognize Liang and Joon-ho.{/i}"

    stanislaw "Wait a second… I know who you two are."

    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show liang santa_shocked

    liang "You do? From our vids?"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    stanislaw "Yeah, my mom and dad don’t let me watch them. They say your stunts are way too dangerous. But I sneak in a few sometimes."

    narrator "{i}He narrowed his eyes at Joon-ho, who was leaning against the wall.{/i}"

    stanislaw "And you… you’re the White Devil, right?"

    narrator "{i}Joon-ho glanced at Stanislaw and gave a slow nod, the Christmas hat Liang had forced him to wear slightly askew on his head.{/i}"

    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show white xmas_shy

    joonho "Yeah, that’s me."

    stop music fadeout 1.0

    play music thunderstorm

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    narrator "{i}Princess Payapa perked up slightly at this new information but still looked unimpressed by our little dance.{/i}"

    princess "Really? That’s amazing. But still, are you going to do something cool now, or is this just it? Where are the performers?"

    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show chace xmas_smile

    chace "Hey, it’s the thought that counts, right? We’re just warming up!"

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 292.ogg"
    maja "Besides, we’re just warming up!"

    show chace xmas_normal

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    princess "Meh! We want the real performers!"

    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show isagani xmas_sad

    isagani "I hate to break it to you guys but the Dragon’s Heart cosplayers won’t be able to make it because of the storm… We would love to-"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    show stanislaw bored

    stanislaw "How disappointing. One would think that such performers could prepare for adverse weather conditions."

    show princess mean

    princess "Don’t they have understudies or something? I can’t. I just can’t."

    show stanislaw normal
    show princess normal

    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 293.ogg"
    maja "What about dancing with us? Don’t you wanna dance?"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    narrator "{i}Princess Payapa didn’t even look up from her fingernails.{/i}"

    princess "I don’t do dances."

    hide princess normal
    hide stanislaw normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    show isagani xmas_smile

    isagani "What about you, little boy? Why don’t you try joining us in the dance? Or are you too cool for a Christmas dance?"

    hide chace xmas_normal 
    hide isagani xmas_normal
    hide liang santa_normal
    hide maja xmas_normal 
    hide white xmas_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    narrator "{i}Stanislaw scowled.{/i}"

    stanislaw "Way too cool…"

    narrator "{i}Father Alon approached, trying to calm the situation.{/i}"

    show alon C_normal at center with dissolve

    alon "Children, please understand. The storm has made it very difficult for the performers to get here. We’re doing everything we can to make this a memorable Christmas for you."

    princess "I just hope it gets better. This is not what we were promised."

    hide princess normal
    hide stanislaw normal
    hide alon C_normal
    show chace xmas_normal at left
    show isagani xmas_normal at midleft
    show liang santa_normal at center
    show maja xmas_normal at midright
    show white xmas_normal at right
    with dissolve

    narrator "{i}Isagani sidled up next to me and winced.{/i}"

    show isagani xmas_sad

    isagani "Well… At least we tried."

    show white xmas_angry

    show liang santa_angry

    joonho "These kids are hard to deal with."

    show maja xmas_sad

    show chace xmas_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 294.ogg"
    maja "If we don’t do something soon we’ll… I don’t know…"

    show chace xmas_normal at left_1
    show isagani xmas_normal at left_2
    show liang santa_normal at left_3
    show maja xmas_normal at right_1
    show white xmas_normal at right_2
    show noel at right_3
    with dissolve

    narrator "{i}Noel came bursting into the room, lugging a large cardboard box with him. His cheeks were flushed from the effort, but his excitement was clear.{/i}"

    noel "Guys! Look what I found at the church! It was tucked away in the storage room."

    narrator "{i}Liang, still in full Santa mode, strode over to the box.{/i}"

    show liang santa_shocked

    liang "Hey… What’s in there?"

    narrator "{i}He leaned over the edge of the box to peer inside. He blinked a couple of times and then grinned mischievously.{/i}"

    show liang santa_happy

    liang "Oh, you're gonna love this. Let’s go to your room, Isagani my bro."

    show isagani xmas_angry

    isagani "Our room? Wait… Hey!"

    stop music fadeout 1.0

    show bg hotelRoom_lightsOn with dissolve

    play music chilling

    narrator "{i}Liang and the others made their way over to our room. I opened the door with our room key. Strips of holiday gift wrapper are still on the floor.{/i}"

    show noel confused

    noel "Jesus. What happened here, guys?"

    show white xmas_smile

    show isagani xmas_normal

    joonho "A murder."

    noel "S-Seriously? For real?"

    show noel

    show white xmas_angry

    joonho "Kidding. Honestly, Liang. I’m out. If you want me to dress up in some character, I’m out."

    show maja xmas_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 295.ogg"
    maja "Really, Joon-ho? That’s too bad."

    narrator "{i}One by one, Liang began pulling out elaborate costumes—intricate armor, flowing capes, and colorful tunics, all looking remarkably familiar.{/i}"

    show chace xmas_normal

    chace "I think I’ve seen those in a poster before…"

    show maja xmas_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 296.ogg"
    maja "AAHHH!!! OH MY GOSHHH!! These are all from Dragon’s Heart!"

    show white xmas_shy

    joonho "Dragon’s Heart? Actual cosplay?"

    show isagani xmas_smile

    isagani "Hmm… I could recognize some of it. This is definitely Dorian’s pants."

    show liang santa_normal

    liang "How did these end up at the church, Noel?"

    noel "Apparently, the cosplayers had a stash of their costumes stored here after the last charity event. They must’ve forgotten to pick them up."

    noel "They were supposed to wear them for today’s outreach, but because of the storm, that won’t be happening."

    narrator "{i}Liang’s grin widened.{/i}"

    show liang santa_happy

    liang "Perfect! Looks like we’ll be taking over as the Dragon’s Heart characters for the kids."

    show chace xmas_shy

    chace "Uh, I don’t know much about Dragon’s Heart, but I know Niko. The guy who turns into animals? People always say I sound just like him."

    noel "Yeah... no, you don’t. At all. Just... no."

    narrator "{i}Maja leaned over to check the costumes, a look of surprise crossing her face.{/i}"

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 297.ogg"
    maja "Wait, these are really detailed. Wow, they look exactly like the ones in the game!"

    narrator "{i}She takes a flower crown and twirls it around her finger. She trailed off, catching Joon-ho’s eyes as he smirked at her. She blushed.{/i}"

    show maja xmas_blush

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 298.ogg"
    maja "W-What, Joon-ho? I-Is there something on my face?"

    show white xmas_shy

    joonho "I told you I was out… But, okay, fine. I am a fan too."

    show maja xmas_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 299.ogg"
    maja "Really? You’re in?"

    show white xmas_blush

    narrator "{i}Joon-ho blushed and grumbled under his breath.{/i}"

    joonho "Don’t get any ideas. It’s just for the kids."

    show white xmas_normal

    narrator "{i}Liang suddenly began handing out costumes. He quickly hands me an old wrapped-up costume and tells us to quickly change.{/i}"

    show liang santa_happy

    show chace xmas_normal

    show isagani xmas_normal

    liang "Guys, please get changed immediately. The kids are probably getting restless out there—and you know how kids are when they get bored."

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 300.ogg"
    maja "I’m going to change in the bathroom. You boys better be ready, okay?"

    hide maja xmas_normal with dissolve

    narrator "{i}Liang quickly took his shirt off and fumbling with the costumes.{/i}"

    show liang santa_normal

    liang "Yuxuan… Yuxuan… where is it?"

    narrator "{i}Noel, already in the process of unbuttoning his shirt, chuckled.{/i}"

    noel "You heard him, guys. Shirts off, costumes on. Let’s go!"

    narrator "{i}With a quick motion, he pulled his shirt over his head and reached for his costume.{/i}"

    narrator "{i}Joon-ho followed suit, pulling off his own coat and shirt. He tossed it aside and started sorting through his costume pieces, taking his time even in the rush.{/i}"

    show white xmas_smile

    joonho "I got Akira Fujiwara. Nice. Is it okay if I leave my shirt here, brother Isagani?"

    noel "Yeah. Mine too."

    show isagani xmas_smile

    isagani "Just leave them there."

    narrator "{i}Isagani nodded and began to unbutton his shirt too. He caught me glancing at him and gave a small grin.{/i}"

    isagani "You good?"

    show chace xmas_blush

    chace "Y-Yeah."

    narrator "{i}I clutched my own costume in one hand while trying to take my shirt off with the other.{/i}"

    narrator "{i}Wait… this isn’t Niko’s costume.{/i}"

    stop music fadeout 1.0

    play music dragon_heart_festival

    narrator "{i}After the change, I glance at myself in the mirror. Wow. I look… actually great. I feel like I was stepping out of a manga or comic book. I look at the others.{/i}"

    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show white cosplay_normal at right_2 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0) 
    with fade
    
    show chace cosplay_happy

    chace "Wow… We look… Amazing!"

    narrator "{i}Liang strides across the room confidently, fully in character.{/i}"

    liang "Gentlemen, and lady in the comfort room… Are we ready?"

    narrator "{i}He claps his hands.{/i}"

    show chace cosplay_normal

    liang "Okay, let’s go. Introductions in character. No half-efforts!"

    liang "I am Cheng Yuxuan, an inventor of great renown. I've contributed to the advancement of technology in various kingdoms."

    narrator "{i}He does a dignified pose with his hands.{/i}"

    liang "I am the pride of Tianho and a proud worshipper of the Prosperity Dragon! I am also the CEO of Cheng Industries. Pleased to meet your acquaintance."

    liang "Next!"

    narrator "{i}Joon-ho, meanwhile, is fussing with his costume. The princely robes seem to weigh him down.{/i}"

    joonho "Liang, are we really doing this? I can barely move in this thing."

    liang "My name is not Liang. I am Cheng Yuxuan, an inventor of great renown! Come on, get into it, Prince Akira!"

    joonho "Umm… My name is Prince Akira… from the Kingdom of Hinami."

    show chace cosplay_smile

    narrator "{i}He half-heartedly waves his hand as if trying to conjure water, but it only draws a chuckle from Isagani.{/i}"

    joonho "What are you laughing at, brother?"

    isagani "N-Nothing, brother pffftttt… *chuckles*"

    show chace cosplay_normal

    liang "What are you doing, Prince Akira?! He is not your brother! This man is Dorian Burnham!"

    narrator "{i}Isagani, as Dorian Burnham, takes center stage effortlessly. He clenches his fist, summoning an imaginary burst of draconic fire.{/i}"

    isagani "I am Dorian Burnham, the dragonborn. My flames will protect the innocent and cleanse the wicked!"

    show chace cosplay_happy

    narrator "{i}He swings his arms in a broad, theatrical gesture, looking every bit the part. If I didn’t know him better, I’d think he really believed in his character’s fire powers.{/i}"

    liang "Amazing! Next! Ma- I mean, Elias! You’re next!"

    show chace cosplay_smile

    narrator "{i}Except Maja isn’t paying attention at all. She’s off to the side, snapping selfies in her cosplay.{/i}"

    narrator "{i}I caught a glimpse of her phone as she held it up, adjusting the angle and lighting for what seemed like the hundredth time.{/i}"

    liang "Elias! Focus, girl!"

    hide chace cosplay_normal 
    hide isagani cosplay_normal
    hide liang cosplay_normal 
    hide white cosplay_normal 
    hide noel cosplay_normal 
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve
    
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 301.ogg"
    maja "Wait! Just a sec please! I need to find the right filter on this."

    liang "Elias… Come on. We can find the right filter later."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 302.ogg"
    maja "Okay fine, Liang."

    liang "In character, it’s Yuxuan. Don’t call me Liang."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 303.ogg"
    maja "Hello everyone! My name’s Elias. The daughter of Dorian! Hiya! And this is Tedda!"

    narrator "{i}She raises her stuffed toy at her right side.{/i}"

    narrator "{i}Noel steps forward, his stance rigid.{/i}"

    noel "I am Svante Nordstrom, a metal channeler from Mjoll. My father, the king, mistreated me. Now, I fight for my friends."

    show chace cosplay_shy

    narrator "{i}I swallow hard. It’s my turn. Before I speak, Liang suddenly interrupts.{/i}"

    liang "Alright, guys. I’m giving all of you one very important piece of advice—since we’ll be doing this impromptu, you need to be flexible."

    liang "Think on your feet. Don’t overthink the details—just embody your character’s core traits. Keep in mind the small details of the other characters as well."

    liang "Be confident, be decisive. And remember, improv is all about reacting to the moment. Don’t worry if it’s not perfect."

    narrator "{i}I glance down at my very detailed costume. I feel awkward about having to wing it.{/i}"

    show chace cosplay_sad

    chace "But I don’t really know this character yet. Sorry, Liang."

    liang "Oh… I’m sorry I haven’t told you who are yet… And don’t call me Liang! I’m Yuxuan!"

    show chace cosplay_blush

    liang "Brief rundown. Hyon Chung-hee is the emperor of Kyeongjang. He is a very powerful mind channeler and a deaf-mute. Moreover, he is Dorian’s canon love interest."

    show chace cosplay_shy

    chace "Okay umm… thank you… Yuxuan?"

    liang "Perfect!! Keep that up and we’ll nail this performance! Here’s a quick rundown of what’s going to happen at the performance."

    show chace cosplay_scared

    chace "Really? Wow! I’m so nervous! I really hope we nail this."

    liang "Also, one more thing…"

    show chace cosplay_shocked

    liang "WHY ARE YOU SPEAKING?! YOU’RE A DEAF-MUTE, REMEMBER?! WHY-"

    narrator "{i}Before I can say anything else, the receptionist appears at the door.{/i}"

    hide chace cosplay_normal 
    hide isagani cosplay_normal 
    hide liang cosplay_normal 
    hide maja cosplay_normal 
    hide white cosplay_normal
    hide noel cosplay_normal 
    show recep_juan normal
    with dissolve

    recep_juan "Excuse me, everyone. The kids are waiting in the lounge. It’s time."

    hide recep_juan normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_shy

    isagani "Well, here we go."

    narrator "{i}Isagani adjusts his costume one last time. Joon-ho fidgets with his robes, while Noel is already in full character as Svante Nordstrom, looking stoic and ready for whatever comes next.{/i}"

    narrator "{i}Maja, meanwhile, is finally putting away her phone, though I can see her glancing at it one last time.{/i}"

    show bg hotel_lounge with dissolve

    stop music fadeout 1.0

    play music yuxuan_theme

    show chace cosplay_smile

    narrator "{i}As the kids begin to notice us in our costumes, their faces light up.{/i}"

    narrator "{i}As we step further into the lounge, the eyes of the two donor kids widen with awe, and a hush falls over the room.{/i}"
    
    hide chace cosplay_normal at left_1
    hide isagani cosplay_normal at left_2
    hide liang cosplay_normal at left_3
    hide maja cosplay_normal at right_1
    hide white cosplay_normal at right_2
    hide noel cosplay_normal at right_3
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    narrator "{i}Princess Payapa Pamplona, clutches a plush dragon toy to her chest, her eyes widening with awe.{/i}"

    princess "Wow! The costumes are amazing! The performers are finally here!"

    narrator "{i}Stanislaw Manansala crosses his arms, looking us over with an attentive gaze. He looks like he’s analyzing our every move. He’s probably a superfan.{/i}"

    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve
    
    show chace cosplay_normal

    narrator "{i}Liang takes the lead, stepping forward with a grand gesture.{/i}"

    liang "Greetings, young ones! I am Cheng Yuxuan, the prosperous entrepreneur from Tianho! I am also the CEO and owner of Cheng Industries!"

    liang "I am also a worshipper of the Prosperity Dragon."

    hide chace cosplay_normal at left_1
    hide isagani cosplay_normal at left_2
    hide liang cosplay_normal at left_3
    hide maja cosplay_normal at right_1
    hide white cosplay_normal at right_2
    hide noel cosplay_normal at right_3
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    stanislaw "Interesting…"

    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    joonho "I am Akira Fujiwara, crown prince of the Hinami! My power over water allows me to bring harmony to our land."

    noel "I am Svante, an aldorith and ex-soldier of Mjoll."

    show chace cosplay_smile

    little_b1 "Wow! So cool!"

    show chace cosplay_shocked

    male_1 "I'm not so sure about that Svante guy… why is he all purple?"

    hide chace cosplay_normal at left_1
    hide isagani cosplay_normal at left_2
    hide liang cosplay_normal at left_3
    hide maja cosplay_normal at right_1
    hide white cosplay_normal at right_2
    hide noel cosplay_normal at right_3
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    stanislaw "*coughs* Adults really should stay out of the way and let us kids enjoy the cosplay show."

    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_happy

    narrator "{i}Maja steps up and does a cartwheel. She does a twirl, showing the stuffed toy on her side.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 304.ogg"
    maja "I’m Elias, the daughter of Dorian! And this is Tedda!"

    little_g1 "That’s me!"

    hide chace cosplay_normal at left_1
    hide isagani cosplay_normal at left_2
    hide liang cosplay_normal at left_3
    hide maja cosplay_normal at right_1
    hide white cosplay_normal at right_2
    hide noel cosplay_normal at right_3
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    princess "No! That’s me!"

    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_shy

    narrator "{i}The kids all look at me. It’s my turn to introduce myself.{/i}"

    menu:
        "Introduce yourself with a lot of energy. Go ALL OUT!":
            show chace cosplay_happy2

            narrator "{i}I decide to go all out with my introduction. With a big smile on my face, I take a big step forward, arms wide open. Here goes!{/i}"

            chace "Hey there, kids! I’m Hyon Chung-hee! The emperor of the hidden empire of Kyeongjang!"

            narrator "{i}I bounce on my feet, and do a little jig.{/i}"

            chace "My mind is always buzzing with ideas! You see, I’m here to protect all of my friends!"

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0)
            with dissolve
            
            jump common11
        "Be quiet":
            $acting+=1

            show chace cosplay_normal

            narrator "{i}I maintain silence. I nod at the kids.{/i}"

            chace "..."

            noel "..."

            narrator "{i}The other kids exchange puzzled glances.{/i}"

            little_b3 "What is he doing?"

            hide chace cosplay_normal at left_1
            hide isagani cosplay_normal at left_2
            hide liang cosplay_normal at left_3
            hide maja cosplay_normal at right_1
            hide white cosplay_normal at right_2
            hide noel cosplay_normal at right_3
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            stanislaw "He’s Hyon Chung-hee. That’s his character. Pay attention."

            princess "Omg he’s totally into character! I need to record this!"

            hide princess normal
            hide stanislaw normal
            show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0)
            with dissolve

            jump common11

    label common11:
        narrator "{i}Perla enters the scene, stepping into the role of the narrator. But instead of wearing something from Dragon's Heart, she’s dressed in a costume of Camilla from Reflection Link.{/i}"

        narrator "{i}Wait – This isn’t Reflection Link though! Didn’t she know this is supposed to be a Dragon’s Heart cosplay performance?{/i}"

        narrator "{i}Despite the mismatch, the kids don’t seem to care. They’re fully immersed in the experience, their attention fixed on Perla as she begins her narration.{/i}"

        show perla cosplay_happy

        perla "And so… our brave heroes walk through the great land of Tianho, where ancient powers dwell and untold adventures await!"

        narrator "{i}It throws me off though. I just played that game and wonder when this is gonna end so I can play Reflection Link again. I just wanna play it so bad. Ugh…{/i}"

        hide perla cosplay_normal
        show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
        show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
        show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
        show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
        show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
        show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
        with dissolve

        show chace cosplay_smile

        narrator "{i}I glance over at Isagani, and he catches my eye at the same moment. We both chuckle quietly, sharing the same thought: What is she wearing?{/i}"

        stop music fadeout 1.0

    play music hyon_chunghee_theme

    show chace cosplay_happy2

    narrator "{i}The kids lean in, hanging on her every word. Meanwhile, Isagani and I exchange another amused look, trying to stifle our grins as Perla continues narrating, oblivious to the fact that her costume doesn’t match the world we’re supposed to be in.{/i}"

    noel "So Lian- I mean Yuxuan, where are we headed?"

    liang "Anyway, we’re headed to the old ruins of Tianho! I heard that the Divine Weapon that we’re after is there!"

    joonho "Yes. The um… Divine Weapon is here somewhere."

    narrator "{i}While walking, I accidentally bump into Isagani as our paths cross. Our hands briefly rub against each other, sending a small shock through me, and I freeze.{/i}"

    little_b2 "Haha! They accidentally bump!"

    little_b1 "Shhh I’m trying to listen!"

    menu:
        "Hold his hand.":
            $acting+=1

            show chace cosplay_blush

            narrator "{i}I glance at Isagani, and without thinking too much, I let my fingers gently slip around his. He smiled at me and his hand tightened around mine.{/i}"

            isagani "I’m happy we get to share this moment, Chung. It means a lot."

            show chace cosplay_smile

            narrator "{i}I stay quiet, holding his gaze.{/i}"

            show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0)
            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            with dissolve

            show perla cosplay_happy

            perla "And so… in the heart of Tianho, a bond deepens between the paladin and the silent emperor. Of love."

            hide perla cosplay_normal
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            narrator "{i}Stanislaw’s eyes narrow, clearly invested in the play. Payapa, meanwhile, gasps softly, her smile growing wider.{/i}"

            little_b3 "Why are they holding hands? Aren’t they-"

            show princess mean

            princess "Shhhh shut up… You’re ruining the good part!"

            show princess normal

            hide princess normal
            hide stanislaw normal
            with dissolve

            jump common12
        "Turn it into a comedic awkward moment to entertain the kids.":
            show chace cosplay_shocked

            narrator "{i}The accidental touch catches me off guard, and instinctively, I pull my hand back.{/i}"

            chace "Bro, why are you touching my hand?!"

            narrator "{i}Isagani catches on to the humor immediately, his eyes widening in mock horror.{/i}"

            isagani "What? I didn’t mean to!"

            show chace cosplay_scared

            narrator "{i}I threw my hands up as if I’ve been caught in some great offense.{/i}"

            chace "Noooo!! This can’t be!"

            liang "Quiet down, you two! Let’s keep moving!"

            show chace cosplay_happy2

            little_b3 "Hahaha! Look at their faces!"

            little_g2 "Haha! I can’t! It’s so funny!"

            jump common12

    label common12:
        show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0)
        hide chace cosplay_normal 
        hide isagani cosplay_normal 
        hide liang cosplay_normal 
        hide maja cosplay_normal 
        hide white cosplay_normal 
        hide noel cosplay_normal 
        with dissolve

        show perla cosplay_happy

        perla "And so, our brave heroes make their way toward the ancient tomb, hidden beneath the ruins of Tianho! Where they will discover the huge secret!"

        hide perla cosplay_normal
        show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
        show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
        show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
        show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
        show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
        show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
        with dissolve

    noel "This might be where we will learn about the Tragedy of Tianho!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 305.ogg"
    maja "Daddy! Look at me!"

    show chace cosplay_happy

    narrator "{i}Maja suddenly performs an impressive backflip. The move is fluid and graceful, and the kids burst into applause, clearly thrilled by her performance.{/i}"

    joonho "Amazing moves, Elias!"

    narrator "{i}She’s doing amazing!{/i}"

    stop music fadeout 1.0

    play sound thunder

    hide chace cosplay_normal at left_1
    hide isagani cosplay_normal at left_2
    hide liang cosplay_normal at left_3
    hide maja cosplay_normal at right_1
    hide white cosplay_normal at right_2
    hide noel cosplay_normal at right_3
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    little_g1 "Aaahhh!!"

    princess "Wahhhh!!"

    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_shocked

    narrator "{i}A thunder crash echoes ominously through the room, causing everyone to freeze. Perla gasps dramatically, her eyes wide.{/i}"

    narrator "{i}Isagani, Maja, Noel and Liang looked shocked and scared.{/i}"

    liang "Prosperity Dragon save me! What was that? Dorian, help me!"

    show chace cosplay_normal

    menu:
        "Pretend you didn't hear the thunder.":
            $acting+=1

            narrator "{i}I act as if nothing unusual has happened.{/i}"

            narrator "{i}With a calm demeanor, I glance around the room, my expression completely unfazed, as though I hadn’t even heard the thunder.{/i}"

            narrator "{i}My gaze shifts to Isagani and Maja, but I remain silent.{/i}"

            hide chace cosplay_normal at left_1
            hide isagani cosplay_normal at left_2
            hide liang cosplay_normal at left_3
            hide maja cosplay_normal at right_1
            hide white cosplay_normal at right_2
            hide noel cosplay_normal at right_3
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            stanislaw "Wow, he’s so cool. He’s not even scared."

            little_b1 "But shouldn’t he hear it?"

            princess "But that’s his character!"

            stanislaw "You probably didn’t play the game. I’ll tell you all about it later."

            little_b2 "Oh okay. Hehe. I’m Jose!"

            stanislaw "I’m Stanislaw. Nice to meet you!"

            hide princess normal
            hide stanislaw normal
            with dissolve

            jump common13
        "Act all scared and surprised! Make it comedic for the kids.":

            show chace cosplay_scared

            narrator "{i}I decide to lean into the moment and act all scared and surprised. I jump back slightly, my eyes wide, and throw my hands up in terror.{/i}"

            narrator "{i}The kids, who had been caught off guard by the thunder, burst into laughter.{/i}"

            show chace cosplay_shocked

            chace "AHHH!! What was that?! Did you hear that? The tomb must be haunted!"

            little_b2 "Hahaha! Look at his face!"

            little_g1 "That’s so funny!"

            narrator "{i}I point to the kids.{/i}"

            show chace cosplay_angry

            chace "Was it you? Was it you?"

            show chace cosplay_happy2

            little_g2 "No!! It’s not me! Haha"

            little_b3 "It’s definitely not me!"

            jump common13
    
    label common13:
        show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0)
        hide chace cosplay_normal 
        hide isagani cosplay_normal 
        hide liang cosplay_normal 
        hide maja cosplay_normal 
        hide white cosplay_normal 
        hide noel cosplay_normal 
        with dissolve

        show perla cosplay_normal

        perla "And as the thunder rumbles, our heroes march onward, undeterred by the sounds of nature that seek to intimidate them!"

        narrator "{i}Perla, with renewed energy, raises her arms.{/i}"

        show perla cosplay_happy

        perla "Beneath the ruins of Tianho lies a labyrinth of ancient ruins—so vast, so deep, that no one has ever reached the bottom."

        show perla cosplay_normal

        perla "No hero has ventured this far, and none can know what dangers—what mysteries the Tetrad has prepared in the depths!"

        hide perla cosplay_normal
        show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
        show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
        show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
        show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
        show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
        show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
        with dissolve

        isagani "We must be getting close!"

        show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0)
        hide chace cosplay_normal 
        hide isagani cosplay_normal 
        hide liang cosplay_normal 
        hide maja cosplay_normal 
        hide white cosplay_normal 
        hide noel cosplay_normal 
        with dissolve

        show perla cosplay_surprised

        perla "The ground trembles beneath the group’s feet! A presence emerges, wings unfolding!"

        hide perla cosplay_normal
        show alon cosplay
        with dissolve

        narrator "{i}There’s a pause, and then the door swings open dramatically. Father Alon steps forward, decked out in cosplay.{/i}"

        window hide
        show white_overlay:
            alpha 0.0
            linear 0.2 alpha 0.5
        show 41 at truecenter 
        with dissolve
        pause
        hide white_overlay
        hide 41
        with dissolve
        window show

        narrator "{i}He’s shirtless, with intricately designed tattoos that stretch across his muscled chest and arms. The huge wings that adorn his back seem to glint in the light.{/i}"

        alon "Thy name is Magnus Wyndham... Doth thy courage falter?"

    hide alon cosplay
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_shocked

    noel "Magnus? We come searching for the Divine Weapon!"

    hide chace cosplay_normal 
    hide isagani cosplay_normal 
    hide liang cosplay_normal 
    hide maja cosplay_normal 
    hide white cosplay_normal 
    hide noel cosplay_normal 
    show alon cosplay
    with dissolve

    alon "You who dare to defile this sacred sanctity… Prepare to meet thine end!"

    hide alon cosplay
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_angry

    joonho "Back, foul creature!"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 306.ogg"
    maja "And there’s nothing you can do to stop us! Right, Tedda?"

    narrator "{i}They all strike a heroic pose, challenging the man.{/i}"

    menu:
        "Do a heroic pose. Bravely declare your intent to fight.":

            show chace cosplay_angry

            narrator "{i}I take a deep breath and step forward, pointing a finger at Father Alon.{/i}"

            chace "The emperor of Kyeongjang fears no challenge, no matter how powerful. We stand united against you!"

            chace "Magnus, I do not fear what lies beneath or your test of strength. We will fight to protect Tianho and its people!"

            little_b1 "Wow! Amazing!"

            show chace cosplay_happy

            narrator "{i}I do a high kick and the other kids cheer for me.{/i}"

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal
            with dissolve

            princess "A high kick? Ooh!"

            hide princess normal
            show alon cosplay
            with dissolve

            alon "So this is how it’s supposed to be? Prove your strength, emperor!"

            hide alon cosplay
            show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
            show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
            show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
            show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
            show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
            show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
            with dissolve

            show chace cosplay_sad

            liang "Wait… he’s not acting like himself! We need to rescue him by battling him!"

            jump common14
        "Stop the others. Something's not right.":
            $acting+=1

            show chace cosplay_normal

            narrator "{i}Instead of joining the others in their fighting stances, I stay still, my eyes narrowing as I gaze at Father Alon. I decide to play into his powers of telepathy.{/i}"

            narrator "{i}I raise a hand to warn the others.{/i}"

            little_g2 "What is he doing? Why is he not battling?"

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            princess "He’s seeing something wrong. Omg what is happening?"

            stanislaw "He’s reading his mind! He’s reading his mind, everyone!"

            hide princess normal
            hide stanislaw normal
            show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
            show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
            show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
            show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
            show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
            show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
            with dissolve

            jump common14
    
    label common14:
        show chace cosplay_sad at Position(xcenter=0.05, yalign=1.0)

        joonho "You’re right! An evil force is affecting his mind!"

        show chace cosplay_scared at Position(xcenter=0.05, yalign=1.0)

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 307.ogg"
        maja "We have to do something! Magnus might kill us if he isn’t saved!"

        narrator "{i}Dramatic music plays. Father Alon summons a powerful bolt of thunder to the stage, which happens to be a ribbon of yellow tint.{/i}"

    hide chace cosplay_normal 
    hide isagani cosplay_normal 
    hide liang cosplay_normal 
    hide maja cosplay_normal 
    hide white cosplay_normal 
    hide noel cosplay_normal 
    show alon cosplay
    with dissolve

    alon "Thou shalt leave this place! Or face thine wrath!"

    hide alon cosplay
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    isagani "Not until we get that Divine Weapon! Hyahhh!!"

    stop music fadeout 1.0

    play music dorian_theme

    show chace cosplay_smile

    narrator "{i}Isagani fires a bolt of draconic energy, which happens to be rolled up toilet paper covered in spare holiday gift wrapper.{/i}"

    show chace cosplay_shocked

    narrator "{i}Father Alon sends another bolt of thunder to the stage. Isagani pretends to stumble backward, clutching his side as if he’s been hit by the force of Magnus’ power.{/i}"

    show chace cosplay_sad

    narrator "{i}He falls dramatically to the floor, wincing as if in pain.{/i}"

    show chace cosplay_shocked

    narrator "{i}Maja lets out a cry, rushing to Isagani’s side. She does a ballerina spin first though, and then strikes a peace pose. What the hell, Maja.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 308.ogg"
    maja "No! Gan- I mean, daddy!"

    hide chace cosplay_normal 
    hide isagani cosplay_normal 
    hide liang cosplay_normal 
    hide maja cosplay_normal 
    hide white cosplay_normal 
    hide noel cosplay_normal 
    show alon cosplay
    with dissolve

    alon "Hahaha! Dost thou find joy in such folly, weakling? Here and now, thou shalt ALL meet thy demise!"

    hide alon cosplay
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_sad

    narrator "{i}With a pained groan, Isagani rises to one knee, determination flashing in his eyes.{/i}"

    show chace cosplay_angry

    isagani "I will fight! Even if I must stand alone, I will not yield!"

    male_2 "Wow! That Dorian fellow sounds cool!"

    narrator "{i}I look at the audience. The kids are on the edge of their seats, especially Stanislaw, who seems impressed by Isagani's resolve.{/i}"

    hide chace cosplay_normal 
    hide isagani cosplay_normal 
    hide liang cosplay_normal 
    hide maja cosplay_normal 
    hide white cosplay_normal 
    hide noel cosplay_normal 
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    stanislaw "Interesting… It seems Magnus’ thunder isn’t enough to kill Dorian…."

    princess "The draconic fire! It’s because of the draconic fire!!"

    little_b2 "Cool!"

    hide princess normal
    hide stanislaw normal
    show alon cosplay
    with dissolve

    alon "Hahahaha! Dost thou think thou canst storm in and defile this sacred Tetrad chamber?"

    alon "Nay, prepare for thy doom, fools!"

    hide alon cosplay
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    princess "No!!!"

    stanislaw "Do something!!"

    hide princess normal
    hide stanislaw normal
    show perla cosplay_normal
    with dissolve

    show perla cosplay_sad

    perla "But in this moment of dire need, the emperor Hyon Chung-hee must act. For only by uniting with Svante can they hope to subdue the mind of Magnus."

    hide perla cosplay_normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_shy

    narrator "{i}I freeze for a moment, my mind racing.{/i}"

    menu:
        "Unite with Isagani":
            
            show chace cosplay_sad

            narrator "{i}I hesitate for a split second before deciding to join Isagani in the fight. After all, we’ve been through so much together in this roleplay, and he’s the one on the floor, looking like he needs help.{/i}"

            show chace cosplay_angry

            narrator "{i}I step forward and raise my hand, focusing.{/i}"

            chace "We will stop him together!"

            show chace cosplay_shocked

            isagani "Uh, Hyon… I don’t think that’s—"
        
            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            stanislaw "That’s not Svante. What?"

            princess "Maybe the narrator’s wrong?"

            hide princess normal
            hide stanislaw normal
            show perla cosplay_normal
            with dissolve

            show perla cosplay_surprised

            perla "I mean um, Chung-hee unites with Dorian’s powers! Silly me."
            
            jump common15
        "Unite with Liang":
            
            show chace cosplay_normal

            narrator "{i}I turn to Liang, raising my hand as if I’m mentally preparing to combine our powers.{/i}"

            show chace cosplay_angry

            chace "Together we will take down Magnus!"

            show chace cosplay_shocked

            liang "I don’t think… wait, I don’t have powers either!"

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            show princess mean

            princess "Umm… The narrator is so wrong. What the hell!"

            stanislaw "Nope, wrong. Cheng’s just rich! Narrator, pay attention!"

            show princess normal

            hide princess normal
            hide stanislaw normal
            show perla cosplay_normal
            with dissolve

            show perla cosplay_surprised

            perla "I mean um, Chung-hee unites with Liang using the power of friendship! Silly me."
            
            jump common15
        "Unite with Joon-ho":
            
            show chace cosplay_normal

            narrator "{i}I turn to Joon-ho, who’s been a bit out of his element this whole time. He hasn’t had a big role this entire time. Maybe it’s him.{/i}"

            narrator "{i}I call out, stepping toward Joon-ho.{/i}"

            show chace cosplay_angry

            chace "Together, we can stop him with our powers combined!"

            show chace cosplay_shocked

            narrator "{i}Joon-ho’s eyes go wide, and he looks like a deer caught in the headlights.{/i}"

            joonho "Hey, I’m pretty sure I have water powers. I don’t think I can help you Cha- I mean Chung-hee."

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            stanislaw "No, no, no! Akira doesn’t have the right powers! Svante’s the one!"

            show princess mean

            princess "I thought you guys were supposed to be professionals. You really need to read the character sheets better!"

            show princess normal

            hide princess normal
            hide stanislaw normal
            show perla cosplay_normal
            with dissolve

            show perla cosplay_surprised

            perla "I mean um, Chung-hee unites with Akira’s powers! Silly me."
            
            jump common15
        "Unite with Noel":
            $acting+=1

            show chace cosplay_normal

            narrator "{i}I lock eyes with Noel, stepping forward{/i}"

            show chace cosplay_angry

            chace "Svante! Together, we can stop Magnus. I’ll need your strength to subdue his mind!"

            noel "I’m with you, Emperor. Let’s do this!"

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show perla cosplay_normal
            with dissolve

            show perla cosplay_happy

            perla "And so, Hyon Chung-hee, with the power of his telepathic abilities, unites with Svante Nordstrom, the aldorith, to subdue the mind of Magnus."

            hide perla cosplay_normal
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            stanislaw "Now that’s what I’m talking about!"

            princess "Yay! They’re going to stop Magnus together!"

            hide princess normal
            hide stanislaw normal
            show perla cosplay_normal
            with dissolve
            
            jump common15

    label common15:
        show perla cosplay_happy

        perla "Together, they channeled something far stronger than mind powers or fire: the power of friendship and the Christmas spirit."

        hide perla cosplay_normal
        show princess normal at left
        show stanislaw normal at right
        with dissolve

        show stanislaw bored

        stanislaw "Christmas spirit? Friendship? Isn’t that a deus ex machina?"

        little_b3 "We don’t know that!"

        show stanislaw normal

        stanislaw "Really? Hmm well… I can tell you later if you want."

        little_b2 "Explain it to me too!"

        stanislaw "Okay. I can tell it while we’re eating."

        hide princess normal
        hide stanislaw normal
        show perla cosplay_normal
        with dissolve

        show perla cosplay_happy

        perla "The power of Christmas overwhelms Magnus!"

    stop music fadeout 1.0

    hide perla cosplay_normal
    show alon cosplay
    with dissolve

    narrator "{i}Father Alon pretends to stagger.{/i}"

    alon "Thou hast freed me from the shackles of mine own fury. Verily, I am in thy debt."

    narrator "{i}The kids' eyes are wide, their attention fully captured by Magnus' words. Even Stanislaw, usually so quick with his critiques, seems taken by the moment.{/i}"

    hide alon cosplay
    show perla cosplay_normal
    with dissolve

    show perla cosplay_happy

    perla "And so, with the true power of friendship and the Christmas spirit—our heroes release Magnus from his rage! Peace now returns to Tianho and the residents will be able to celebrate Christmas once again!"

    play music fun

    hide perla cosplay_normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_smile

    narrator "{i}Before Perla ended the story, Maja began to do another cartwheel. The girls cheer as she twirls across the stage.{/i}"

    show chace cosplay_shocked

    narrator "{i}Right on cue, Joon-ho slides forward, breaking into an unexpected breakdance, spinning on the floor. The boys cheer for him.{/i}"

    narrator "{i}Liang’s eyes go wide with panic.{/i}"

    liang "Wait! What are you doing?! That’s not in the script!"

    show chace cosplay_happy2

    narrator "{i}Noel suddenly began singing some holiday song.{/i}"

    noel "Deck the halls with boughs of holly! Fa la la la la, la la la la!"

    show chace cosplay_shy

    liang "That’s not in the script either! Hey! You need to all focus!"

    menu:
        "Calm Liang down.":

            show chace cosplay_smile

            narrator "{i}I step toward Liang, sensing his frustration, and gently place a hand on his shoulder.{/i}"

            chace "Hey, the story’s ending—let them have this moment."

            liang "Yes but Chung-hee, this is ridiculous! They’re ruining the whole scene!"

            show chace cosplay_shy

            chace "Liang—."

            liang "Yuxuan, not Liang! You should’ve waited until we were done."

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            narrator "{i}Princess Payapa giggles.{/i}"

            princess "Hahaha! This is so funny!"

            jump common16
        "Shake your head.":
            $acting+=1

            show chace cosplay_angry

            narrator "{i}Joon-ho, Maja and Noel continue their wild display, oblivious to Liang’s growing freak-out.{/i}"

            liang "No!!! Guys, please stick to the script!"

            hide chace cosplay_normal 
            hide isagani cosplay_normal 
            hide liang cosplay_normal 
            hide maja cosplay_normal 
            hide white cosplay_normal 
            hide noel cosplay_normal 
            show princess normal at left
            show stanislaw normal at right
            with dissolve

            narrator "{i}My eyes sweep the room, catching Stanislaw and Princess Payapa, who are now laughing hysterically{/i}"

            stanislaw "Chung-hee is always disappointed with his companions! Hahaha!"

            princess "His companions are so weird!"

            jump common16

    label common16:
        narrator "{i}Maja, Joon-ho and Noel come forth and give out candy to all of the kids. The kids come running to the stage to get candy.{/i}"

        show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0) with dissolve

        show perla cosplay_happy

        perla "And that, dear ones, is the end of our story. Merry Christmas to all!"

        narrator "{i}As the play wraps up, I can’t help but feel very uncertain about our performance. We’ve done our best to entertain the kids, but with everything from breakdancing to acrobatics thrown in, we’re left hoping that they enjoyed the show.{/i}"

        princess "Elias was so pretty! She was doing backflips!"

        stanislaw "I liked the part with Magnus. He was jacked up."

    stop music fadeout 1.0

    play music festive

    hide perla cosplay_normal
    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
    show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
    show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
    show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
    show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
    show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
    with dissolve

    show chace cosplay_smile

    liang "Well, I think we pulled it off, even with the... unexpected choreography."

    narrator "{i}Joon-ho chuckles, running a hand through his hair.{/i}"

    show chace cosplay_happy2

    joonho "Hey, if you can’t breakdance in a royal robe, when can you?"

    narrator "{i}Isagani, rubbing his shoulder where he \"pretended\" to get hurt, leans over to me.{/i}"

    isagani "I think we had ‘em when we united the Christmas spirit. They loved that part."

    show chace cosplay_smile

    chace "I know right? But don’t you think that the ending was a little forced?"

    show chace cosplay_shy

    liang "Hey, I wrote that in less than an hour you know?"

    noel "I mean, who doesn’t love a good power of friendship moment? I love it!"

    show chace cosplay_happy

    narrator "{i}Maja raises her stuff toy’s right hand.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 309.ogg"
    maja "Me too! I love the power of friendship!"

    narrator "{i}Perla claps her hands together, a bright smile on her face. She motions for all the kids to follow her.{/i}"

    hide chace cosplay_normal 
    hide isagani cosplay_normal 
    hide liang cosplay_normal 
    hide maja cosplay_normal 
    hide white cosplay_normal 
    hide noel cosplay_normal 
    show perla cosplay_normal
    with dissolve

    show perla cosplay_happy

    perla "Alright, everyone! Great job! Now, it’s time for some food to celebrate our wonderful story!"

    little_b1 "Yey! I can’t wait!"

    little_g2 "What will we be having miss?"

    narrator "{i}She starts handing out styrofoam containers to the kids with a smile on her face. {/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 17 at truecenter 
    with dissolve
    pause

    perla "Pancit canton with lumpia for all the brave adventurers!"

    little_g1 "Ooh! I love pancit canton!"

    hide white_overlay
    hide food 17
    with dissolve

    narrator "{i}As Perla continues distributing the food, BeBot, the little server robot, cheerfully wheels over with its mechanical voice.{/i}"

    hide perla cosplay_normal
    show bebot normal at left
    show recep_juan normal at right
    with dissolve

    show bebot talking

    bebot "Juice packets for everyone. Please remember to take one cold juice packet for your refreshment."

    show bebot normal

    show recep_juan nervous

    recep_juan "Get your food here, kids! Oh god, they’re so many."

    show recep_juan normal

    hide bebot normal
    hide recep_juan normal
    show princess normal at left
    show stanislaw normal at right
    with dissolve

    little_b3 "Hey Stanislaw! You told me you were gonna tell me what a deus- what do you call that?"

    stanislaw "Oh, it’s a deus ex machina. Wait let me get my pancit. Let’s eat together."

    little_b2 "Sweet! You look cool, bro!"

    little_g2 "Princess Payapa, where did you get your dress? You look pretty."

    princess "Me? Oh, I got this from my father. Sure! Let’s eat together! I like your hair pin!"

    hide princess normal
    hide stanislaw normal
    show chace cosplay_normal at left_1
    show white cosplay_normal at right
    with dissolve

    show chace cosplay_smile

    narrator "{i}I lean back slightly, smiling quietly as I watch the kids dig into their food. Joon-ho takes a seat nearby, also grabbing some pancit from a spare container.{/i}"

    joonho "Well, I’m glad I wore my breakdancing shoes today."

    narrator "{i}He slurps some noodles.{/i}"

    joonho "This pancit’s pretty good, though."

    show chace cosplay_happy

    narrator "{i}Isagani sits beside me and gives me a quick hug. I smile as he opens his food and slurps some noodles.{/i}"

    show isagani cosplay_normal at midleft with dissolve

    isagani "A paladin must always eat his fill after battle, I guess. Man, that was tiring."   

    narrator "{i}After everyone has eaten, Perla sits alongside with us. Across the room, Maja, Noel, and Liang are playfully twirling around for the kids. The kids are clearly having the time of their lives.{/i}"

    show perla cosplay_normal at midright with dissolve

    show perla cosplay_happy

    perla "Hey guys. Mind if I sit next to you?"

    joonho "Sure thing, narrator."

    show chace cosplay_smile

    chace "Excellent narration by the way. Great job!"

    perla "Thank you so much."

    narrator "{i}She takes a sit next to Joon-ho, who was already on his second serving.{/i}"

    isagani "I love the pancit canton. It’s so good, Perla."

    show perla cosplay_sad

    show chace cosplay_normal

    narrator "{i}Perla sighs quietly, picking at her food for a moment before looking at us. She opens her own container of pancit and takes a deep breath.{/i}"

    perla "I just wanted to apologize for Liang. I know he might've been a little… bossy during the production. But there's a reason for it."

    stop music fadeout 1.0

    play music liang_theme

    narrator "{i}Isagani raises an eyebrow, twirling some pancit on his plastic fork and putting it in his mouth.{/i}"

    isagani "Bossy? Nah, he was just focused. Kept us on track."

    show chace cosplay_smile

    chace "Yeah, Liang was great. You don’t have to apologize for anything."

    narrator "{i}She picks at her pancit before continuing.{/i}"

    perla "You see, Liang used to work for this Filipino-Chinese Christmas troupe. They put on shows every year, and to him, they were like family."

    show perla cosplay_sad

    show chace cosplay_sad

    perla "That troupe didn’t last. It failed after a few rough years. I think he’s always blamed himself for not being enough to save it."

    perla "Our mom used to scold him all the time for trying to act instead of going into medicine like she wanted. She really wanted him to be a doctor, but... that wasn’t who he was."

    joonho "That must’ve been hard on him."

    narrator "{i}I listen carefully, taking a bite out of my pancit canton. Isagani holds my arm while listening.{/i}"

    perla "Yeah, it was. She passed away not long after the troupe disbanded. I think doing this production might have brought up a lot of those memories for him."

    perla "He was always trying to prove himself to her, and maybe to himself, too. I’m sorry if he was overbearing today."

    narrator "{i}Joon-ho is quiet for a moment. Then, he shakes his head.{/i}"

    show chace cosplay_normal

    joonho "Don’t apologize for him. Liang’s amazing. Sure, he’s a little intense sometimes, but we all know it comes from a place of passion."

    narrator "{i}He smiles warmly, looking at Liang entertaining a bunch of kids.{/i}"

    joonho "I’m thankful for him too. He’s been a huge help with my streams, honestly."

    narrator "{i}Isagani nods in agreement, giving Perla a reassuring smile.{/i}"

    isagani "Liang’s a good guy. He just wants things to go right, that’s all."

    show chace cosplay_smile

    chace "Honestly, we couldn’t even have done the entire Dragon’s Heart cosplay if it wasn’t for him."

    isagani "Very true. He did make the script in less than an hour! Even less than 20 minutes!"

    show perla cosplay_happy

    narrator "{i}Perla chuckles softly, her shoulders relaxing a bit.{/i}"

    perla "He’d probably die of embarrassment if he heard us talking about him like this."

    joonho "Oh, definitely. He’d probably call me out for being out of character again."

    show chace cosplay_happy2

    chace "Why are we even calling him Liang? We should call him Yuxuan."

    narrator "{i}We all share a laugh at that.{/i}"

    narrator "{i}I glance over at Liang, who’s now teaching Stanislaw and a few of the other boys some kind of dance move, looking more at ease than he did during the performance.{/i}"

    show perla cosplay_normal

    show chace cosplay_smile

    narrator "{i}Perla takes another bite of her food and looks around at the group, smiling softly.{/i}"

    show perla cosplay_happy

    perla "You know, I think our mom would be proud of him. He’s doing what he loves, even if it’s not what she imagined for him."

    joonho "Yeah. And he’s good at it, too."

    show perla cosplay_normal

    perla "By the way, when do you plan on streaming again? Any plans?"

    narrator "{i}As I quietly excuse myself from Perla and Joon-ho's conversation as it shifts the topic into streams, I notice Isagani glance my way. Without a word, he gets up and falls in step beside me, a soft smile playing on his lips.{/i}"

    hide perla cosplay_normal
    hide white cosplay_normal
    with dissolve

    show isagani cosplay_normal at right with move

    show chace cosplay_shy

    isagani "You did great today."

    narrator "{i}He walks, his shoulder brushing lightly against mine as we weave through the room.{/i}"

    show chace cosplay_smile

    chace "Thanks. You too. You were better than me, honestly. You were so great as Dorian."

    narrator "{i}He blushes and scratches his hair with his right hand.{/i}"

    isagani "Eh it was nothing. I’ve seen Maja play it a lot. You saw the poster in her house, right?"

    show chace cosplay_shy

    chace "Oh, I don’t think I paid that much attention to the stuff."

    show chace cosplay_sad

    narrator "{i}To be honest, the only thing I remember was the old, small Christmas tree with malfunctioning Christmas lights at her home. That’s what I stared at when it was storming.{/i}"

    stop music fadeout 1.0

    play music thunderstorm

    show chace cosplay_normal

    chace "Speaking of Maja, I was thinking about checking up on her."

    narrator "{i}I reply, glancing over my shoulder to see her surrounded by a few kids, including Princess Payapa Pamplona.{/i}"

    narrator "{i}We walk past a group of boys gathered around Father Alon, who is still shirtless and flexing in his Magnus cosplay. The boys cheer him on, wide-eyed and fascinated, each of them attempting their own flexes.{/i}"

    show chace cosplay_happy

    chace "Look at him go."

    narrator "{i}Isagani chuckles beside me.{/i}"

    isagani "I was shocked to see Father Alon joining the performance. I knew he would be down for a performance but not an anime cosplay."

    show chace cosplay_blush

    narrator "{i}His hand brushing against mine again, lingering longer this time.{/i}"

    hide chace cosplay_normal
    hide isagani cosplay_normal
    show alon cosplay 
    with dissolve

    little_b3 "One more! One more!"

    alon "Alright! But you boys have to do it with me! One… Two… Three!! Pose!"

    narrator "{i}Father Alon gives them an exaggerated pose, his muscles bulging. The other kids try to imitate the pose with their imaginary muscles.{/i}"

    hide alon cosplay
    show chace cosplay_normal at left_1
    show isagani cosplay_normal at right 
    with dissolve

    isagani "Hahaha! Think I could pull off that look?"

    show chace cosplay_smile

    chace "You’ve already got the build, Gani. But the wings and tattoos might be a bit much."

    narrator "{i}We watch Father Alon strike another pose, and the kids follow suit.{/i}"

    hide chace cosplay_normal
    hide isagani cosplay_normal
    show alon cosplay 
    show stanislaw normal at left
    with dissolve

    alon "Raaahhh!!! Give it more emotion, boys! Raaahhh!!"

    little_b1 "Raaaaahhh!!"

    stanislaw "Raaaahhh!!"

    hide alon cosplay
    hide stanislaw normal
    show chace cosplay_normal at left_1
    show isagani cosplay_normal at right 
    with dissolve

    show chace cosplay_smile

    narrator "{i}He laughs. Then, almost instinctively, he reaches out and gently takes my hand. This time, it’s not accidental. I smile at him, his eyes meeting mine.{/i}"

    show chace cosplay_blush

    narrator "{i}He gives my hand a soft squeeze.{/i}"

    isagani "I’m glad you’re here, Chace."

    show chace cosplay_smile

    chace "Me too, Isagani."

    narrator "{i}Father Alon spots us, grins and motions for Isagani to come.{/i}"

    hide chace cosplay_normal
    hide isagani cosplay_normal
    show alon cosplay at center
    with dissolve

    alon "Ah, Isagani! Come, help me teach these fine young lads the art of the perfect pose!"

    hide alon cosplay
    show chace cosplay_normal at left_1
    show isagani cosplay_normal at right 
    with dissolve

    isagani "Looks like I’ve got my work cut out for me. See you, Chace."

    show chace cosplay_blush

    narrator "{i}He gives me a wink before giving my hand one last squeeze and stepping over to join them.{/i}"

    hide chace cosplay_normal
    show alon cosplay
    show isagani cosplay_normal at left
    show stanislaw normal at right
    with dissolve

    narrator "{i}Father Alon claps Isagani on the back, nearly knocking him forward with his enthusiasm. The boys cheer, clearly excited to have another \"muscle master\" on board.{/i}"

    narrator "{i}Isagani laughs and rolls up his sleeves, ready to humor them with a few poses of his own.{/i}"

    isagani "Alright! Get ready, Father!"

    alon "Always ready! Now, flex those guns, boys! Raaahhhhh!!"

    little_b2 "Raahhhh!!"

    stanislaw "Raaahhh!!"

    scene bg hotel_reception with fade

    show chace cosplay_normal at left_1 with dissolve

    show chace cosplay_smile

    narrator "{i}I turn away and spot Keef sitting at one of the nearby tables, eating pancit while chatting with Noel. I approach them, smiling.{/i}"

    show keef at midright
    # show noel cosplay_normal at right
    show noel cosplay_normal at Position(xcenter=0.90, yalign=1.0) 
    with dissolve

    chace "Hey guys! Keef, too bad you missed the play!"

    narrator "{i}Keef shakes his head, a smirk playing at the corners of his lips.{/i}"

    keef "Missed it? Not even close. Perla asked me to record everything."

    show chace cosplay_shocked

    narrator "{i}I blink in surprise, feeling a bit caught off guard.{/i}"

    chace "Wait... you did?"

    keef "Yup. Got the whole thing saved on my phone. Don't worry, nothing too embarrassing."

    keef "You did good. Especially Noel here."

    show chace cosplay_happy

    chace "Yeah. Noel, you were great! You were totally in character!"

    noel "Thanks, man! I just tried to stay in character as much as I could. Well, except for when the kids started laughing."

    chace "Yeah, you definitely had them hooked!"

    narrator "{i}Bebot whirs by, delivering juice packets to everyone,{/i}"

    show bebot normal at midleft with dissolve

    show bebot happy

    bebot "How about a nice cold juice packet for you sirs? What about you Sir Keef?"

    keef "I would love one. Thanks."

    show bebot normal

    show chace cosplay_normal

    narrator "{i}Bebot turns to me.{/i}"

    bebot "What about you, sir? Care to wet your whistle, or do you require a laugh?"

    keef "Wet your whistle, Bebot? What do you mean?"

    noel "Hmm… Maybe it means “make some noise” or something?"

    show chace cosplay_smile

    chace "Guys, wet your whistle means “have a drink.”"

    keef "Oh… damn. That makes a lot of sense."

    bebot "What will it be, sir?"

    menu:
        "I would like a cold juice packet.":

            show chace cosplay_smile

            chace "I’d like one. Can we get an extra packet for Mr. Keef here? And Noel too?"

            bebot "Of course! We actually have some surplus of juice available."

            keef "Were all the kids able to get double portions of juice?"

            bebot "Yes. Some of the kids actually prefer water than juice. So they just opted for the water."

            noel "That makes a lot of sense. Good for the kids."

            bebot "Agreed! Research says that even if you drink fresh juices, it can't replace the benefits of drinking water throughout the day."

            bebot "Water replenishes the fluids that you lose when working out and other types of physical activities. By foregoing the juice, these kids have chosen the healthier option."

            keef "I should tell my kids that. They seem to drink more juice than ever."

            show chace cosplay_shy

            narrator "{i}Or Perla’s milktea. Yikes.{/i}"

            jump common17
        "I would like a laugh.":
            $isagani_rel+=1
            $noel_rel+=1
            $keef_rel+=1

            show chace cosplay_smile

            narrator "{i}I decide to go with the joke. We all needed a laugh, right?{/i}"

            chace "Hit me with a joke, Bebot."

            bebot "How do you know it’s true love with a Filipino?"

            show chace cosplay_blush

            narrator "{i}I was stunned. True love with a Filipino? I look at Isagani, who was still flexing with Father Alon. He catches me looking at him and he winks. My cheeks get redder.{/i}"

            narrator "{i}Is this a joke or a fortune reading? What the hell, Bebot?{/i}"

            noel "Chace? Chace? Are you okay?"

            show chace cosplay_shy

            chace "Oh… I’m sorry, Bebot... Why?"

            bebot "They’ll let you have the last piece of lechon... but only after giving you a guilt trip."

            show chace cosplay_smile

            chace "Um… Ha ha. So funny, I guess."

            narrator "{i}I look at Keef, then at Noel. Nobody was laughing. Is that the truth?{/i}"

            show chace cosplay_shy

            chace "Is that really the truth? Giving you the last piece of lechon proves that you love them? I’ve never been to the Philippines for such a long time so it must be the custom that-"

            keef "Chace, it’s a joke. An unfunny one at that. Don’t overthink it."

            noel "Filipinos don’t really give their lechon. We eat it."

            chace "Oh… R-Right. Sorry about that."

            show chace cosplay_normal

            keef "Anyway, you can do better than that, Bebot. Give me another one."

            show bebot talking

            bebot "Why did the balut cross the road?"

            keef "Why?"

            show bebot normal

            show bebot happy

            bebot "To prove it still had guts!"

            show bebot normal

            show chace cosplay_angry

            narrator "{i}I look at Keef, then at Noel. Still, nobody was laughing. Who programmed the jokes on this robot?{/i}"

            noel "How about another one, Bebot? There’s bound to be something good there."

            bebot "Why did the Filipino chicken cross the road?"

            noel "Why?"

            show bebot happy

            bebot "To prove it wasn’t a ‘turon’!"

            show bebot normal

            narrator "{i}Noel furrows his eyebrows.{/i}"

            noel "What? I don’t get it."

            show chace cosplay_shocked

            chace "I’ve eaten turon before. How does that correlate to the chicken?"

            keef "It doesn’t have a correlation, Chace. It’s just a bad joke."

            noel "I’m so confused."

            jump common17

    label common17:
        show perla cosplay_normal at Position(xcenter=0.45, yalign=1.0) with dissolve

    show perla cosplay_happy

    show chace cosplay_normal

    perla "Keef! How’s the video?"

    narrator "{i}Perla makes her way over, carrying a plastic bag filled with pancit and lumpia. She hands it to Keef with a gentle smile.{/i}"

    perla "By the way, here’s some food for your kids. I wrapped it up for you.  I put some extra pancit there just in case you guys want seconds."

    keef "Thanks, Perla. The kids are gonna love this."

    noel "You bet. The kids here won’t stop having seconds. Joon-ho won’t stop having seconds as well."

    show chace cosplay_smile

    chace "They are delicious! Have you seen Princess Payapa Pamplona and Stanislaw Manansala running to get some more?"

    show perla cosplay_surprised

    perla "Oh! Bebot’s here! Hello Bebot!"

    bebot "Good afternoon, mam. Care to wet your whistle, or do you require a laugh?"

    perla "Wet your whistle? What the?"

    chace "It means “have a drink”, Perla."

    show perla cosplay_happy

    perla "A joke! We could all use a joke, right?"

    keef "*chuckles* Be my guest, Perla."

    bebot "Why do Filipino cooks always seem happy?"

    perla "*chuckles* This sounds good! Why?"

    bebot "Because they have a ‘pansit’ for everything!"

    show perla cosplay_rolled_eyes

    show chace cosplay_angry

    narrator "{i}A brief silence. It was deafening.{/i}"

    noel "…."

    perla "…."

    chace "…."

    play sound thunder

    bebot "I am programmed with 1,024 jokes. Would you like more?"

    show perla cosplay_normal

    show chace cosplay_normal

    call extra_christmas_jokes from return_extra_christmas_jokes

    show perla cosplay_annoyed

    perla "No, please. Thank you."

    hide bebot normal with dissolve

    show perla cosplay_happy

    show chace cosplay_normal

    keef "Anyway, thanks a lot for the pancit, Perla. I really appreciate it."

    noel "Oh… Before I forget."

    narrator "{i}He reaches into his bag and pulls out an umbrella, offering it to Keef.{/i}"

    noel "Here. Just in case the storm hits before you make it home. Better to be safe than sorry, man. Just return it next time you come across Sunny Side Café."

    narrator "{i}Keef smiles gratefully, taking the umbrella.{/i}"

    keef "Thanks, Noel."

    noel "No problem! Us bros gotta stick together, right? Can’t leave a bro wet in the storm."

    keef "Yeah, maybe we can all hang out again soon. And Noel, we should sing together sometime."

    show chace cosplay_shocked

    chace "Wait... you can sing?"

    narrator "{i}I blink in surprise, turning to Noel. He chuckles modestly{/i}"

    noel "A little bit. I mean, not like Keef or anything. It’s just a small hobby of mine."

    show perla cosplay_happy

    perla "I absolutely can’t sing to save my life, but Maja can."

    narrator "{i}She gestures toward my sister, who was now giggling with some little girls. They’re all watching the guys flex along with Father Alon.{/i}"

    show chace cosplay_sad

    chace "Yeah… I haven’t heard her sing yet."

    noel "You should! Father Alon used to always pick her to sing at the Midnight mass before… you know… she got adopted."

    show perla cosplay_normal

    perla "I just forgot. It’s time for me to pack up. Keef, stay safe, okay? Watch out for the storm!"

    narrator "{i}Perla gives him a small wave before heading back to help out with the kids.{/i}"

    hide perla cosplay_normal with dissolve

    narrator "{i}The receptionist’s voice cuts through the air. He waves him over with a gesture. Noel looks toward him, then turns back to Keef with a small, apologetic smile.{/i}"

    recep_juan "Sir! The sound system is ready to go!"

    noel "Guess that’s my cue. Take care, Keef. Let’s catch up again soon."
    
    narrator "{i}Noel laughs softly, giving a small salute to Keef. As he heads off, Keef turns toward me{/i}"

    hide noel cosplay_normal with dissolve

    keef "Chace, take care of your sister, alright? Maja’s got a lot of spirit, but she needs her big brother to watch out for her."

    show chace cosplay_smile

    chace "Of course, Keef. Thanks for looking out for us. See you soon. And… take care."

    narrator "{i}Keef gives me a firm nod before walking away, his plastic bag of food swaying slightly as he heads toward the exit.{/i}"

    hide keef with dissolve

    stop music fadeout 1.0

    play music don_and_donya

    hide chace cosplay_normal 
    show alon cosplay
    with dissolve

    alon "Chace! Joon-ho! Liang! Maja! My brave troupe, come hither!"

    narrator "{i}He motions me over, still in his Magnus cosplay, wings and all.{/i}"

    narrator "{i}I catch Joon-ho hurrying over from the opposite direction, his face flushed as if he’d been pulled out of another conversation. Maja, meanwhile, skips over with a grin.{/i}"

    narrator "{i}Isagani was already there, smiling at me as I approach. Liang arrives last, walking briskly. He smiles at Isagani and wraps his arm around him.{/i}"

    narrator "{i}Father Alon poses like he did in the production.{/i}"

    alon "Have you come to train under me, the great Magnus of old? Or perhaps, you wish to test your mettle in battle?"

    narrator "{i}Joon-ho, standing next to me, looks mildly confused. He shrugs and groans.{/i}"

    alon "I’m joking. Hahaha."

    if acting < 6:
        alon "I just want to say congratulations to everyone for completing the performance."

        alon "You’ve completed the tale, and it was a fine effort. Sometimes, the process is more important than perfection, and I commend each of you for seeing it through."

        hide alon cosplay
        show princess normal at left
        show stanislaw normal at right
        with dissolve

        narrator "{i}Stanislaw and Princess Payapa Pamplona approach us along with the orphans.{/i}"

        show stanislaw bored

        stanislaw "It was… mediocre. I guess."

        little_b3 "Stanislaw, we talked about this. I thought you were gonna be nice!"

        show stanislaw normal

        stanislaw "I-I am nice! I said it was mediocre, not horrible!"

        stanislaw "The presentation didn’t matter anyway since I made some new friends. That’s positive, right?"

        narrator "{i}His eyes dart to the group of orphans around him. He gives them a smile.{/i}"

        princess "Well, me and the girls love the costumes! They look nice."

        little_g2 "Princess!"

        narrator "{i}She whispers something to Princess Payapa.{/i}"

        princess "My friends here said that if I don’t have anything nice to say I shouldn’t say it. So, I won’t say anything anymore."

        narrator "{i}Me, Maja, Isagani, Joon-ho and Liang look at each other awkwardly, unsure of what to do with those comments.{/i}"

        hide princess normal
        hide stanislaw normal
        show alon cosplay
        with dissolve

        alon "As I said, it takes courage to perform, and that alone deserves recognition. You were amazing regardless."

        hide alon cosplay
        show chace cosplay_normal at Position(xcenter=0.05, yalign=1.0) 
        show isagani cosplay_normal at Position(xcenter=0.30, yalign=1.0) 
        show liang cosplay_normal at Position(xcenter=0.40, yalign=1.0) 
        show maja cosplay_normal at Position(xcenter=0.60, yalign=1.0) 
        show white cosplay_normal at Position(xcenter=0.74, yalign=1.0) 
        show noel cosplay_normal at Position(xcenter=1.0, yalign=1.0)
        with dissolve
        
        show chace cosplay_sad

        narrator "{i}Maja shrugs, trying to stay positive.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 310.ogg"
        maja "Well, at least I nailed the backflip."

        joonho "Honestly, I knew I wasn’t great. But I’m glad it’s done."

        liang "I knew we could’ve done better."

        show chace cosplay_smile

        isagani "Hey, it happens. Next time, we’ll kill it."
    else: 
        $maja_rel+=1
        $isagani_rel+=1
        $joonho_rel+=1
        $noel_rel+=1
        $ liang_rel += 1

        alon "I just want to say congratulations to everyone for giving such A SMASHING performance!"

        alon "Your efforts were valiant, and you executed your roles with the utmost dedication."

        hide alon cosplay
        show princess normal at left
        show stanislaw normal at right
        with dissolve

        narrator "{i}The orphans cheer from the side, and Stanislaw Manansala and Princess Payapa Pamplona approach us with looks of admiration.{/i}"

        stanislaw "I have to admit. I didn’t think you all would stay so true to your characters, but I was wrong. It was… impressive. Good job."

        little_b2 "He really loved it! He told us!"

        stanislaw "N-No! That’s not what I said! Anyway, thanks. I also have some new friends here because of it. Thank you."

        narrator "{i}His eyes dart to the group of orphans around him. He gives them a smile.{/i}"

        narrator "{i}Princess Pamplona jumps and claps her hands together, her tiara almost falling from her head.{/i}"

        princess "That was the best! I loved how you all stayed in character! Especially you, Chung-hee."

        narrator "{i}She says, pointing at me.{/i}"

        

        chace "Me?"

        princess "Yes! You were soooo cool! You were in character the entire time!"

        stanislaw "You really carried the whole thing. I was actually kinda impressed."

        hide princess normal
        hide stanislaw normal
        show maja cosplay_normal at left
        show chace cosplay_normal at Position(xcenter=0.45, yalign=1.0) 
        show isagani cosplay_normal at midleft
        show white cosplay_normal at Position(xcenter=0.70, yalign=1.0) 
        show liang cosplay_normal at right
        with dissolve
        
        show chace cosplay_happy2

        narrator "{i}Maja is beaming as she runs over to hug me.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 311.ogg"
        maja "Yey, kuya! We did it!"

        show chace cosplay_smile

        narrator "{i}Isagani stands beside me, looking relieved and happy. Our eyes meet.{/i}"
        
        show chace cosplay_blush

        isagani "We make a pretty good team, huh?"

        show chace cosplay_happy

        narrator "{i}Joon-ho pats me on the back.{/i}"

        joonho "Man, I knew you’d kill it!"

        liang "You were amazing! I’m so happy! I could cry!"

        narrator "{i}Father Alon grins and places a hand on my shoulder.{/i}"

        hide chace cosplay_normal
        hide isagani cosplay_normal
        hide maja cosplay_normal
        hide white cosplay_normal
        hide liang cosplay_normal
        show alon cosplay
        with dissolve

        alon "You, my young emperor, were exceptional."

    scene bg hotel_reception with fade

    narrator "{i}We were asked to change to our regular Christmas clothes again before the gift-giving starts. We quickly changed and head back to the lounge.{/i}"

    show noel festive_normal with dissolve

    narrator "{i}As Noel stands on stage with the microphone, he looks out over the gathering of children{/i}"

    noel "Alright, kiddos, gather 'round! We’ve got something special for you all!"

    narrator "{i}With a wave of his hand, he encourages the kids to approach. The receptionist is already at the side of the stage, his hands full of brightly wrapped gifts, neatly labeled and organized.{/i}"

    show recep_juan normal at right with dissolve

    narrator "{i}The kids can barely contain their excitement as chatter and laughter fills the air.{/i}"

    show recep_juan normal at left
    show stanislaw normal at right
    with dissolve

    show recep_juan smiling

    recep_juan "Gather here, kids! Yes, every single one of you!"

    stanislaw "I don’t think I should be in the line though…"

    little_b2 "Bro you should get a present too!"

    little_b1 "Yeah! That way, all four of us will open our presents!"

    stanislaw "Oh… okay! Let’s line up together!"

    show recep_juan smiling

    recep_juan "Fall into a single line, kids! Thank you so much!"

    show recep_juan normal

    hide recep_juan normal 
    hide stanislaw normal 
    hide noel festive_normal
    show alon C_normal
    with dissolve

    show alon C_happy

    alon "Alright, friends, it’s time to spread the joy of the season. We’ll be giving out presents next."

    show alon C_normal

    hide alon C_normal
    show chace xmas_normal at left_1
    show isagani xmas_normal at left_2
    show maja xmas_normal at Position(xcenter=0.40, yalign=1.0) 
    show white xmas_normal at right_1
    show liang santa_normal at right_2
    show noel festive_normal at right_3
    with dissolve

    show maja xmas_happy

    narrator "{i}I glance around at my group. Maja is already bouncing on her toes, excited to hand out the gifts. Isagani stands beside me, his hand brushing against mine.{/i}"

    show isagani xmas_smile

    show chace xmas_smile

    isagani "Ready to do this, Chace?"

    chace "Yeah, Isagani."

    show white xmas_smile

    narrator "{i}Joon-ho flashes me a quick grin.{/i}"

    joonho "This is the part I was looking forward to."

    show white xmas_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 312.ogg"
    maja "Me too! I really can’t wait."

    show maja xmas_normal

    show liang santa_happy

    liang "Let’s do this! Let’s get into position!"

    narrator "{i}Maja catches my attention immediately. She whispers to me and Isagani. She points to Noel standing there on the stage, with the microphone at hand.{/i}"

    show maja xmas_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 313.ogg"
    maja "Kuya, maybe you can talk to Noel. He’s been holding that mic like forever…"

    narrator "{i}Noel glances at the kids, then at us, and I can read through his face. He’s debating whether or not to sing.{/i}"

    show chace xmas_happy

    show noel festive_surprised

    chace "Come on, Noel! It’s Christmas!"

    show noel festive_thinking

    narrator "{i}Noel hesitates, his brow furrowing slightly.{/i}"

    noel "I don’t know, Chace… What if I mess it up? I don’t want to disappoint them."

    show chace xmas_smile

    chace "I’m certain the kids would love it! It would make the gift-giving even more special."

    show noel festive_sad

    noel "Yeah, but what if I’m off-key? I just… I don’t want to ruin the moment."

    show noel festive_normal

    stop music fadeout 1.0

    if noel_rel < 4:
        show noel festive_sad

        show chace xmas_sad

        noel "I’m just... not feeling it right now. It’s been a long day, and... it’s hard to get in the right headspace. I don’t want to force it."

        show noel festive_normal

        noel "I really appreciate it, Chace. But I think I’ll just stick to handing out gifts."

        narrator "{i}He turns his back to me and sets the microphone down gently on the stand.{/i}"

        narrator "{i}We line up with the wrapped presents, and each of us takes turns handing them to the children. Despite Noel’s silence, the kids are still filled with excitement and joy as they unwrap their gifts.{/i}"
    else:
        show chace xmas_smile

        show noel festive_thinking

        chace "Are you kidding? They’d love it! And you’d light up the room, Noel. This is your moment."

        chace "Besides, you’ll be singing alongside friends."

        narrator "{i}He grabs the mic with newfound confidence.{/i}"

        show noel festive_talking

        show liang santa_happy

        noel "Fine. But only because you told me to. Juan, hit it!"

        hide chace xmas_normal 
        hide isagani xmas_normal
        hide maja xmas_normal
        hide white xmas_normal 
        hide liang santa_normal 
        hide noel festive_normal
        show recep_juan normal
        with dissolve

        show recep_juan smiling

        recep_juan "Festive music coming right up!"

        hide recep_juan normal
        show chace xmas_normal at left_1
        show isagani xmas_normal at left_2
        show maja xmas_normal at Position(xcenter=0.40, yalign=1.0) 
        show white xmas_normal at right_1
        show liang santa_normal at right_2
        show noel festive_normal at right_3
        with dissolve

        $ renpy.movie_cutscene("videos/Joy to the World - Noel.webm")

        play music boracay_beach_xmas

        narrator "{i}The kids light up instantly, their eyes wide with excitement. They clap.{/i}"

        show isagani xmas_happy

        show chace xmas_shocked

        show noel festive_talking

        chace "Wow. I didn’t think he can sing."

        show chace xmas_happy

        isagani "He can! You should see him do karaoke. Hahaha!"

        noel "Juan, can we do one more?"

        show isagani xmas_normal

        hide chace xmas_normal 
        hide isagani xmas_normal
        hide maja xmas_normal
        hide white xmas_normal 
        hide liang santa_normal 
        hide noel festive_normal
        show recep_juan normal
        with dissolve

        show recep_juan smiling

        recep_juan "Another festive song coming right up!"

        hide recep_juan normal
        show chace xmas_normal at left_1
        show isagani xmas_normal at left_2
        show maja xmas_normal at Position(xcenter=0.40, yalign=1.0) 
        show white xmas_normal at right_1
        show liang santa_normal at right_2
        show noel festive_normal at right_3
        with dissolve

        narrator "{i}Noel transitions to another upbeat Christmas song, keeping the energy alive. The kids are now dancing in little groups. Others just jumping around with glee.{/i}"

        show maja xmas_happy

        show liang santa_laughing

        show noel festive_talking

        narrator "{i}Maja grabs my hand with a laugh.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 314.ogg"
        maja "Come on, kuya! Let’s join in!"

        show chace xmas_happy

        narrator "{i}I laugh and let her lead, swaying and spinning alongside her as we dance with the kids.{/i}"

        show maja xmas_normal

        show chace xmas_scared

        chace "Hey! Watch out! We might hit a kid, Maja!"

        show maja xmas_happy

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 315.ogg"
        maja "No, we won’t! Gani, come join us!"

        show chace xmas_normal

        show isagani xmas_happy

        isagani "Sure, girl! Wait!"

        show chace xmas_happy

        narrator "{i}Isagani catches up to us, grinning wide as he takes Maja’s other hand. The three of us dance together, moving in sync. Our laughter blending with the kids’ laughter.{/i}"

        liang "Come on! Let’s show them how siblings dance!"

        perla "It runs in the family, of course!"

        show isagani xmas_normal

        show white xmas_smile

        narrator "{i}I notice Liang is dancing with Perla, along with some of the kids. I also notice Joon-ho standing by himself, smiling as he looks at us dancing.{/i}"

        show chace xmas_normal

        chace "Wait… Joon-ho is by himself."

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 316.ogg"
        maja "Hmm… Let’s fix that."

        show maja xmas_smile

        narrator "{i}She turns toward Joon-ho with a grin. She steps closer to him, lightly tapping his shoulder.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 317.ogg"
        maja "Dance with me?"

        show white xmas_normal
        show maja xmas_normal

        show white xmas_shy

        narrator "{i}Joon-ho looks a bit flustered at first, glancing between me and Isagani.{/i}"

        joonho "What? M-Me?"

        narrator "{i}He stammers, rubbing the back of his neck.{/i}"

        joonho "I don’t know if I can keep up with you guys."

        show maja xmas_smile

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 318.ogg"
        maja "You’ll be fine, Joon-ho! Just have fun with it!"

        show isagani xmas_smile

        isagani "Don’t worry, man. We’re all just messing around. No one’s judging you."

        show white xmas_normal

        show white xmas_blush

        show chace xmas_smile

        chace "Besides, it’s Christmas! Time to let loose."

        joonho "*groans* Alright, fine."

        narrator "{i}I extend a hand toward Joon-ho, offering him a spot in our little circle.{/i}"

        show white xmas_normal

        show chace xmas_shy

        joonho "H-Hey. Not so rough, Chace. Geez."

        show white xmas_happy

        narrator "{i}We all move together in sync, dancing without a care in the world.{/i}"

        show white xmas_normal

        narrator "{i}Across the room, Noel is watching it all unfold from the stage, microphone still in hand. Our eyes meet and he flashes me a smile.{/i}"

        stop music fadeout 1.0

    scene bg black with fade

    play music festive

    narrator "{i}As the clock struck 4 PM, the event finally winded down, and the children—Princess Payapa Pamplona and Stanislaw Manansala included—prepared to head home.{/i}"

    narrator "{i}The two had initially been difficult – very difficult - to impress, but by the end of the day, they were surrounded by a small group of orphaned kids, laughing and sharing stories like friends do.{/i}"

    narrator "{i}Stanislaw, despite his initial reluctance, had warmed up and even tried his best to be kind. I even heard him and his newfound friends from the orphanage adding each other on their socials. Are kids even allowed to have those?{/i}"

    narrator "{i}I haven’t heard of Princess Payapa. But according to Maja, she saw her opening her presents alongside some of the girls from the orphanage. She was teaching them how to style their dolls’ hairs and stuff.{/i}"

    narrator "{i}Father Alon beamed proudly as he watched the children interact. After all the children left, he approached us with a warm smile, his eyes filled with gratitude.{/i}"

    show alon C_normal with dissolve

    show alon C_happy

    alon "You all did an amazing job today. The children will remember this for a long time. Thank you so much."

    show alon C_normal

    hide alon C_normal with dissolve

    narrator "{i}Together, we shuffled back to our rooms in the hotel. We’re all so tired. Maja yawned as she stretched her hands. She told me that she hadn’t danced that much in years and that she might take a quick nap.{/i}"

    narrator "{i}Liang and Joon-ho had their eyes half-closed the entire time as they took the elevator back to the Presidential Suite.{/i}"

    show chace xmas_normal at left
    show isagani xmas_normal at right
    with dissolve

    show isagani xmas_smile

    show chace xmas_smile

    narrator "{i}By the time we reached our room, Isagani and I collapsed on our beds, occasionally chuckling as we talked about the event and the kids.{/i}"

    narrator "{i}He held my hand until I went to sleep.{/i}"

    show chace xmas_normal

    isagani "Sleep tight, Chace."

    show isagani xmas_normal

    stop music fadeout 1.0

    scene bg hotelRoom_lightsOff with fade

    "-DOOR KNOCK-"

    narrator "{i}The soft knocks of the door wake me up. A gentle voice calls out.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 319.ogg"
    maja "Kuya, are you awake?"

    narrator "{i}I groan softly, glancing at the clock – 8:14 PM. I took a look outside – no rain, no strong winds, anything. The storm had finally subsided.{/i}"

    narrator "{i}I sit up, rubbing my eyes, when the voice from the other side of the door calls again.{/i}"

    show chace CP1_normal at left with dissolve

    show chace CP1_sleeping

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 320.ogg"
    maja "Kuya? Kuya, it’s me, Maja. Are you awake?"

    chace "Just woke up, Maja. Hold on."

    narrator "{i}I look at my side. Isagani was still sleeping like a baby. I stand up and open the door to see Maja standing there, already changed into her regular clothes.{/i}"

    show maja C_normal at right with dissolve

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 321.ogg"
    maja "Father Alon wants to talk to us, remember?"

    narrator "{i}I nod. I do remember. I just wanna forget it.{/i}"

    show chace CP1_normal

    chace "Yeah. Is he here?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 322.ogg"
    maja "He’s here. At the poolside. We can talk to him there."

    chace "Sure. Give me a minute to change."

    show bg pool_night with dissolve

    play music ocean_waves

    narrator "{i}Maja and I make our way to the pool area, where Father Alon had asked to meet us. The lights around the pool flicker weakly, casting shadows across the empty water. It feels quiet. Too quiet.{/i}"

    narrator "{i}A lone man sits on one of the chairs, his face half-hidden in the dim light.{/i}"

    narrator "{i}I’ve been trying to push everything aside, clinging to the hope that this party, this reunion by the beach, would pass without confrontation. That somehow, we could escape what Father Alon is about to tell us.{/i}"

    narrator "{i}Maja and I had just found each other again after twenty long years—twenty years of missed birthdays, of family, of love. We’ve only just begun to rebuild our relationship.{/i}"

    narrator "{i}But now, as we draw closer to Father Alon, I feel the weight of old wounds creeping back, threatening our relationship.{/i}"

    narrator "{i}The thoughts spin endlessly: What if Maja feels unloved again? What if she feels like I abandoned her all those years ago? What if I lose her all over again?{/i}"

    narrator "{i}Of all days, he chose this one. December 23. The day before Christmas Eve. I want to be angry at the timing, but then I remember—this isn’t just any night. It’s the night. The same night, twenty years ago, when my parents and I left Maja behind.{/i}"

    show chace CP1_sad

    narrator "{i}I was only a kid, but I remember the confusion I had, the hurried whispers, and the way my parents screamed at each other in the car. And I remember leaving. My eyes were wet with tears as we drove away from Mateo.{/i}"

    show maja C_smile

    narrator "{i}I don’t want that to happen ever again. I look at my side – to Maja. She smiles faintly.{/i}"

    show maja C_normal

    narrator "{i}When we reach Father Alon, he’s seated calmly. He’s wearing his robe. The robe's wide sleeves drape over his arms as he sits, his hands resting gently on his lap.{/i}"

    show alon C_normal with dissolve

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 323.ogg"
    maja "Hello, Father."

    narrator "{i}She steps forward and embraces him warmly. He returns the gesture with a gentle smile, then motions for us to sit beside him.{/i}"

    alon "Hello there, Maja. Chace. I hope you both slept well."

    show alon C_happy

    alon "Once again, thank you both for earlier. The event would’ve been a disaster without your help."

    show alon C_normal

    show chace CP1_normal

    chace "Of course, Father. Did the kids arrive safely?"

    show maja C_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 324.ogg"
    maja "And how’s the church holding up, Father? Everything okay there?"

    alon "Yes, the kids are safe, thank you for asking. As for the church, Noel and a few volunteers managed to clean it up enough for the kids to stay there tonight."

    show chace CP1_shocked

    chace "They’re staying at the church?"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 325.ogg"
    maja "Don’t worry, kuya. It’s safe from storms. I remember spending nights there with Isagani, Noel, and some of my other friends when we were younger."

    alon "Exactly. And they’re getting hot meals every day, so they’ll be well taken care of."

    show chace CP1_normal

    show maja C_normal

    narrator "{i}Father Alon clears his throat. His hands move slowly, and from inside his robe, he pulls out a slip of paper, the edges worn and frayed from age.{/i}"

    show alon C_neutral

    alon "I’ve been holding onto this for a long time."

    narrator "{i}With trembling fingers, I reach for it, but I can barely bring myself to look. Maja held my hand.{/i}"

    alon "This is a DNA test. It’s what I showed your mother all those years ago."

    show alon C_normal

    show chace CP1_shocked

    show maja C_sad

    narrator "{i}The words are like a knife to the chest. I feel Maja’s hand tighten around mine, and I force myself to glance at her.{/i}"

    alon "Your father… he wasn’t Maja’s biological father. Your mother, Belen, had an affair with another man."

    narrator "{i}Maja doesn’t say a word. She’s staring at the paper in my hand, her face pale but composed. I wonder if she’s known all along, or if this is as much of a shock to her as it is to me.{/i}"

    show chace CP1_normal

    show alon C_sad

    show chace CP1_sad

    alon "I’m very sorry I kept this from you all this time, Maja. You were 8 when you were asking me this. But now you’re 24. You’re a grown woman now. You deserve to know the truth. You and your brother."

    alon "I’m sorry you had to find out this way. On the day that you were left. But you deserved to know the truth."

    show alon C_normal

    show maja C_sad

    narrator "{i}I glance at Maja again, my throat tight. She looks at me, her expression unreadable.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 326.ogg"
    maja "So that’s why they left me. I wasn’t his child."

    show maja C_normal

    narrator "{i}I open my mouth to say something—anything—but no words come out.{/i}"

    show chace CP1_angry

    chace "Why did you have to confront my mom and dad? Why on that day?"

    alon "Because the DNA results arrived that day. I was angry. I felt it was my duty to tell your parents the truth. It wasn’t just any man who was Maja’s biological father."

    narrator "{i}I read the name that was the father on the DNA test.{/i}"

    show chace CP1_shocked

    chace "Iñigo Angeles. Who’s Iñigo, Father?"

    narrator "{i}Maja gasps, eyes wide.{/i}"

    show maja C_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 327.ogg"
    maja "That… that’s my adoptive father. The man who raised me, who took me in… He died of a sickness years ago."

    narrator "{i}So, the man who had loved her, cared for her, and ultimately raised her as his own after our parents abandoned her—he was the one connected to her by blood from the very beginning.{/i}"

    show chace CP1_sad

    chace "But why was Maja left in the orphanage for four years? If you knew that Iñigo was her father, why didn’t he take her in sooner?"

    show alon C_sad

    alon "I wish it could have been different. But there were complications—both personal and legal."

    alon "At the time, he was already battling the illness that eventually took his life. His health was deteriorating fast, and he wasn’t in any position to care for a child."

    alon "The doctors told him he had only a few years left. He didn’t want to burden Maja with his sickness or leave her without a stable home."

    show alon C_normal

    show maja C_sad

    narrator "{i}Maja stiffens beside me, her hand still gripping mine. I don’t know how much this is affecting her.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 328.ogg"
    maja "So… he left me in the orphanage because he thought he couldn’t take care of me?"

    alon "He left you there because he didn’t want to burden you with losing another father. The doctors told him he only has a few years to live."

    show maja C_normal

    show maja C_sad

    alon "Four years later, he made a miracle recovery. Once he got his affairs in order, he decided to waste no time and adopt you as his official child."

    show chace CP1_normal

    chace "So that’s why…"

    alon "That’s why Maja spent that long at the orphanage. He didn’t want me to tell you anything. And why should I? You were 8 at the time."

    alon "After that, it didn’t take long until the illness got to him again. He fought well."

    show alon C_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 329.ogg"
    maja "He did. Doctors said he’ll only last for four years."

    show maja C_smile

    narrator "{i}Maja smiles and wipes a tear from her eyes.{/i}"

    show chace CP1_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 330.ogg"
    maja "He lasted for twelve years."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 331.ogg"
    maja "He… He was amazing. He would always… he would always make Maja Blanca after we went to the doctor. He said it gave him strength, made him want to see the next day."

    show maja C_normal

    show alon C_smirk

    chace "Thank you for telling us this, Father."

    alon "You’re always welcome. The both of you."

    show maja C_sad

    show chace CP1_normal

    show alon C_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 332.ogg"
    maja "Father… One last question, if I may ask."

    alon "Go for it, Maja."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 333.ogg"
    maja "What happened that night? What really happened on December 23rd, twenty years ago?"

    alon "I’ll tell you everything."

    stop music fadeout 1.0

    scene bg black with fade

    "FLASHBACK - DECEMBER 23, 2003, 9:45 PM – FATHER ALON’S POV"

    play music fatherAlon_reveal

    remington "What’s this?"

    alon "It’s a DNA test. It concerns Mateo."

    narrator "{i}Belen’s face went pale, and Remington’s brows furrowed as he reached for the envelope. With shaking hands, he tore it open and scanned the results.{/i}"

    remington "He’s not mine? You… you cheated on me?!"

    narrator "{i}Belen opened her mouth, but no words came. She looked terrified.{/i}"

    belen "I didn’t mean—"

    remington "Didn’t mean to?! What do you mean?!"

    narrator "{i}Remington’s fists slammed on the table, making the dishes and cutlery rattle. He grabbed a vase from the counter and hurled it across the room, the shattering of glass echoing through the house.{/i}"

    remington "Belen, how could you keep this from me? After all these years?"

    belen "I didn’t keep anything from you! I didn’t know the truth until now, either!"

    alon "I didn’t want to deliver this news so close to Christmas, but Remington deserves to know the truth, Belen."

    remington "You lied to me, Belen! These results DON’T LIE!"

    belen " I didn’t lie to you, Remington! I didn’t know!"

    remington "It’s impossible for you to not know this, Belen!"

    narrator "{i}Belen’s tears began to flow freely now, her sobs wracking her body.{/i}"

    belen "Please, Remy, I love you. It was a mistake—"

    narrator "{i}Remington spat.{/i}"

    remington "A mistake?! A mistake that’s cost me four years of my life! And now, what? You expect me to just accept it?"

    remington "You’ve made a fool of me, Belen. A fool! That boy isn’t even mine. All this time, I’ve raised someone else’s child—your lover’s child."

    narrator "{i}At that point, I could see where this was headed. Remington’s mind was made up.{/i}"

    remington "Either we leave this place without Mateo... or I leave alone. I don’t want anything to do with him. He’s not mine."

    narrator "{i}Belen stared at him, her face frozen in shock.{/i}"

    belen "What are you saying?"

    remington "I’m saying we go to the States like we planned, but without him."

    remington "Or I go without you and Chace. It’s your choice."

    belen "But… I can’t leave, Mateo. He’s our son, and-"

    narrator "{i}He picked up the envelope and waved it at her face.{/i}"

    remington "Then what is this, Belen… WHAT IS THIS?!"

    remington "I don’t want anything to do with Mateo anymore. I can’t. Not after this. I can’t look at him without seeing you and your… infidelity."

    narrator "{i}Belen wept bitterly, tears streaming down her face.{/i}"

    belen "Don’t leave me, Remington. I’ll do anything. Just don’t go."

    belen "I… I want to go."

    narrator "{i}I felt my heart sink as the decision was made. I had hoped—perhaps all too foolishly—that Belen might choose her children, might choose to stay, to keep the family together.{/i}"

    narrator "{i}I knew that she would choose the States. She would always confide on me during confessionals about her American dream—the house, the cars, the luxury of a life she’d always dreamed of. She wanted the snow-covered holidays, the security of wealth.{/i}"

    narrator "{i}Remington can give her that. Her and her son. You, Chace.{/i}"

    remington "Then we leave. NOW. Without Mateo."

    narrator "{i}That night, after Remington stormed off to the bedroom to pack his stuff and Belen sat weeping at the kitchen table, I stayed. I stayed because I knew what I had to do.{/i}"

    "FLASHBACK - DECEMBER 23, 2003, 11:21 PM"

    belen "Chace, wake up. Anak, we have to go now."

    chace "Huh? What’s happening?"

    belen "There’s no time to explain. We’re leaving for the States with your father—immediately. Come on, get your things."

    belen "Yaya, grab Chace’s stuff. Now."

    chace "The States? Now? But... what about Christmas?"

    belen "We’ll still have Christmas, but we need to go now, okay? You want snow, right? There’s lots of snow there."

    narrator "{i}I grabbed my stuff. I see Mateo still sleeping. I walk to wake him up but mom stopped me.{/i}"

    belen "Chace, help yaya pack your stuff. Come on. We’re in a rush. White Christmas, right? Are you excited, anak?"

    narrator "{i}I immediately started grabbing my clothes and toys, and shoving them into a bag.{/i}"

    maid "That’s all his stuff, mam."

    remington "Hurry up! We don’t have time for this!"

    chace "Dad? You’re here? What about Mateo? He’s still sleeping."

    belen "Chace, please just get in the car. Let’s talk about snow! We’ll build snowmen."

    chace "Mateo! Mateo! Wake up! We’re leaving for the States!"

    mateo "Kuya? The States?"

    remington "For the love of-! Yaya! Yaya!"

    maid "On it, sir."

    narrator "{i}Dad grabs me and starts carrying me. My mom carries all of my stuff out the door. We enter the car outside.{/i}"

    remington "You’re coming with us, Chace."

    remington "Make sure every bit of his stuff is there, Yaya. Every last bit."

    narrator "{i}I watch as the maid load our bags into the trunk. Mom gets into the car.{/i}"

    belen "Aren’t you excited, Chace? We’re going to see snow! Imagine the white Christmas, all the snowflakes falling, and we’ll build snowmen together!"

    chace "Mom! Where’s Mateo? Mom! *almost crying*"

    narrator "{i}I saw Mateo ran toward the front door, but the maid stopped him. I roll down the car window.{/i}"

    mateo "Mom! Dad! Kuya!!"

    chace "Mateo!! *crying* Dad, why isn’t Mateo coming with us? DAD!"

    remington "Pft. Belen! Calm him down as I start this thing! I told you we shouldn’t have woken him up!"

    belen "Chace, anak. You love snow, right? We’ll still have Christmas there."

    narrator "{i}I watch Mateo through the window, still in his pajamas, crying. I see the maid and the man who was with mom and dad earlier.{/i}"

    chace "Mateo!! *crying*"

    mateo "Kuya!! *crying*"

    alon "…"

    remington "Roll the damn car window up, Belen!"

    chace "Mateo… *crying*"

    show bg pool_night with fade

    show chace CP1_normal at left 
    show maja C_normal at right
    show alon C_normal
    with dissolve

    show alon C_sad

    narrator "{i}Father Alon bows his head, his robe rustling as he shifts uncomfortably.{/i}"

    show chace CP1_sad

    show maja C_sad

    alon "I’m sorry for bringing up past trauma. I never wanted to hurt either of you."

    narrator "{i}I can’t even bring myself to respond at first, my mind spinning with the memories rushing back. I glance at Maja. She’s standing beside me, yet I can only imagine what she’s feeling right now.{/i}"

    alon "I know this is hard on you Maja. And also to you as well, Chace."

    show alon C_normal

    narrator "{i}After a few minutes, Maja stands up, steps forward and hugs Father Alon tightly.{/i}"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 334.ogg"
    maja "Thank you, Father Alon, for telling me the truth."

    narrator "{i}After a moment, Maja pulls away, her eyes meeting mine.{/i}"

    stop music fadeout 1.0

    play music ocean_waves

    show maja C_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 335.ogg"
    maja "I... I need to be alone for a bit, kuya."

    narrator "{i}Before I can say anything, she turns and walks toward the beach, her steps slow, as if she’s processing everything.{/i}"

    hide maja C_normal with dissolve

    narrator "{i}I watch Maja’s figure fade into the distance, her silhouette illuminated by the soft glow of the moon.{/i}"

    narrator "{i}I glance at Father Alon, who’s staring off in the direction Maja disappeared. His expression is hard to read. Is he sad? Is he regretful? I don’t know. He hasn’t moved since Maja hugged him.{/i}"

    chace "I should go to her, shouldn’t I?"

    narrator "{i}Father Alon’s eyes finally meet mine. He smiles softly.{/i}"

    show alon C_smirk

    alon "Only you know what your sister needs right now, Chace. But give her a moment, let her breathe. She’s strong, but this is a lot."

    show chace CP2_sad

    chace "But… what do you think I should do, Father? I don’t know what to do…"

    alon "I think she just needs some time. Give her a moment to take it all in. But don’t leave her too long, Chace. She needs to know you’re still there for her."

    show alon C_normal

    narrator "{i}He gives a gentle nod.{/i}"

    alon "I’ll excuse myself, Chace. Cleaning of the church is still ongoing. I need to help."

    alon "And don’t worry, tomorrow is another day. The midnight mass on the 24th will be special. I believe there will be healing."

    narrator "{i}He pauses, then looks back for a bit.{/i}"

    alon "See you. And oh, thank you for everything tonight."

    show chace CP1_smile

    chace "Thank you, Father. For everything."

    hide alon C_normal with dissolve

    show chace CP2_sad

    narrator "{i}I close my eyes and sigh. The tension in my chest didn’t ease. I had left her once. And now? I didn’t want to fail her again.{/i}"

    narrator "{i}So I decided to wait. I took a deep breath and sat down on one of the pool chairs, the cool air of the evening wrapping around me. Could I give her the space she asked for without abandoning her, even emotionally?{/i}"

    narrator "{i}Minutes passed. Each one felt like an hour. The sound of the ocean was steady, but my thoughts were anything but. What if this had all been too much for her?{/i}"

    narrator "{i}With a sigh, I decide it’s time to go after her. I make my way toward the beach, the sand cool beneath my feet.{/i}"

    show chace CP1_normal

    narrator "{i}This is Boracay at night—alive with energy, yet you could tell that people are already preparing for Christmas Eve tomorrow.{/i}"

    narrator "{i}People are already wearing santa hats and various holiday music drifts from the bars and restaurants nearby, lively and full of energy.{/i}"

    narrator "{i}Strings of fairy lights hang from the palm trees, swaying gently with the breeze.{/i}"

    narrator "{i}It doesn’t take long to spot her. She’s standing by herself, just beyond the reach of the water, where the sand is soft and untouched by the tide. The moonlight bathes her in a pale glow, highlighting the contours of her face.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 30 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 30 
    with dissolve
    window show

    narrator "{i}For a moment, I hesitate. I can’t help but wonder if I’m the right person to comfort her. I’ve been absent for so much of her life—what right do I have to show up now and expect to make things better?{/i}"

    narrator "{i}I approach quietly, not wanting to startle her. I take in the sound of the waves.{/i}"

    narrator "{i}For a while, neither of us speaks. We just stand there, watching the tide pull in and out, the water shimmering under the moon.{/i}"

    show bg beach_night with dissolve

    show maja C_normal at right with dissolve

    show maja C_sad

    show chace CP1_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 336.ogg"
    maja "Kuya, do you think they ever regretted it?"

    narrator "{i}Her question hits me hard. I’ve asked myself the same thing for years—why they left her, how they could live with that decision.{/i}"

    chace "I don’t know. I wish I could answer that, Maja."

    narrator "{i}As we stand in silence, the sound of the waves gently washing up on the shore, I could sense Maja was lost in her thoughts.{/i}"

    play music moonlit

    narrator "{i}Her hand reaches up to wipe at her face, but I could see the faint shimmer of tears starting to form in her eyes.{/i}"

    narrator "{i}She keeps looking up at the stars, trying to steady her breath.{/i}"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 337.ogg"
    maja "I… I’m just so happy that you’re here, kuya Chace. I missed you so much."

    show maja C_sad

    narrator "{i}As she stands there, I could see her trying to hold back, trying not to let the emotions overwhelm her.{/i}"

    narrator "{i}A small sob escapes her, and she brings her hand to her face again, this time to cover the tears that were falling freely now.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 338.ogg"
    maja "I thought you’ve forgotten about me already… I-"

    narrator "{i}Her shoulders shakes lightly, and her breaths came in shallow gasps as she struggles to keep herself together.{/i}"

    show maja C_normal

    menu:
        "Patiently wait for her to finish.":

            show maja C_sad

            narrator "{i}I could tell that this moment wasn’t about me swooping in to comfort her, but about giving her the room to feel what she needed to feel.{/i}"

            narrator "{i}I shifted my weight and stood up slowly, careful not to make too much noise as I moved a few steps back.{/i}"

            narrator "{i}This was her moment—her time to release everything she’d been holding in.{/i}"

            narrator "{i}I know she was strong. She doesn’t need me. She’d made it through so much on her own.{/i}"

            narrator "{i}After a few minutes, her sobs quiet, and she wipes her face with the back of her hand.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 339.ogg"
            maja "I’m sorry. I didn’t mean to break down like that."

            show chace CP1_sad

            chace "You don’t have to apologize, Maja. You’ve been through a lot."

            show maja C_normal

            show maja C_smile

            narrator "{i}She manages a weak smile.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 340.ogg"
            maja "I missed you, kuya. So much."

            jump common18
        "Hug her.":
            $maja_rel+=2

            show maja C_sad

            narrator "{i}I could feel a pull inside me, a natural instinct to comfort her, to let her know that everything was okay now.{/i}"

            narrator "{i}She was my sister, after all. All those years apart hadn’t changed that.{/i}"

            narrator "{i}I move closer to her, my movements slow, careful. When I reach out, I gently place a hand on her shoulder.{/i}"

            show 46 at truecenter zorder 10 with dissolve
            narrator "{i}I slide my arm around her and pull her into a hug, her head resting against my shoulder.{/i}"

            chace "I’m here, Maja. And I’m not going anywhere."

            narrator "{i}I hold her for a while, neither of us saying anything. The stars above us twinkle quietly.{/i}"

            narrator "{i}Eventually, her tears slow down, and she pull back slightly, her eyes red but her expression more at peace.{/i}"

            show maja C_normal

            narrator "{i}After a long moment, Maja pulls back slightly, giving me a small, tearful smile.{/i}"

            voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 341.ogg"
            maja "Thank you, kuya. I just... I didn’t realize how much I missed you until now."

            hide 46 with dissolve

            jump common18

    label common18:
        show maja C_sad

        show chace CP1_sad

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 342.ogg"
        maja "All those years... I thought about you almost every day."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 343.ogg"
    maja "Every Christmas, every birthday, I wondered where you were. If you were thinking about me. If you were okay."

    chace "I never stopped thinking about you, Maja. I missed you too. More than you know."

    chace "Every day, I wished things were different. I wished I could’ve found you sooner. But now—now I’m here, and I’m not going anywhere."

    narrator "{i}She wipes at her eyes with the back of her hand, sniffling a little.{/i}"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 344.ogg"
    maja "I know, kuya. I know. I just… I’m happy you’re here now. I never thought we’d be together again like this."

    narrator "{i}We sat in silence for a while longer, the sound of the holiday songs played in the speakers of restaurant and clubs filling the quiet spaces between us.{/i}"

    show maja C_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 345.ogg"
    maja "I’m sorry for getting all emotional, kuya. I just keep repeating it but I’m just… I’m really happy."

    show chace CP1_smile

    chace "You don’t need to apologize."

    narrator "{i}I reply, brushing a stray lock of hair from her face.{/i}"

    show maja C_smile

    chace "We’ve both been through a lot. It’s okay to feel it all."

    stop music fadeout 1.0

    show chace CP1_shocked

    recep_juan "Oh come all ye faithful! Joyful and triumphant!"

    narrator "{i}A familiar Christmas tune—O Come All Ye Faithful—but sung off-key, broke the tension.{/i}"

    show maja C_happy

    narrator "{i}We both paused, our heads turning toward the source of the sound. Maja let out a small, unexpected laugh{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 346.ogg"
    maja "Hahahahaha! Oh my god. Really?"

    show chace CP2_smile

    chace "Who gave that guy a mic? Seriously. It’s bad enough to make me feel better about my singing skills."

    recep_juan "Oh come ye!! Oh come ye to Bethlehem! Come and behold him! Born the king of angels!"

    show chace CP1_normal

    show chace CP1_smile

    narrator "{i}Maja grins, chuckling.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 347.ogg"
    maja "Maybe it’s a sign to go back inside before we hear more."

    show maja C_normal

    show bg hotelRoom_lightsOff with dissolve

    play music sleeping_at_hotelroom

    narrator "{i}When we reach the hotel, I notice a message from Isagani on my phone. He had ordered burgers for us in our room, clearly trying to make the night more relaxed after everything. Maja smiles at the mention of food.{/i}"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 348.ogg"
    maja "Go enjoy your night with him, kuya. I think I’m going to just rest for a while."

    narrator "{i}She yawns. After we said our goodnights, I headed back to my room. Isagani was there, already flipping through the menu, a relaxed grin on his face.{/i}"

    hide maja C_normal
    show isagani C_normal at right 
    with dissolve

    show isagani C_smile

    isagani "I got us some burgers. You look like you could use a good meal after today. I’m thinking of ordering some milkshakes though."

    chace "You're not wrong. I might pass on the milkshakes though."

    show isagani C_normal

    isagani "How’s Maja?"

    show chace CP1_sad

    chace "She’s okay, I think. We talked to Father Alon, and she’s processing everything."

    show isagani C_smile

    isagani "That’s good. You two are figuring it out. That’s all that matters."

    narrator "{i}We ate quietly for a while, the room filled with the soft hum of the air conditioning and the occasional holiday jingle from somewhere in the hotel.{/i}"

    show isagani C_shy

    isagani "You’re… still leaving on the 26th, right?"

    show chace CP1_sad

    narrator "{i}I lower my gaze, taking a slow bite of my burger before looking back at him. The thought of leaving him feels like a weight on my chest.{/i}"

    chace "Yeah... December 26th, 1:12 AM. I’m sorry, Isagani. If I could, I’d stay here with you and Maja. But because of work and-"

    show isagani C_sad

    narrator "{i}Isagani looks down and shrugs. He holds my hand.{/i}"

    isagani "*sighs* I.. I wish… Bah."

    narrator "{i}He trails off, shaking his head and waving it away.{/i}"

    isagani "Anyway, let’s just eat, Chace."

    show chace CP1_normal
    show isagani C_normal

    narrator "{i}We continue to eat in silence. After eating though, Isagani pointed to my laptop.{/i}"

    show isagani C_smile

    isagani "How about some Reflection Link? I can help you with some puzzles."

    show chace CP1_happy

    chace "Totally! Lemme boot up my laptop!"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 43 at truecenter
    with dissolve

    narrator "{i}For the next few hours, we lost ourselves in the world of Reflection Link.{/i}"

    isagani "Talk to Brenton. Make sure you talk to April afterwards. She’ll give you a clue."

    hide white_overlay
    hide 43
    with dissolve

    show isagani C_happy

    narrator "{i}Isagani kept trying to show off with overly complex strategies, only to fail spectacularly half the time, which made us both double over in laughter.{/i}"

    narrator "{i}I caught myself looking over at him — and I realized how much he had become a part of my life in a way I hadn’t expected.{/i}"

    narrator "{i}The hours flew by.{/i}"

    stop music fadeout 1.0

    jump part9

label part9:
    scene bg black with fade

    "DECEMBER 24, 2023 (1 day before Christmas)"

    show bg sunny_side_cafe with dissolve

    play music chilling

    show chace CP1_normal at left
    show isagani C_normal at midleft
    show maja C_normal at midright
    show white at right
    with dissolve

    narrator "{i}We arrived at The Sunny Side Café. Joon-ho had been talking about it all morning, clearly excited to visit. I feel bad though. The last time I went here, it was only with Maja.{/i}"

    manager "Welcome to the Sunny Side Café! Merry Christmas!"

    narrator "{i}The four of us—me, Maja, Isagani, and Joon-ho—settled into a table by the window.{/i}"

    show white C_smile

    joonho "I’ve been craving something hearty for a while."

    show isagani C_happy

    isagani "Tired of hotel food, Joon? Hahaha."

    show isagani C_normal

    show white C_normal

    joonho "I won’t say tired. More of like, I want something new for a change. And also, I heard Noel works here. I’ll order something for him too so he can join us. What do you guys want?"

    show maja C_smile

    narrator "{i}I looked over at Maja, who seemed lost in thought but smiled as she scanned the options.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 349.ogg"
    maja "You know I absolutely need to have the ube pancakes again. It was too good last time."

    show isagani C_shy

    isagani "Last time? You guys came here without us?"

    show maja C_annoyed

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 350.ogg"
    maja "Gani, we already told you that a couple of days ago. Remember?"

    show maja C_normal

    show isagani C_smile

    isagani "Nah. I’m only kidding. I might go for the Kitayama Beef Tapsilog. Something savory and filling. What about you, Joon?"

    show white C_smile

    joonho "I’ll go for the Big Breakfast Plate—eggs, bacon, sausage, sourdough toast. You know, the works. And for Noel, I’ll order the Chorizo Hash with a poached egg on top. He’ll love that."

    show isagani C_normal

    joonho "What about you, Chace? Anything that catches your attention?"

    show chace CP1_smile

    chace "I think I’ll go for The Sunny Side Café Roesti. I’m going for the special, obviously. I need to try it."

    narrator "{i}Noel soon walked over, his familiar warm smile lighting up his face as he greeted us.{/i}"

    show noel at center with dissolve

    show noel confused

    noel "Hey, guys! Good to see you all here. You ready to order? Wait… Where’s Liang?"

    joonho "With Perla and his family. They’re having a Christmas breakfast together."

    show noel smug

    noel " That’s great! Well, it is Christmas Eve. Too bad some of us have to work. Haha. Anyway, what can I get you guys?"

    narrator "{i}Noel scribbled down the orders of me, Maja and Isagani, then looked at Joon-ho who handed him his menu.{/i}"

    joonho "I’ll take the Big Breakfast Plate, and you know what? I’m ordering the Bacon and Mango Grilled Cheese for you, Noel. You gotta join us. We’re not letting you serve us all day."

    narrator "{i}Noel hesitated, a bashful smile tugging at his lips.{/i}"

    show noel confused

    noel "Are you sure, bro? I’m on shift..."

    isagani "Come on, man. You’ll get a break soon, right? When Father Alon comes, you should join us."

    show noel smug

    noel "Okay, okay. I’ll make sure to take a break when he arrives."

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 351.ogg"
    maja "You deserve it, Noel."

    hide noel with dissolve

    narrator "{i}As Noel headed off to put in our orders, I leaned back in my chair. Maja was looking out at the beach, her fingers absently tracing the edge of her coffee cup. Isagani leaned back in his chair, his foot nudging mine under the table as he stretched out.{/i}"

    narrator "{i}Joon-ho realized that he hasn’t ordered for Father Alon yet. Good thing Isagani knows what he would like. The Kitayama Beef Tapsilog.{/i}"

    show chace CP1_sad

    chace "I’ve been meaning to tell you all… I’ll be heading back home on the 26th."

    show maja C_sad

    show isagani C_sad

    narrator "{i}Everyone at the table looked at me, their smiles fading slightly. Maja’s expression was the first to change—her brow furrowed, and her hand quickly reached for mine across the table, squeezing it gently.{/i}"

    show white C_sad

    narrator "{i}Joon-ho leaned back in his chair, the smile slipping from his face.{/i}"

    joonho "So soon? I thought you’d stay longer. We were just getting used to having you around."

    narrator "{i}Isagani's foot nudged mine again under the table. He seemed a bit… quiet.{/i}"

    show isagani C_sad

    isagani "…"

    chace "Yeah, sooner or later, I have to get back. My boss has been patient, but I can't stay on leave forever."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 352.ogg"
    maja "Can you do at least until New Years, kuya?"

    show maja C_sad

    narrator "{i}Maja's grip tightened on my hand. She didn’t say anything at first, but I could feel her sadness. We had only just rebuilt our relationship, and the thought of leaving so soon after everything made me feel guilty.{/i}"

    show chace CP2_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 353.ogg"
    maja "But I understand. You’ve got your own life back home. It's just… I missed you so much, and now…"

    isagani "I really wish you could stay longer, Chace."

    show maja C_normal

    joonho "Too bad Liang isn’t here. He’d probably scold me for bringing this up at breakfast."

    show white C_smile

    narrator "{i}Everyone chuckled softly at that.{/i}"

    show chace CP1_smile

    show isagani C_smile

    chace "He probably might, heh."

    narrator "{i}Before I could say anything more, Father Alon arrived. He was wearing his usual tank top and shorts.{/i}"

    show chace CP1_normal at left_1
    show isagani C_normal at left_2
    show maja C_normal at Position(xcenter=0.40, yalign=1.0) 
    show white at right_1
    with move

    show alon ST_normal at right_2
    with dissolve

    narrator "{i}He greeted us warmly, pulling a chair over to join the table.{/i}"

    alon "Good morning. I hope I’m not too late."

    show maja C_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 354.ogg"
    maja "Hello, Father. Good morning."

    narrator "{i}Isagani hugged Father Alon. Maja stood up to hug him too.{/i}"

    joonho "You’re just in time, Father. Speaking of which, here’s our food!"

    show isagani C_happy

    narrator "{i}Noel came over with our food, carefully balancing each plate and I could see Joon-ho watching him with eager eyes. As he set the plates down, Isagani smiled widely.{/i}"

    show noel at right_3 with dissolve

    show noel smug

    noel "Morning, Father. So happy to see you here."

    narrator "{i}He came forward and hugged Father Alon.{/i}"

    narrator "{i}Joon-ho raised a hand to call over the manager.{/i}"

    joonho "We ordered more food. We’d like to have Noel join us, if that's okay."

    narrator "{i}The manager smiled as he nodded.{/i}"

    manager "Yeah yeah. It’s Christmas Eve. I was planning on making him leave early anyway."

    manager "Besides, as long as you're ordering more, I really don’t care."

    noel "Thanks, sir! I’ll be quick."

    manager "Take your time, Noel. It’s not as if anyone’s here, anyway. Might as well close shop early today."

    manager "Enjoy your meal."

    joonho "Do you normally have guests here at this time, Noel?"

    noel "During the Christmas season, yeah. But on Christmas Eve, not really. People are too busy getting ready for the big day."

    alon "Makes sense. The holiday’s all about family, so most people would rather be at home with loved ones than eating alone in a café. Unless you’re spending it by yourself, that is."

    narrator "{i}The food looked amazing. Maja, who was already pulling out her phone to take pictures. She angled the camera, making sure to get the best shot of each dish.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 15 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 15 
    with dissolve

    show chace CP1_angry2

    chace "Do you really need to take pictures of every single dish, Maja?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 355.ogg"
    maja "Of course, kuya! Look at the presentation!"

    show white C_smile

    joonho "They all look amazing."

    noel "Haha. We pride ourselves on making sure each dish looks spectacular."

    narrator "{i}Isagani sighed dramatically, eyeing his meal like a lion watching its prey.{/i}"

    show isagani C_angry

    isagani "Maja, can we eat already? I’m starving."

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 356.ogg"
    maja "Just one more picture, Gani. You know the drill."

    alon "Shouldn’t you young ones pray before eating?"

    show chace CP1_smile

    show isagani C_normal

    narrator "{i}Joon-ho and I exchanged amused glances while Noel smiled quietly.{/i}"

    narrator "{i}We started eating, and as expected, the food was just as delicious as it looked—beautiful and full of flavor.{/i}"

    manager "I hope you enjoy listening to some holiday tunes!"

    noel "Thanks, boss!"

    narrator "{i}As a mix of Christmas songs played in the background, Isagani, Noel, and Maja were deep in conversation with Father Alon.{/i}"

    narrator "{i}To my surprise, Joon-ho, even though he wasn’t from the orphanage, was managing to keep up with the chatter. And, of course, I wasn’t falling behind either—it felt like we were all catching up like old friends.{/i}"

    isagani "Oh, by the way, Father… How are the preparations for the Midnight Mass coming along?"

    narrator "{i}Noel perked up, his interest clear.{/i}"

    show noel confused

    noel "Yeah. How’s Luningning, Father? Is she doing alright?"

    show chace CP1_shy

    chace "Luningning? Who’s that?"

    alon "Luningning is our lead singer for the Midnight Mass. Unfortunately, she needs to take care of her parents. They fell ill from the storm yesterday, though it’s nothing too serious."

    show maja C_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 357.ogg"
    maja "OMG! Luningning! I remember her! How is she though? I hope she’s doing okay."

    alon "She’s fine. She just needs to be with them, of course, but it leaves us without someone to sing for the mass."

    narrator "{i}Everyone paused for a moment, processing the news. Maja lowered her fork, a thoughtful look crossing her face.{/i}"

    noel "Her parents are okay though, right?"

    alon "Yes, they’ll recover. But she won’t make it tonight. It’s left us in a bit of a bind. We were hoping to find someone who might be able to step in."

    joonho "What about you, Noel? You’ve got a great voice."

    narrator "{i}Noel looked a little flustered by the suggestion, shaking his head.{/i}"

    noel "I’ve been to the rehearsals. The piece is meant to be sung by a woman, I’m afraid. If it was a male role, I would be glad to fill in."

    manager "Hahaha. Don’t you mean more than glad? If it was a male song, Noel would have stolen the song from the singer himself!"

    narrator "{i}We chuckled at the sudden interruption from the manager.{/i}"

    show noel smug

    noel "Yeah, more than glad. You know me boss."

    isagani "But if there’s no one to accept the spot, would you be down?"

    narrator "{i}Maja exchanged a glance with me.{/i}"

    show maja C_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 358.ogg"
    maja "Hmm… Well, I would love to try. If that’s okay."

    show chace CP1_happy

    show isagani C_happy

    narrator "{i}Everyone broke into smiles and nods of approval. Joon-ho straightened up in his chair.{/i}"

    alon "Really? Praise the Lord!"

    isagani "That’s amazing, Maja! It’s been a while since you sang."

    show chace CP1_smile

    show isagani C_smile

    show maja C_blush

    narrator "{i}Maja blushed a little but nodded confidently.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 359.ogg"
    maja "Well, I’ll need a bit of practice, but I’m happy to help."

    show white C_shy

    joonho "Y-You’d sound great, Maja. You should do it."

    show white

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 360.ogg"
    maja "You think so, Joon-ho?"

    show maja C_normal

    show white C_smile

    narrator "{i}Joon-ho gave a small smile.{/i}"

    joonho "Yeah… I think so."

    show white

    noel "I’ll be there to help with whatever you need, Maja."

    alon "The band missed you, Maja. I’ll let them know that you’re stepping in, and we can meet for a quick rehearsal later this afternoon. I’ll make sure it’s not too stressful."

    narrator "{i}Father Alon gave Maja a quick recap of the band’s performances. Noel sharing his experience playing with the band. Also, I can’t help but notice Joon-ho begin being awkward around her, his fork moving absentmindedly as he fumbled through his food.{/i}"

    narrator "{i}And… Isagani wouldn’t stop nudging my foot under the table.{/i}"

    scene bg hotelRoom_lightsOn with fade

    stop music fadeout 1.0

    play music sleeping_at_hotelroom

    show chace CP1_normal at left
    show isagani C_normal at right
    with dissolve

    narrator "{i}After we finished our meal and said our goodbyes, we headed back to our rooms. Isagani walked beside me.{/i}"

    show isagani C_smile

    isagani "Did you see Joon-ho back there? He’s starting to be awkward around your sister."

    show chace CP2_smile

    narrator "{i}I chuckled softly, glancing back at Joon-ho, who had fallen a few steps behind us.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    show maja C_normal at left
    show white at right
    with dissolve

    show maja C_smile

    show white C_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 361.ogg"
    maja "See you later, guys."

    joonho "Fine. Take care at your rehearsal."

    hide maja C_normal
    hide white
    show chace CP1_normal at left
    show isagani C_normal at right
    with dissolve

    narrator "{i}When we arrived back at the hotel room, it was just 9:31 AM. As soon as we stepped through the door, Isagani pulled me into a tight hug.{/i}"

    show chace CP1_blush

    chace "Isagani..."

    show isagani C_sad

    isagani "I… *grumbles* just want to make this last. Is it okay if we spent this time, just the two of us?"

    narrator "{i}He murmured softly, resting his chin on my shoulder.{/i}"

    show isagani C_shy

    narrator "{i}I hugged him back.{/i}"

    show chace CP1_smile

    show isagani C_smile

    chace "Yes. I want to, Isagani."

    narrator "{i}We ended up spending the entire day together in the room, wrapped up in each other.{/i}"

    narrator "{i}We curled up in bed in a tender embrace, lost in the comfort of simply being close.{/i}"

    narrator "{i}When lunchtime rolled around, Bebot arrived with room service—a tray stacked with food that Isagani ordered for us both.{/i}"

    show bebot normal at center with dissolve

    show bebot talking

    bebot "Here is your order: crispy adobo flakes with garlic rice and a side of soup, and a platter of baby back ribs."

    hide bebot normal with dissolve
    
    show chace CP1_shocked

    chace "Baby back ribs? I didn’t order that."

    isagani "I ordered it. Because you’re my baby."

    narrator "{i}That’s the most ridiculous and ugliest pick-up line I’ve ever heard in my entire life. I could just die. But it’s Isagani.{/i}"

    show chace CP1_blush

    chace "Aww. Thank you, Isagani. You’re so sweet!"

    narrator "{i}We also watched Gnome Alone together. I just told him that it was my favorite Christmas movie, so he downloaded it on his phone. Did he download it legally? I… refuse to answer.{/i}"

    window hide
    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 52 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 52 
    with dissolve
    window show

    narrator "The gnome family, brightly colored with little pointed hats, is rushing through their oversized mushroom house in a panic, trying to catch their flight. The mom-gnome scurries around, packing bags full of gardening tools and gnome-sized snacks."

    show isagani C_stretch_confused

    show chace CP1_normal

    isagani "Where are they going?"

    show chace CP1_happy

    chace "I don’t know honestly. I didn’t pay attention. Here’s the best part!"

    narrator "The mom-gnome stands in the middle of the airport, eyes wide as she realizes something crucial is missing."

    momgnome "KEVIIIIIIIN!!!!"

    narrator "Oh no! The mom-gnome is frozen in horror as the other gnomes gasp in unison. The gnome family forgot Kevin! The gnome is left at home alone!"

    narrator "A cutaway to Kevin, the tiniest gnome in the house, shows him peacefully snoozing in a bed made out of a flower petal. Will he discover the true meaning of Christmas? Stay tuned!"

    isagani "Wait... How did they forget Kevin? He's the tiniest one! Wouldn't they notice him missing?"

    show chace CP1_smile

    chace "It’s the magic of gnome cinema, babe."

    show chace CP1_blush

    show isagani C_smile

    isagani "Hahaha. Babe?"

    show isagani C_normal

    chace "I-I meant Isagani!"

    show chace CP1_normal

    show chace CP1_smile

    show isagani C_smile

    narrator "{i}The hours flew by as we lounged in bed, talking, laughing, and cuddling. Every touch, every glance, felt like a promise to hold onto these memories.{/i}"

    stop music fadeout 1.0

    scene bg black with fade

    "DECEMBER 24, 2023, 8:15 PM."

    show bg hotel_buffet with dissolve

    play music promise_xmas_day

    show chace CP1_normal at left
    show isagani C_normal at right
    with dissolve

    narrator "{i}Liang called us to meet together at the Christmas dinner at the buffet. The hotel have a special menu since it's Christmas.{/i}"

    show isagani C_happy

    show chace CP1_smile

    liang "Guys, let’s have Christmas dinner together! My treat! Perla, Keef and Noel will be there. Father Alon can’t come sadly. But let’s have Noche Buena!"

    narrator "{i}As Isagani and I make our way down to the buffet area, the air feels alive with the anticipation of Christmas.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    show recep_juan normal
    with dissolve

    show recep_juan smiling

    recep_juan "Merry Christmas, sir! Ho ho ho!"

    hide recep_juan normal
    show chace CP1_normal at left
    show isagani C_normal at right
    with dissolve

    narrator "{i}The scent of roasted meats, rich sauces, and warm bread filled the air. The hotel had outdone itself with the festive atmosphere.{/i}"

    narrator "{i}Red and gold tablecloths adorned the tables, while miniature Christmas trees sat on each one, twinkling with lights. A rich aroma of cinnamon and gingerbread wafted from the dessert station.{/i}"

    narrator "{i}Christmas paella with bright red and green peppers, and the heavenly scent of lechon roasting nearby.{/i}"

    narrator "{i}The dessert section is piled up with bibingka, puto bumbong, and ensaymada. There’s a chocolate fountain, a tower of fruit, and even a spread of imported cheeses, which Isagani is immediately eyeing with interest.{/i}"

    show isagani C_happy

    isagani "Ooh! I’m definitely going for that. I need to tall Maja so we can go together."

    narrator "{i}I spot Joon-ho first, sitting at one of the round tables near the windows that overlook the beach. Joon-ho is already munching on a plate of Christmas ham, looking content but lost in thought.{/i}"

    narrator "{i}Liang sits beside him, practically vibrating with excitement as he talks to Perla. Maja is beside them, busy taking pictures of the setup with her phone. Noel is sitting next to Maja, giving her some pointers.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    show white at left
    show liang at center
    show perla at right
    with dissolve

    show liang C_happy

    liang "Chace! Isagani! You’re here!"

    show perla C_happy

    show white C_smile

    perla "Hey guys!"

    hide white
    hide liang
    hide perla
    show chace CP1_normal at left
    show isagani C_normal at midleft
    show maja C_normal at midright
    show noel at right
    with dissolve

    show maja C_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 362.ogg"
    maja "Hey kuya! Come! Sit with us!"

    chace "How was the rehearsal, Maja?"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 363.ogg"
    maja "It was great, I guess. I got the song memorized now."

    show noel smug

    noel "We need to practice a couple more times. But all in all, it’s going well."

    show isagani C_smile

    isagani "How was the family breakfast, bro?"

    hide chace CP1_normal
    hide isagani C_normal
    hide maja C_normal
    hide noel
    show white at left
    show liang at center
    show perla at right
    with dissolve

    show liang C_happy

    liang "Bro Gani! It was alright. It was nice. Perla cooked for all of us though."

    show perla C_happy

    perla "Yeah, but the food here is way better. Let’s go! Let’s get more food!"

    hide white
    hide liang
    hide perla
    show chace CP1_normal at left
    show isagani C_normal at midleft
    show maja C_normal at midright
    show noel at right
    with dissolve

    narrator "{i}Isagani nudges me.{/i}"

    show isagani C_smile

    isagani "Let’s grab some food now."

    hide maja C_normal
    hide noel
    show chace CP1_normal at left
    show isagani C_normal at right
    with dissolve

    narrator "{i}We make our way to the buffet and get some food. I load up my plate with slices of the roast turkey, a few spoonfuls of the colorful paella, and—because it’s Christmas—a piece of lechon.{/i}"

    narrator "{i}A few guests approach us with warm smiles.{/i}"

    male_1 "Merry Christmas to you!"

    woman_1 "Merry Christmas!"

    show chace CP1_smile

    narrator "{i}I smile and nod. I see a familiar figure coming up. It was Keef! He meets my gaze and nods.{/i}"

    show keef with dissolve

    show keef C_smile

    keef "Hey, Chace. Isagani. You made it just in time."

    show chace CP1_shocked

    chace "Keef! You’re performing?"

    narrator "{i}Keef strums his guitar and smirks.{/i}"

    keef "What do you think?"

    narrator "{i}He gives me a playful wink.{/i}"

    keef "Grab a seat, I’m about to start. I’ll catch up with you guys after the set."

    hide keef with dissolve

    narrator "{i}As I head back to my table, I notice more hotel guests exchanging holiday greetings.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    show white at left
    show liang at center
    show perla at right
    with dissolve

    narrator "{i}Joon-ho rolls his eyes as he watches Maja take another picture of her plate.{/i}"

    show white C_angry

    show perla C_annoyed

    joonho "Are you ever going to eat that food, or is it just for show? You’ve taken five pictures now."

    narrator "{i}Liang raises his glass, filled with sparkling juice, and grins at us.{/i}"

    show liang C_happy

    show white C_normal

    liang "Merry Christmas, guys! I told you this dinner would be amazing. Special buffet, beachfront view, and a live performance by Keef. What more could we ask for?"

    allChara "Merry Christmas!"

    narrator "{i}Perla leans over and whispers to Noel.{/i}"

    show perla C_happy

    perla "You should get up there and sing with Keef later."

    hide white
    hide liang
    hide perla
    show chace CP1_normal at left
    show isagani C_normal at midleft
    show maja C_normal at midright
    show noel at right
    with dissolve

    show noel smug

    noel "Oh no, one performance is enough. I’ll leave the stage to the professionals tonight. Maybe Maja?"

    show maja C_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 364.ogg"
    maja "No way! I need to rest my voice. Speaking of which, no juice for me tonight please."

    narrator "{i}As Keef begins to play softly in the background, the mood of the night shifts slightly. The lights dim in the background. The other guests clap their hands.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    hide maja C_normal
    hide noel
    show keef
    with dissolve

    show keef C_smile

    keef "Merry Christmas. Thanks for joining us tonight, everyone."

    hide keef
    show chace CP1_normal at left
    show isagani C_normal at midleft
    show maja C_normal at midright
    show noel at right
    with dissolve

    show noel smug

    show maja C_happy

    noel "Woo! Go Keef!"

    hide chace CP1_normal
    hide isagani C_normal
    hide maja C_normal
    hide noel
    show white at left
    show liang at center
    show perla at right
    with dissolve

    show perla C_happy

    perla "Go Keef!"

    hide white
    hide liang
    hide perla
    show keef
    with dissolve

    show keef C_smile

    keef "I’ve put together a special setlist just for all of you, but if you have any requests, feel free to write them down on a piece of paper and pass them up. Let’s make this night something to remember."

    stop music fadeout 1.0

    narrator "{i}Keef starts his setlist with his original song. The tables around us hum with activity as hotel guests excitedly start scribbling song titles onto small slips of paper. People are laughing, talking, and passing their requests forward.{/i}"

    hide keef
    show chace CP1_normal at left
    show isagani C_normal at midleft
    show maja C_normal at midright
    show noel at right
    with dissolve
    
    narrator "{i}A memory strikes me. Maja and I, back when we were kids, used to sing Silent Night together every Christmas.{/i}"

    show chace CP1_smile

    narrator "{i}Quietly, I pull a slip of paper from the center of the table, grab a pen, and write down “Silent Night.” I fold the paper and, with a little smile, pass it along to one of the waiters circulating through the tables.{/i}"

    show isagani C_shy

    isagani "Wow. You really sent a request?"

    show noel confused

    noel "What did you request?"

    show chace CP1_sad

    chace "Just a song Maja and I used to sing when we were kids."

    show isagani C_smile

    show maja C_smile

    narrator "{i}Isagani gives me a knowing smile, and we continue to watch as more requests are handed in from around the room.{/i}"

    show isagani C_normal

    narrator "{i}Keef finishes playing his original song, and casually glances through the stack of song requests handed to him. He sifts through the papers, a smile curling at the corner of his lips.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    hide maja C_normal
    hide noel
    show keef
    with dissolve

    show keef C_thinking

    keef "Alright, let’s see what we’ve got here."

    if keef_rel < 2:
        narrator "{i}He pauses, then chuckles to himself before looking back up at the crowd.{/i}"

        show keef C_smile

        keef "You know, I’ve got like five requests for Jingle Bell Rock—you guys really love that song, huh?"

        show keef C_surprised

        keef "Next is All I Want For Christmas Is You with four votes. And Feliz Navidad with also four votes. And we end up with Never Gonna Give You Up with 3 votes. That’s not even a holiday song, people."

        narrator "{i}The crowd bursts out laughing, some people even cheering.{/i}"

        show keef C_smile

        keef "Well, give the crowd what they want, right? This one’s for you. Merry Christmas."

        narrator "{i}Keef winks and starts strumming the familiar chords of Jingle Bell Rock, kicking off the second song of the night.{/i}"
    
        hide keef
        show chace CP1_normal at left
        show isagani C_normal at midleft
        show maja C_normal at midright
        show noel at right
        with dissolve

        show noel confused

        noel "Hey, is that the song you and Maja used to sing?"

        show maja C_annoyed

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 365.ogg"
        maja "I… don’t think we sang that, kuya. At all."

        show chace CP2_shy

        chace "*chuckles nervously* Yeah… Sorry. I guess I forgot the song name. My bad."

        show chace CP1_smile

        narrator "{i}I lean back in my chair, smiling as I sip my drink. It’s not Silent Night, but I didn’t expect him to pick mine anyway. It’s a big crowd, and Keef’s bound to have his favorites.{/i}"

        show chace CP1_normal

        narrator "{i}Still, the night rolls on with Keef playing hit after hit. He gets everyone singing along to Feliz Navidad and a lively rendition of All I Want For Christmas Is You.{/i}"

        narrator "{i}Isagani is clearly having a blast beside me, drumming his fingers on the table to the beat. Joon-ho and Maja are deep in conversation. Perla and Noel taking videos of Keef.{/i}"

        narrator "{i}Even without my request being played, the night is full of fun and good company.{/i}"
    else:
        narrator "{i}While he’s sifting throught the papers, he suddenly stops, his eyes scanning a slip of paper a little longer than the others.{/i}"

        narrator "{i}With a soft, knowing smile, he looks up, his gaze sweeping the room until it lands on me.{/i}"

        show keef C_smile

        keef "You know, sometimes it’s the classic Christmas songs that hold the most meaning. Let’s see if we can make this next one count."

        $ renpy.movie_cutscene("videos/Silent Night - Keef.webm")

        hide keef
        show chace CP1_normal at left
        show isagani C_normal at midleft
        show maja C_normal at midright
        show noel at right
        with dissolve

        narrator "{i}Maja, who had been checking her phone, glances over at me, her brows lifting as she realizes what’s happening.{/i}"

        show maja C_happy

        show chace CP1_shocked

        show isagani C_smile

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 366.ogg"
        maja "Kuya! That’s it! That’s the song! Do you remember?"

        narrator "{i}She reaches out across the table and touches my hand, and for a moment, it’s just the two of us, pulled back into the past. Those days when we were kids, singing Silent Night during Christmas, come rushing back to me.{/i}"

        narrator "{i}When the song finishes, the crowd erupts in applause.{/i}"

        show chace CP1_smile

        narrator "{i}I glance at Keef, who catches my eye and gives me a playful wink. I smile back, grateful. He knows how much this meant to us, even without me needing to say anything.{/i}"

        hide chace CP1_normal
        hide isagani C_normal
        hide maja C_normal
        hide noel
        show keef
        with dissolve

        show keef C_surprised

        keef "Next song… We have Never Gonna Give You Up with three votes. What is with you people? Aha! We have Jingle Bell Rock with 5 votes! Let’s do that."

        hide keef
        show chace CP1_normal at left
        show isagani C_normal at midleft
        show maja C_normal at midright
        show noel at right
        with dissolve

    show chace CP1_happy

    show maja C_happy

    show isagani C_smile

    narrator "{i}As the night wears on, we share more laughs, and bask in the festive spirit. The Christmas dinner feels more alive than ever.{/i}"

    narrator "{i}Keef strums the final chord of his last song, letting it fade into the evening breeze as applause fills the air. He grins, wiping a bit of sweat from his forehead as he steps off the stage. The crowd cheers him on.{/i}"

    narrator "{i}As Keef makes his way over to our table, Perla stands up to give him a hug{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    hide maja C_normal
    hide noel
    show white at left
    show liang at midleft
    show perla at midright
    show keef at right
    with dissolve

    show perla C_happy

    perla "You were amazing Keef!"

    show white C_smile

    joonho "You really killed it up there, Keef."

    show keef C_smile

    keef "Thanks, guys. Just doing my job."

    narrator "{i}Keef, ever humble, just gives a small nod and a grin. He pulls up a chair and joins us, as we continue chatting. Isagani, sitting close to me, leans back in his chair. Maja teases Keef about his setlist and talks about which songs were her favorite.{/i}"

    show liang C_happy

    liang "Now who wants to play Truth or Dare?"

    show keef C_thinking

    keef "How about two truths and one lie?"

    noel "I’d rather go with what Keef said."

    narrator "{i}We all savor the last moments of the night. We could hear the ocean waves gently lap against the shore.{/i}"

    narrator "{i}A perfect ending to the Christmas Eve dinner.{/i}"

    stop music fadeout 1.0

    scene bg hotelRoom_lightsDimmed with fade

    play music simbang_gabi

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    narrator "{i}Isagani and I wake up from a short nap. It’s now 11:30 p.m. The midnight mass is approaching fast and we know we can’t afford to miss it.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Maja and Noel are already there. C’mon Chace, we need to get going."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}I put on a shirt and Isagani pulls me up from the bed with a smile.{/i}"

    show bg hotel_reception with dissolve

    narrator "{i}As we step out into the hall, Joon-ho, Liang, Perla, and Keef are all waiting for us.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show white alternate_pose_1_sando_normal_v2
    joonho "Took you guys long enough."

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
    chace "Ehh… Sorry. I might have overslept a little. My bad."

    hide chace CP1_normal
    hide isagani C_normal
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Don’t worry, Chace. The church is just a tricycle ride away."

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "We can also walk too. It really isn’t that far."

    hide chace CP1_normal
    hide isagani C_normal
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show keef P_normal
    keef "Five to ten minutes tops."

    show white alternate_pose_1_sando_normal_v2
    joonho "Then I vote walking then. It’s much healthier that way."

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Let’s go! Can’t wait to show you my fave puto bumbong place."

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "Um… guys? I think Liang’s… well…"

    liang "Zzzzz… Zzzzzz…"

    hide chace CP1_normal
    hide isagani C_normal
    show recep_juan normal at left
    show bebot normal at right
    with dissolve

    show recep_juan smiling

    show bebot happy

    recep_juan "Merry Christmas, everyone! Take care on your way to the church!"

    show recep_juan normal

    bebot "Remember, the path to church might be chilly this morning, but nothing warms the heart quite like the season’s spirit! Ho ho ho."

    scene bg church_outside with fade

    narrator "{i}The walk to the church is calm and soothing. The dark sky stretches above us, studded with stars, and a cool breeze sweeps by, carrying the faint scent of the sea. Festive lights still twinkle along the streets.{/i}"

    narrator "{i}Soon, the church comes into view, its stained-glass windows illuminated from within, casting vibrant colors onto the ground.{/i}"

    narrator "{i}The scent of puto bumbong wafts through the air, vendors lining the front with their wooden carts, steam rising from the traditional purple rice cakes.{/i}"

    vendor "Puto bumbong kayo dyan! Puto bumbong!"

    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at center
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Hello! We’ll buy some later!"

    show liang alternate_pose_1_shirt_normal
    liang "Eyyy! Puto bumbong! Chace, you gotta try this later."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "I would love to have some! Too bad the mass will start in a few minutes."

    isagani "There’s plenty of time to have some later. Don’t worry."

    show bg church_inside with dissolve

    narrator "{i}I step into the church, the sound of the organ and faint murmur of people settling into their pews fills the air. The smell of candle wax and incense fills my nose.{/i}"

    narrator "{i}The decorations stand out – bright garlands hang across the walls, their colors popping. A large crucifix is at the top of the altar, catching my attention.{/i}"

    narrator "{i}As I sit in the pew, surrounded by my friends—Joon-ho, Keef, Perla, and Liang—I can’t help but feel a wave of melancholy settle in.{/i}"

    narrator "{i}The thought of leaving tomorrow, of heading back to the States, weighs heavily on my mind.{/i}"

    narrator "{i}The warmth of the church, the familiar faces of people I’ve grown closer to, and the festive air feel like a bittersweet farewell. I know I’ll miss this—miss them.{/i}"

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Umm… Joon-ho?"

    show keef P_normal
    keef "He’s praying, Perla. Give him a minute."

    liang "…"

    chace "…"

    keef "…"

    joonho "I’m sorry, what was that?"

    perla "N-Nothing. I’m just shocked that you carried a Bible all the way here."

    liang "He always carries a Bible around, Perla. Don’t act surprised."

    show white alternate_pose_1_sando_normal_v2
    joonho "True. I could’ve just used the app on my phone, but I’ve always liked the feel of the physical one better. Something about turning the pages just feels... grounding."

    show keef P_normal
    keef "Look at you. I’m a little jealous. I wish I was that devoted to my faith."

    joonho "Well, I do have an all-men’s Bible study group. Wanna join? Brother Isagani and Brother Noel are already a part of it."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "I-Isagani? Really?"

    show keef P_normal
    keef "Sure. Sign me up."

    joonho "As a matter of fact, all of us in our group is invited to join. Save for Maja and Perla, of course. I forgot to mention that Liang joins most of the time."

    liang "Heh… I don’t really have a choice there, boss. Most of the time I just sleep in sessions."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    chace "I… I think I’ll pass. I’m not really that religious."

    keef "Maybe Perla could start an all-girls Bible study group then. You know, balance things out."

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Hey! Why can’t I just join your group? Why does it have to be all men? I don’t see why we need separate groups."

    show white alternate_pose_1_sando_normal_v2
    joonho "Well, um… there are certain things that we, as men, might feel more comfortable sharing with each other. Personal prayer requests, struggles, that sort of thing."

    liang "Come on, boss. What’s the harm in letting Perla join just once? She won’t bite."

    show white alternate_pose_1_sando_normal_v2
    joonho "Well, fine. I don’t think Perla will cause any issue with us as well."

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Perfect! I’ll let Maja know and-"

    show white alternate_pose_1_sando_normal_v2
    joonho "M-Maja?"

    liang "What’s wrong with that? She’s part of our friend group, right?"

    show white alternate_pose_1_sando_normal_v2
    joonho "A-Absolutely not! We men are trying to pray fervently! Do you know what that means? If she’s there… some of us might not be able to focus on prayer."

    joonho "Think about it—there could be, you know… distractions."

    keef "*chuckles* Oh boy, here we go."

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile
    chace "Joon-ho… Chill, man… You’re turning red."

    keef "Yeah, man, you’re making this a bigger deal than it needs to be."

    show white alternate_pose_1_sando_normal_v2
    joonho "No girls. That’s final. Especially not Maja."

    keef "And he’s back to praying…"

    narrator "{i}My gaze drifts, and I realize I haven’t seen Maja for a while. Standing up, I scan the church, hoping to catch a glimpse of her. But no matter where I look, she’s nowhere to be found.{/i}"

    show liang alternate_pose_1_shirt_normal
    show white alternate_pose_1_sando_normal_v2
    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    show keef P_normal
    liang "Have you seen Isagani? The mass is about to start."

    narrator "{i}I keep searching, my eyes land on Isagani, sitting alone in a pew across the aisle. I move closer, just in time to hear him mutter quietly.{/i}"

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "St. Valentine, pray for me."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Hey, Isagani. The mass is about to start. Don’t you wanna come sit with us?"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Oh um… Chace. Sure. I’ll come join you guys."

    narrator "{i}He stands up and scratches his head. We walk back to the pew, side by side.{/i}"

    stop music fadeout 1.0

    play music xmas_bells

    narrator "{i}The church bells toll softly. The choir – or rather, a handful of singers begins to sing a solemn hymn.{/i}"

    narrator "{i}As the priest, Father Alon, steps to the front, the congregation rises to their feet. I spot Noel standing among the choir, dressed in a simple white robe with a gold sash, blending in with the rest of the singers{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    show alon C_normal
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    narrator "{i}It’s hard to believe this is the same Noel who was serving us burgers at Sunny Side Café just yesterday.{/i}"

    narrator "{i}The liturgy or prayer begins, and the priest recites a prayer in English, making it easy for me to follow along. Joon-ho, Isagani and Perla respond at all the right moments, their voices joining the murmured responses of the rest of the congregation.{/i}"

    noel "Response."

    hide alon C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    joonho "Lord, graciously hear our prayer."

    narrator "{i}I don’t say anything. I was just watching the ceremony unfold. Liang was doing the same.{/i}"

    narrator "{i}Father Alon steps forward to the pulpit, his Carmelite robe flowing gracefully as he moves.{/i}"

    hide white
    hide liang
    hide perla
    hide keef
    show alon C_normal
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    alon "In the name of the Father, and of the Son, and of the Holy Spirit."

    noel "Amen."

    alon "The grace of our Lord Jesus Christ, the love of God, and the communion of the Holy Spirit be with you all."

    noel "And also with you."

    narrator "{i}Father Alon reads something from the Bible.{/i}"

    alon "And there were shepherds living out in the fields nearby, keeping watch over their flocks at night. An angel of the Lord appeared to them, and the glory of the Lord shone around them, and they were terrified."

    alon "But the angel said to them, ‘Fear not. For behold, I bring you good tidings of great joy, which shall be to all people.. Today in the town of David a Savior has been born to you; he is the Messiah, the Lord. This will be a sign to you: You will find a baby wrapped in cloths and lying in a manger.’"

    alon "The Gospel of the Lord."

    noel "Praise to you, O Lord Jesus Christ."

    show alon C_smirk

    alon "Tonight, we remember that moment from Luke 2, where the angels of the Lord appeared to the humble shepherds, announcing the birth of Christ."

    alon "‘Fear not,’ they said, ‘for behold, I bring you good tidings of great joy, which shall be to all people.’ Can you imagine it? The sky, dark and cold, suddenly illuminated with heavenly light. The angels breaking the silence of the night with a message of hope and peace."

    narrator "{i}He pauses, letting the weight of the words sink in. Around me, I can see people nodding, some with their eyes closed, hands clasped tightly in prayer.{/i}"

    narrator "{i}Joon-ho looks particularly moved, his lips quietly repeating parts of the homily as Father Alon speaks. Isagani and Perla as well. They were listening attentively. Keef shakes Liang, who was apparently sleeping.{/i}"

    hide alon C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show keef P_normal
    show white alternate_pose_1_sando_normal_v2
    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    keef "Man, wake up. Psst. Hey! People are staring."

    show liang alternate_pose_1_shirt_normal
    liang "Ughh… I knew I should’ve drank some coffee."

    hide white
    hide liang
    hide perla
    hide keef
    show alon C_normal
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show alon C_happy

    alon "The shepherds were ordinary people living simple lives, not expecting anything extraordinary to happen. But God chose them. It is a reminder to us all that no matter who we are, where we come from, or what we’ve done, we are seen and loved by God."

    alon "Tonight, we celebrate the birth of hope. Tonight, we remember the angels who brought good news to the shepherds. For unto us a child is born."

    narrator "{i}A spotlight shines on Maja as she makes her way to the front. She’s wearing a simple, plain white dress that flows gracefully around her as she walks. She looks gorgeous – like one of the angels Father Alon was talking about.{/i}"

    hide alon C_normal
    hide noel
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Look, Chace! It’s Maja. *whispering*"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    chace "Yeah! Go, Maj-"

    hide chace CP1_normal
    hide isagani C_normal
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show white alternate_pose_1_sando_normal_v2
    joonho "Pipe down, Chace. We’re at a mass for Christ’s sake. *whispering*"

    narrator "{i}Joon-ho’s as stiff as a board. His arms are crossed tightly. He tries to keep his expression neutral, but I see his eyes dart nervously toward her.{/i}"

    show white alternate_pose_1_sando_normal_v2
    joonho "Just… listen to the preaching."

    show liang alternate_pose_1_shirt_normal
    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    show keef P_normal
    liang "Heh… Right. And listen to the beautiful girl singing."

    narrator "{i}Maja stands before the crowd, and she glances toward me. She looks nervous. I meet her gaze and offer her a reassuring smile. I nod slightly.{/i}"

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "You got this, Maja."

    narrator "{i}She breathes deeply, steadying herself.{/i}"

    stop music fadeout 1.0

    if maja_rel < 5:
        narrator "{i}She begins to sing, but her voice wavers a lot. The melody doesn’t carry the weight of the message of the song.{/i}"

        narrator "{i}Joon-ho shifts in his seat.{/i}"

        hide chace CP1_normal
        hide isagani C_normal
        show white alternate_pose_1_sando_normal_v2 at left




        show liang alternate_pose_1_shirt_normal at midleft




        show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright




        show keef P_normal at right




        with dissolve

        show white alternate_pose_1_sando_normal_v2
        joonho "Interesting…"

        narrator "{i}At one point, she stumbles over the lyrics, biting her lip as she almost laughs at her mistake. As she ends the song, the applause is polite.{/i}"

        show keef P_normal
        keef "Well, um… she sounded amazing – spectacular, even."

        perla "I… agree. She sounded like a pro."

        narrator "{i}Maja goes to our pew, her shoulders slightly slumped.{/i}"

        hide white
        hide liang
        hide perla
        hide keef
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve

        show isagani alternate_costume_pose_2_polo_2_normal
        isagani "Yeah… The song was good."

        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
        chace "You were so good, Maja. I-"

        show maja choir_outfit_quire_normal_face
        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 367.ogg"
        maja "Thanks, but you don’t have to lie, kuya. Be honest."

        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
        chace "No, I’m not lying! You were insanely good! Right, guys?"

        hide chace CP1_normal
        hide maja C_normal
        hide isagani C_normal
        show white alternate_pose_1_sando_normal_v2 at left




        show liang alternate_pose_1_shirt_normal at midleft




        show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright




        show keef P_normal at right




        with dissolve

        show white alternate_pose_1_sando_normal_v2
        show perla alternate_outfit_pose_2_normal_new_pose_shirt
        liang "Chace, don’t lie to your sister. Maja, you were terrible. Some of the notes were flat and you didn’t know all the words. Still love you, though. Just being honest."

        hide white
        hide liang
        hide perla
        hide keef
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve

        show maja choir_outfit_quire_normal_face
        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 368.ogg"
        maja "Umm… Thanks, Liang?"

        hide chace CP1_normal
        hide maja C_normal
        hide isagani C_normal
        show white alternate_pose_1_sando_normal_v2 at left




        show liang alternate_pose_1_shirt_normal at midleft




        show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright




        show keef P_normal at right




        with dissolve

        show white alternate_pose_1_sando_normal_v2
        joonho "Dude, you didn’t have to go that hard."

        liang "Honesty is the best policy, Joon-ho."

        hide white
        hide liang
        hide perla
        hide keef
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve

        show maja choir_outfit_quire_normal_face
        show chace alternate_outfit_pose_1_new_outfit_long_sad
        show isagani alternate_costume_pose_2_polo_2_normal
        narrator "{i}Maja forces a smile, but it doesn’t quite reach her eyes.{/i}"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 369.ogg"
        maja "I just wanted it to be perfect."

        hide chace CP1_normal
        hide maja C_normal
        hide isagani C_normal
        show white alternate_pose_1_sando_normal_v2 at left




        show liang alternate_pose_1_shirt_normal at midleft




        show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright




        show keef P_normal at right




        with dissolve
        
        keef"Ahem, well… I mean, Maja, it’s not about being perfect. It’s about putting yourself out there, and you did that. That takes guts."

        hide white
        hide liang
        hide perla
        hide keef
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve
    else:
        narrator "{i}Maja stands confidently in her simple white dress.{/i}"

        $ renpy.movie_cutscene("videos/Angels we have heard on high - Maja.webm")

        narrator "{i}When she finishes, the church erupts into applause, and Maja’s face lights up with joy.{/i}"

        narrator "{i}She returns to our pew. I immediately hug her.{/i}"

        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve

        show maja choir_outfit_quire_normal_face
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
        chace "That was amazing, Maja! Oh my God, I had no idea you could sing like that!"

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 370.ogg"
        maja "Really? You think so, kuya?"

        chace "Absolutely! You were incredible up there! Like, seriously, I’ve never heard you sing like that before."

        show maja choir_outfit_quire_normal_face
        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 371.ogg"
        maja "I… I was so nervous. But having you here... it made all the difference. Thank you, kuya. You’re the best."

        chace "You should probably join the choir after this!"

        show maja choir_outfit_quire_normal_face
        show isagani alternate_costume_pose_2_polo_2_normal
        isagani "Maja! That was insane! You were so good!"

        show maja choir_outfit_quire_normal_face
        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 372.ogg"
        maja "Thanks, Gani. I missed being here, honestly. It’s been a while."

        hide chace CP1_normal
        hide maja C_normal
        hide isagani C_normal
        show white alternate_pose_1_sando_normal_v2 at left




        show liang alternate_pose_1_shirt_normal at midleft




        show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright




        show keef P_normal at right




        with dissolve

        show perla alternate_outfit_pose_2_normal_new_pose_shirt
        perla "Amazing! I loved every second of it!"

        show keef P_normal
        keef "You know, you should really think about making this a career. Hell, at this rate, you’ll be booking more gigs than me! We might have a little competition going on soon."

        hide white
        hide liang
        hide perla
        hide keef
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve

        show maja choir_outfit_quire_normal_face
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
        show isagani alternate_costume_pose_2_polo_2_normal
        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 373.ogg"
        maja "Haha. I can never compare to you, kuya Keef. You’re amazing. You too, Perla."

        show maja choir_outfit_quire_normal_face
        hide chace CP1_normal
        hide maja C_normal
        hide isagani C_normal
        show white alternate_pose_1_sando_normal_v2 at left




        show liang alternate_pose_1_shirt_normal at midleft




        show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright




        show keef P_normal at right




        with dissolve

        narrator "{i}Joon-ho is unable to look at Maja in the eyes. He fidgets.{/i}"

        show white alternate_pose_1_sando_normal_v2
        joonho "It was… fine. I guess. I mean, you did alright. I… Tsk."

        hide white
        hide liang
        hide perla
        hide keef
        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left




        show maja choir_outfit_quire_normal_face at center




        show isagani alternate_costume_pose_2_polo_2_normal at right




        with dissolve

        show maja choir_outfit_quire_normal_face
        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 374.ogg"
        maja "Thank you, Joon-ho. That means a lot, coming from you."

    play music xmas_bells

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile
    chace "Seriously, sis. I’m proud of you."

    show maja choir_outfit_quire_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 375.ogg"
    maja "You know, I never thought I’d have the courage to sing in front of so many people. But today... it felt different."

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Next time, we’ll all be there again, cheering you on. Maybe we can, you know, make it a tradition or something."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}As Father Alon finishes his sermon, the congregation starts to disperse slowly.{/i}"

    narrator "{i}Noel approaches our pew with a warm smile.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show noel alternate_outfit_new_outfit_jeans_talking
    show maja choir_outfit_quire_normal_face
    noel "Merry Christmas! You made it through the performance!"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show white alternate_pose_1_sando_normal_v2
    joonho "Merry Christmas, man. Nice get up."

    show white alternate_pose_1_sando_normal_v2
    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show noel alternate_outfit_new_outfit_jeans_talking
    noel "Stop playing with me, man. Haha. You know you look better than me."

    show noel alternate_outfit_new_outfit_jeans
    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show liang alternate_pose_1_shirt_normal
    show white alternate_pose_1_sando_normal_v2
    liang "Nah, you look better than him! Hahaha. Just kidding boss. Please don’t get mad."

    narrator "{i}Before we can continue the conversation, Father Alon makes his way toward us.{/i}"

    hide white
    hide liang
    hide perla
    hide keef
    show alon C_normal 
    with dissolve

    show alon C_happy

    alon "Merry Christmas everyone!"

    show alon C_normal

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    show noel alternate_outfit_new_outfit_jeans_talking
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    isagani "Merry Christmas, Father Alon!"

    narrator "{i}Isagani and Noel hug Father Alon.{/i}"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show alon C_normal 
    with dissolve

    show alon C_happy

    alon "Maja, great job!"

    show alon C_normal

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show maja choir_outfit_quire_normal_face
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 376.ogg"
    maja "Hey Father, I… didn’t think I did a great job tonight. But I feel like there’s so much more I can improve on. I want to keep practicing and really learn how to use my voice."

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show alon C_normal 
    with dissolve

    show alon C_smirk

    alon "You were great, Maja. Don’t let anyone tell you different. Improvement comes with practice, and your willingness to learn will take you far."

    alon "And to you Chace, I hope you took something from today’s Midnight Mass."

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Thank you, Father. And I did."

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    show maja choir_outfit_quire_normal_face
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "I wanted to let you know that I’ll be heading back to the States soon—tonight to be exact. This might be our final time to see each other for a while."

    narrator "{i}Father Alon’s face softens, and he nods.{/i}"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show alon C_normal 
    with dissolve

    show alon C_sad

    alon "Chace, it has been an absolute joy to see you again, and I’m grateful for this time with you and Maja. I’m grateful that what has been done twenty years ago will finally be laid to rest."

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show maja choir_outfit_quire_normal_face
    chace "Yes, Father. We’ll move forward from that."

    narrator "{i}Maja extends her hand to hold mine.{/i}"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show alon C_normal 
    with dissolve

    show alon C_smirk

    alon "Remember that the love of family and the bonds you share will always be with you, no matter the distance."

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Thank you, Father. I’ll carry those words with me. It means a lot."

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show alon C_normal 
    with dissolve

    show alon C_happy

    alon "May the Lord be with you, Chace. Trust in Him to guide your path, and remember that you are never truly alone."

    alon "*yawns* Now, if you’ll excuse me, I need to get started on preparing Noche Buena for the orphans."

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "You need help doing that, Father?"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show alon C_normal 
    with dissolve

    show alon C_smirk

    alon "*chuckles* Don’t worry about me, Isagani. Worry about your prayer. Time’s running out."

    narrator "{i}He winks at Isagani and then looks at me. Isagani blushes. Noel can’t help but laugh.{/i}"

    hide alon C_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "F-Father, that’s not what I—"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "Wait, what prayer? What’s going on, Isagani?"

    show isagani alternate_costume_pose_2_polo_2_normal
    show noel alternate_outfit_new_outfit_jeans_talking
    show maja choir_outfit_quire_normal_face
    noel "Don’t worry about it, Chace. It’s nothing. See you later, Father!"

    narrator "{i}Father Alon yawns again as he heads for the door. He turns back to give me one last smile before disappearing inside.{/i}"

    narrator "{i}I’m really going to miss him.{/i}"

    show bg church_outside with dissolve

    stop music fadeout 1.0

    play music simbang_gabi

    narrator "{i}As we leave the church, the cool night air greets us. Church goers go about and exchange holiday greetings.{/i}"

    woman_2 "Merry Christmas to you!"

    man_extra_2 "Merry Christmas!"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Alright, who’s ready for some puto bumbong?"

    maja_and_perla "Me!!"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show keef P_normal
    keef "Me! I need to buy some for my kids."

    show white alternate_pose_1_sando_normal_v2
    joonho "I know they have some back at the hotel, but Maja’s been saying it’s not the same as getting it fresh from a vendor outside of church."

    vendor "Merry Christmas! Would you like to buy some puto bumbong?"

    joonho "We’ll take eight, please. One for each of us."

    keef "And three extra to go, please. Extra plastic too."

    vendor "Got it. Coming right up!"

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    chace "Is it really that different from the hotel version, guys?"

    show maja choir_outfit_quire_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 377.ogg"
    maja "Trust me, it’s soooo delicious, kuya. It’s got that smoky flavor from the banana leaves and just the right amount of coconut shavings. Plus, it’s tradition here in the Philippines!"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Okay. Well, it smells really nice. The smell is a little different than the hotel version, I’ll give it that."

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show white alternate_pose_1_sando_normal_v2
    joonho "Honestly, I don’t think I haven’t tried the street version…"

    noel "Oh, you’re in for a treat, brother!"

    narrator "{i}Liang raises an eyebrow.{/i}"

    show liang alternate_pose_1_shirt_normal
    liang "I feel like I’ve heard this same speech before. ‘The real experience, the authentic taste.’ I think I heard that when someone was convincing me to try balut."

    show keef P_normal
    keef "Yeah, and the prospect of eating dead ducklings didn’t thrill you, right?"

    liang "Right. Absolutely. Ick!"

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "No way, puto bumbong is way better than balut! Plus, you get to watch it being made right in front of you. That’s part of the charm!"

    narrator "{i}We watch closely as the vendor prepares the cakes, steam rising from the wooden tubes.{/i}"

    narrator "{i}The vendor hands us plastic forks and hands us each a container with the puto bumbong.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show food 16 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide food 16 
    with dissolve

    vendor "Here you are! Enjoy the puto bumbong. Merry Christmas!"

    call extra_puto_bumbong from return_extra_puto_bumbong

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show maja choir_outfit_quire_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 378.ogg"
    maja "Umm… Noel, I’ve been thinking… I want to join the choir again."

    show noel alternate_outfit_new_outfit_jeans_thinking
    narrator "{i}Noel, mid-bite, raises an eyebrow.{/i}"

    noel "Really? There’s always a place for you in the choir. Father Alon was always open about you joining."

    show noel alternate_outfit_new_outfit_jeans
    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "What changed, Maja?"

    show maja choir_outfit_quire_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 379.ogg"
    maja "For a while, I thought leaving and forgetting about the church would be a way to show I’d moved on, that I’d grown as Mateo. From the family that left me."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 380.ogg"
    maja "If anything, it made me feel like I was running away from a part of myself. The church... it's still family. I don’t want to keep running."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}Her words catch me off guard, and I can’t help but smile at her honesty. She’s always been strong, but hearing her speak this way, it feels like she’s really starting to find her place again.{/i}"

    chace "Maja…"

    show isagani alternate_costume_pose_2_polo_2_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sad
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 381.ogg"
    maja "Once kuya leaves tomorrow, I wanna be with people who truly care about me."

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    show white alternate_pose_1_sando_normal_v2
    show keef P_normal
    noel "We love you, Maja. You know that."

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show isagani alternate_costume_pose_2_polo_2_normal
    show maja choir_outfit_quire_normal_face
    isagani "We’re always here for you, girl."

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    noel "Right, speaking of family, can I also get three packs of puto bumbong? I need to bring some home for my wife and kids."

    vendor "No worries, sir. Preparing it!"

    hide white
    hide liang
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show maja choir_outfit_quire_normal_face at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show maja choir_outfit_quire_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 382.ogg"
    maja "OMG! I forgot to take a pic of our food! Everybody, stop eating! I need to take a pic first!"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    chace "Hahaha! Classic Maja…"

    hide chace CP1_normal
    hide maja C_normal
    hide isagani C_normal
    hide noel
    show white alternate_pose_1_sando_normal_v2 at left
    show liang alternate_pose_1_shirt_normal at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "What? But mine’s already half!"

    show white alternate_pose_1_sando_normal_v2
    joonho "Seriously, Maja?"

    stop music fadeout 1.0

    scene bg beach_night with fade

    narrator "{i}We finish the last bites of our puto bumbong and walk back to the hotel, against Liang’s wishes for us to ride a tricycle. As we near the entrance of the hotel, Keef slows his pace until he’s walking beside me.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show keef P_normal at right
    with dissolve

    show keef P_normal
    keef "Hey, Chace."

    narrator "{i}He fishes something out of his pocket. He pulls out a small guitar keychain, the kind you’d find at a souvenir shop, but it looks a little worn, like it’s been with him for a while.{/i}"

    show keef P_normal
    keef "I know you're heading out tomorrow, and, well, I wanted to give you something before you go. It's not much, but... here."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "Mr. Keef… Man, this is awesome. Thanks."

    show keef P_normal
    narrator "{i}He gives me a sheepish smile, rubbing the back of his neck.{/i}"

    keef "Yeah, I figured... something to remind you of the times we had here, and all the good times. You know, in case you forget the struggling indie musician you met in the Philippines when you’re back in the States."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Forget you, Mr. Keef? Pft. Not a chance."

    show keef P_normal
    keef "Listen, Chace. I know we didn’t get to hang out as much as we could’ve, but it’s been real, man. you’ve got a good vibe, and I respect that."

    keef "And if you ever need a soundtrack if you’re coding a game or something, just hit me up. I’ll send you some acoustics, real chill."

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    chace "Thanks, Mr. Keef. I’ll miss you too. I’ll take you up on that offer for some gaming music."

    keef "And hey… about Isagani."

    show keef P_normal
    keef "You’ve got something special going there. Don’t let it slip away."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    narrator "{i}I feel my cheeks heat up instantly.{/i}"

    chace "What? Keef..."

    show keef P_normal
    keef "Just saying. You two... you’re good together."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    keef "See you when I see you. Take care. Merry Christmas."

    narrator "{i}With that, he gives me a quick pat on the back before walking away, his plastic bag swinging at his side. I watch as he fades into the night, his figure disappearing into the glow of the hotel’s lights.{/i}"

    hide keef with dissolve
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at center
    with dissolve

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}As I grip the keychain a little tighter, I can’t help but smile.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}Take care, Mr. Keef.{/i}"

    stop music fadeout 1.0

    jump part10

label part10:
    scene bg black with fade

    "DECEMBER 25, 2023, 9: 41 AM."

    show bg hotelRoom_lightsOn with dissolve

    narrator "{i}The early morning light filters through the curtains, casting a soft, warm glow around the room as I wake up.{/i}"

    show chace CP1_normal with dissolve

    narrator "{i}I stretch lazily, rubbing my eyes, and look over to the side of the bed where Isagani should be. But his spot is empty. The blankets are slightly rumpled, but he’s not there.{/i}"

    narrator "{i}I look at the time, 9:41 AM. My flight leaves at 1:19 AM. I need to be at the airport exactly 12 hours from now.{/i}"

    narrator "{i}I sit up, trying to remember when exactly I fell asleep last night. The last thing I remember was Maja’s number, the mass, Keef giving me the keychain, and then Isagani and I stumbling back here, too exhausted to do anything but fall straight into bed.{/i}"

    narrator "{i}I opened up my phone. 1 new voicemail. Derek. Obviously.{/i}"

    derek "Hey Chace! My man! My star performer! How you doin?"

    derek "Just wanted to remind you that your paid vacation leave ends on the 28th. We’re really looking forward to having you back—especially with the Jenkins-Harper project in full swing."

    derek "Don't forget to check your work mail and logs, all right? We need you sharp, ready to jump back in! Looking forward to working with you again. See you soon!"

    narrator "{i}With a soft sigh, I start to get out of bed, stretching my stiff limbs, but then I notice Maja stirring on the couch. She blinks a few times, groggily sitting up, and rubs her eyes.{/i}"

    narrator "{i}Oh. I forget. Maja slept here. She’s at the couch in our hotel room, with blankets wrapped around her. I give her a soft smile.{/i}"

    show chace CP1_normal at left
    show maja C_normal at right
    with dissolve

    show chace CP1_smile

    chace "Morning, Maja."

    narrator "{i}Then her eyes land on my open suitcase, and her face shifts, her lips parting slightly as if she's remembering something. She wraps the blanket a little tighter around her shoulders.{/i}"

    show maja C_sad

    show chace CP1_normal

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 383.ogg"
    maja "You’re… You’re packing up."

    chace "Yeah, it’s almost time."

    play music xmas_bells

    narrator "{i}Maja bites her lower lip, trying to hold back. She’s never been great at hiding her emotions, and I can tell this is hitting her harder than she expected.{/i}"

    narrator "{i}Her gaze flickers down to my clothes, then back up to my face, and I can see the struggle she’s having.{/i}"

    show maja C_sad

    narrator "{i}I pause in my packing and sit down on the edge of the bed, patting the spot next to me.{/i}"

    show chace CP1_sad

    chace "I’m sorry. I didn’t want to just spring it on you like this."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 384.ogg"
    maja "It’s okay. I just… I got used to you being around again. It’s been nice. I didn’t realize how much I missed having you here."

    show maja C_normal

    show chace CP1_smile

    narrator "{i}I walk over to her, kneeling beside the couch, and give her a small smile.{/i}"

    chace "You know, I’ll always be just a call away, right? And hey, maybe I’ll find a way to visit more often. Or you can come visit me in the States."

    show maja C_sad

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 385.ogg"
    maja "Yeah, I know. It’s just hard, after everything that’s happened. I don’t want to lose you again, kuya."

    narrator "{i}I reach out and squeeze her hand gently.{/i}"

    show maja C_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 386.ogg"
    maja "I’m just happy we got to spend Christmas together after twenty years. I’ve missed that. You promise you’ll call, okay?"

    narrator "{i}Just as the room lapses into another silence, my phone buzzes again.{/i}"

    narrator "{i}If it’s from Derek again, I swear.{/i}"

    isagani "Had to step out for a bit. I’ll be back soon, don’t worry.   (TEXT MESSAGE)"

    stop music fadeout 1.0

    show bg beach_morning
    show chace SP1_smile at left
    show maja S_smile at right
    with dissolve

    play music mateo_theme

    narrator "{i}Maja and I decided to sneak in one last swim before I had to pack up for good. The water was far too inviting to resist, with its gentle waves lapping at the shore and the clear blue surface reflecting the warmth of the late-morning sun.{/i}"

    narrator "{i}We thought about inviting Joon-ho to join us, but after checking the hotel and sending a few texts without any response, we figured he must have had other plans.{/i}"

    narrator "{i}Perla mentioned that Liang was spending the day with family, celebrating, so it was just the two of us.{/i}"

    narrator "{i}Maja and I tried out some more street foods – kwekkwek, fishballs, kikiam. There was also a stall that sells buttered corn kernels in a cup!{/i}"

    narrator "{i}Maja insisted on having me try out each one. She watched me eat all of them. Really, Maja?{/i}"

    narrator "{i}We had lots of fun. We even went to D’Mall for a bit for some shopping! Maja bought me a cute keychain. I was surprised! It had my name on it. For good luck – she said.{/i}"

    narrator "{i}For lunch, I took her to Max’s Restaurant. It’s practically a household name in the Philippines, known for their famous fried chicken and other Filipino dishes.{/i}"

    show maja S_happy

    narrator "{i}We ordered a spread of kare-kare, pancit canton, and, of course, their fried chicken. She dug in eagerly, and her smile said it all. I was glad to treat her—it was the least I could do for a day like this.{/i}"

    show chace SP1_happy

    narrator "{i}After lunch, we rented a kayak. Maja, determined to row, immediately burst into giggles at her struggle to get the paddle under control. Her attempt was admittedly not her best, and we ended up spinning in circles for a bit before finding our rhythm.{/i}"

    narrator "{i}We paddled along the coast, laughing as our oars splashed, until our arms felt like jelly.{/i}"

    show bg milktea_shop
    show chace SP1_smile at left
    show maja S_happy at right
    with dissolve

    narrator "{i}We even made one last stop at Perla’s workplace to grab another round of milk tea.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 387.ogg"
    maja "This is so good, kuya! Good call to visit this one again!"

    chace "Maybe I should try… the Wintermelon this time."

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 388.ogg"
    maja "Ooh! I wanna try that too. That way we’ll match!"

    show chace SP1_normal

    chace "So, you’re gonna be okay at your house?"

    show maja S_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 389.ogg"
    maja "Yep. I mean, I have Isagani to keep me company. He almost lives there. I’m happy he’s there. Not like I have anyone around. Haha."

    narrator "{i}We laughed and continued chatting, our conversation turning toward Maja’s interests, her plans for the future, and all the things she wanted to do.{/i}"

    show maja S_sad

    show chace SP1_sad

    narrator "{i}As we sat there, sipping our drinks, I noticed something shift in her expression. Her smile faltered.{/i}"

    narrator "{i}No... not now. Please don’t cry, Maja. If you cry, I’ll cry too.{/i}"

    show maja S_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 390.ogg"
    maja "I love you, kuya."

    show maja S_headband

    show chace SP1_shocked

    chace "W-What?"

    show maja S_sad

    narrator "{i}Suddenly, she broke down, tears rolling down her cheeks as she tried to get the words out.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 391.ogg"
    maja "*cries* I-I’ll miss you when you go back to the States. So much."

    show chace SP1_sad

    narrator "{i}I felt my throat tighten, and before I knew it, my own tears were spilling over. I pulled her into a tight hug, her sobs muffled against my chest.{/i}"

    chace "*choking* Maja… I’ll miss you too. So much."

    narrator "{i}We sat there for a moment, just holding each other, sobbing.{/i}"

    chace "*sniffing* But-But this isn’t goodbye, okay? I’ll be back. We’ll see each other again. You’ll visit me, I’ll visit you… We’ll find a way."

    show maja S_headband
    show chace SP1_normal

    narrator "{i}She nodded, sniffling as she wiped her eyes, and I did the same.{/i}"

    show maja S_sad

    show chace SP1_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 392.ogg"
    maja "You won’t leave me? Promise?"

    chace "I promise, Maja."

    narrator "{i}We both wipe our eyes.{/i}"

    show maja S_smile

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 393.ogg"
    maja "Okay… I’m done crying now."

    show chace SP1_happy

    chace "Haha. Are you sure?"

    narrator "{i}She rolls her eyes.{/i}"

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 394.ogg"
    maja "Yeah. I mean, I might cry again later… but for now, I’m good."

    narrator "{i}We stood up, throwing away our empty cups and starting the walk back.{/i}"

    show bg beach_morning with dissolve

    stop music fadeout 1.0

    play music ocean_waves

    narrator "{i}Maja and I walk along the shore, the gentle sound of the waves lapping against the sand. The sun shone down on our skin. We go deeper down the water, until it reaches our knees.{/i}"

    show maja S_smile

    narrator "{i}She suddenly stops, turning to face me with a playful grin.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 395.ogg"
    maja "Kuya, close your eyes."

    show chace SP2_shocked

    chace "Huh? Why? Is something wrong, Maja?"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 396.ogg"
    maja "Just trust me. Close your eyes and count to ten? Fifteen? Twenty? No, thirty."

    show chace SP2_shy

    chace "You’re confusing me. Which really is it, Maja?"

    show maja S_shy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 397.ogg"
    maja "Thirty, kuya. Um… It’ll be worth it."

    show chace SP1_normal

    hide maja S_headband
    hide chace SP1_normal
    with dissolve

    show bg black with fade

    chace "Ugh. Okay fine. One, two, three, four…"

    narrator "{i}She gives me a quick hug before stepping back, her voice fading into the distance as she walks away.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 398.ogg"
    maja "Just keep counting, kuya!"

    narrator "{i}I can hear is the soft crashing of the waves. The seconds tick by, and I feel oddly alone.{/i}"

    chace "Thirteen, Eighteen, Twenty-one, Twenty-two… Maja? Are you still there?"

    chace "Twenty-eight, Twenty-nine, Thirty! Maja? Should I open my eyes now?"

    narrator "{i}When I open my eyes, Maja’s nowhere in sight, but instead, standing just a few feet in front of me is Isagani, looking a little shy.{/i}"

    show bg beach_morning with dissolve

    show chace SP1_normal at left
    show isagani S_normal at right
    with dissolve

    play music festive

    isagani "Hey…"

    show chace SP1_shocked

    chace "Hey, Isagani. Where did Maja go?"

    isagani "She, um… She’s giving us some time alone. I wanted to do something… and she helped me set it up."

    narrator "{i}I look around. Come to think of it, the beach feels quieter now, the sun setting low on the horizon, casting long shadows over the sand. Most of the crowd has thinned out, leaving just us.{/i}"

    narrator "{i}He fidgets for a moment, shifting his weight from one foot to the other before finally meeting my gaze.{/i}"

    isagani "Chace… I know you’re leaving soon, and I didn’t want you to go without something to remember this place by. And, well... us."

    narrator "{i}He reveals a small, intricately designed wooden box.{/i}"

    narrator "{i}Isagani gently hands it to me, and when I open it, I find a large beach towel.{/i}"

    show chace SP1_shy

    chace "A towel? Thank you, Isagani. Wait-"

    narrator "{i}I pause, my fingers brush against the fabric, and then I notice the details.{/i}"

    narrator "{i}It wasn’t just any towel. It was custom-printed, a photo collage of all our moments from this trip stitched together like a patchwork of memories.{/i}"

    narrator "{i}Each square had a snapshot. Every corner of the towel captured something special.{/i}"

    narrator "{i}Maja singing at the church.{/i}"

    narrator "{i}Joon-ho at the helm of the boat during the storm.{/i}"

    narrator "{i}Shots of Liang singing at the charity in his Christmas getup.{/i}"

    narrator "{i}A photo of Isagani and me from that night we cuddled after watching Gnome Alone.{/i}"

    narrator "{i}Keef singing at the lounge.{/i}"

    narrator "{i}Noel serving food at Sunny Side Café.{/i}"

    narrator "{i}Bebot and the weirdly upbeat receptionist.{/i}"

    narrator "{i}Perla with her water gun at Crystal Cove.{/i}"

    narrator "{i}Father Alon in his Magnus cosplay.{/i}"

    show chace SP1_shocked

    chace "Oh my. This is amazing, Isagani. You made this?"

    narrator "{i}Isagani nods.{/i}"

    isagani "Yeah. I worked on it with Noel and Perla. We figured, since you're leaving tomorrow, you'd want something to remember all of this by. It’s not just a towel—it’s everything we’ve shared this holiday."

    show chace SP1_smile

    chace "Isagani, this is perfect. Thank you."

    isagani "Do you like it?"

    show chace SP1_happy

    chace "I love it. I love it so much."

    show chace SP1_shocked

    liang "You better! We paid for that towel!"

    stop music fadeout 1.0

    play music isagani_theme

    narrator "{i}As I step back, the others join in. They were watching the whole time.{/i}"

    narrator "{i}Liang gives me a thumbs up from the shore. Joon-ho smiles warmly. Perla and Noel cheer from a distance.{/i}"

    hide chace SP1_normal
    hide isagani S_normal 
    show liang S_normal at left
    show white S_normal at midleft
    show maja S_headband at center
    show perla S_normal at midright
    show noel S_normal at right
    with dissolve

    show perla S_happy

    show liang S_happy

    noel "Go get him, Isagani!"

    show maja S_happy

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 399.ogg"
    maja "You got this, Gani!"

    narrator "{i}A romantic melody begins to play by guitar. I turn, surprised to find Keef.{/i}"

    hide liang S_normal
    hide white S_normal
    hide maja S_headband
    hide perla S_normal
    hide noel S_normal
    show keef S_normal at center
    show chace SP1_normal at left
    show isagani S_normal at right
    with dissolve

    show chace SP1_shocked

    show keef S_happy

    chace "Keef! You’re here!"

    keef "Haha! Don’t mind me! Focus on him!"

    hide keef S_normal with dissolve

    narrator "{i}Isagani takes a deep breath. He looks me in the eyes.{/i}"

    show chace SP1_blush

    isagani "I wanna be more than just a holiday memory, Chace."

    isagani "I want to experience more than just Christmas with you. I want to celebrate Valentine’s, birthdays, Halloweens, Easters—everything."

    isagani "I wanna be your everyday."

    isagani "I realized… if I don’t say it now, I might never get the chance."

    narrator "{i}He swallows hard, his face tense with anticipation.{/i}"

    show chace SP1_shocked

    isagani "I… I love you, Chace. Will you be my boyfriend?"

    show chace SP1_blush

    narrator "{i}I can feel my heart racing in my chest. The answer is obvious.{/i}"

    narrator "{i}All at once, the answer bursts out of me.{/i}"

    show chace SP1_happy

    chace "Yes! Yes! Yes, of course, I will!"

    narrator "{i}His face breaks into a grin, and in that instant, everything feels right.{/i}"

    show chace SP1_normal
    hide chace SP1_normal
    hide isagani S_normal 
    show liang S_normal at left
    show white S_normal at midleft
    show maja S_headband at center
    show perla S_normal at midright
    show noel S_normal at right
    with dissolve

    show liang S_happy

    show maja S_happy

    show perla S_happy

    liang "I’m gonna cry, man. This is beautiful!"

    hide liang S_normal
    hide white S_normal
    hide maja S_headband
    hide perla S_normal
    hide noel S_normal
    show chace SP1_normal at left
    show isagani S_normal at right
    with dissolve

    if isagani_rel < 3:
        narrator "{i}His face lights up as he pulls me into a tight embrace. I can feel the warmth of his body against mine.{/i}"

        show chace SP1_smile

        isagani "I thought you’d say no."

        show chace SP1_happy

        chace "Why would I say no? Only someone stupid would say no to you, Isagani."

        show chace SP1_blush

        narrator "{i}He chuckles, leaning in to press his forehead against mine.{/i}"

        show chace SP1_smile

        isagani "I’m far from perfect, but I’m glad you think so."

        narrator "{i}For a while, we just stand there, wrapped up in each other.{/i}"
    else:
        narrator "{i}Isagani leans in, and time seems to slow down. His hand gently cradles my cheek, a firm yet tender touch that sends a shiver down my spine.{/i}"

        narrator "{i}The space between us evaporates, and then…{/i}"

        narrator "{i}He kisses me.{/i}"

        window hide
        show white_overlay:
            alpha 0.0
            linear 0.2 alpha 0.5
        show 57 at truecenter 
        with dissolve
        pause
        hide white_overlay
        hide 57 
        with dissolve
        window show

        narrator "{i}The cool waves were lapping against our legs, but all I can focus on is him.{/i}"

        hide chace SP1_normal
        hide isagani S_normal 
        show liang S_normal at left_1
        show white S_normal at Position(xcenter=0.30, yalign=1.0) 
        show maja S_headband at left_3
        show perla S_normal at right_1
        show noel S_normal at Position(xcenter=0.80, yalign=1.0) 
        show keef S_normal at right_3
        with dissolve

        show maja S_happy

        show liang S_happy

        show perla S_happy

        show keef S_happy

        voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 400.ogg"
        maja "Ahhh!! Gani!! Kuya!! I’m so happy!"

        noel "Finally!!"

        hide liang S_normal
        hide white S_normal
        hide maja S_headband
        hide perla S_normal
        hide noel S_normal
        hide keef S_normal
        show chace SP1_normal at left
        show isagani S_normal at right
        with dissolve

        show chace SP1_shocked

        narrator "{i}I pull back, blinking in surprise as I notice flashes of light filling the sky.{/i}"

        chace "Wait… did… did you get this?"

        show chace SP1_normal

        hide chace SP1_normal
        hide isagani S_normal 
        show liang S_normal at left_1
        show white S_normal at Position(xcenter=0.30, yalign=1.0) 
        show maja S_headband at left_3
        show perla S_normal at right_1
        show noel S_normal at Position(xcenter=0.80, yalign=1.0) 
        show keef S_normal at right_3
        with dissolve

        show liang S_happy

        liang "It was all me!"

        narrator "{i}I turn my head to see Liang, standing near the edge of the beach, grinning widely as he watches the cheap fireworks he rented light up the sky.{/i}"

        liang "You’re welcome, lovebirds!"

        show perla S_happy

        perla "Hahaha! You’re such a romantic, Liang."

        narrator "{i}A gentle wave rolls in, the cold water rushing up around us.{/i}"

        show perla S_surprised

        joonho "Guys, wait… a large wave! Incoming!"

        hide liang S_normal
        hide white S_normal
        hide maja S_headband
        hide perla S_normal
        hide noel S_normal
        hide keef S_normal
        show chace SP1_normal at left
        show isagani S_normal at right
        with dissolve

        show chace SP1_shocked

        narrator "{i}A larger wave crashes over us, knocking me over completely. Isagani helps me up, laughing.{/i}"

        show chace SP1_happy

        chace "Hahahaha! I love it!"

        hide chace SP1_normal
        hide isagani S_normal 
        show liang S_normal at left_1
        show white S_normal at Position(xcenter=0.30, yalign=1.0) 
        show maja S_headband at left_3
        show perla S_normal at right_1
        show noel S_normal at Position(xcenter=0.80, yalign=1.0) 
        show keef S_normal at right_3
        with dissolve

        show keef S_happy

        show perla S_happy

        show maja S_happy

        keef "Joon-ho tried to warn you!"

        hide liang S_normal
        hide white S_normal
        hide maja S_headband
        hide perla S_normal
        hide noel S_normal
        hide keef S_normal
        show chace SP1_normal at left
        show isagani S_normal at right
        with dissolve

        show chace SP1_happy

        narrator "{i}I can’t help but laugh as I throw my arms around him, pulling him into a wet, sandy hug.{/i}"

    show chace SP1_happy

    narrator "{i}We stay there for a moment, holding each other as the waves lap around us, the fireworks crackling in the sunset sky above.{/i}"

    narrator "{i}Eventually, we make our way back up the beach, dripping wet but grinning like kids. We’re met with teasing smiles from everyone.{/i}"

    show chace SP1_normal

    hide chace SP1_normal
    hide isagani S_normal 
    show liang S_normal at left_1
    show white S_normal at Position(xcenter=0.30, yalign=1.0) 
    show maja S_headband at left_3
    show perla S_normal at right_1
    show noel S_normal at Position(xcenter=0.80, yalign=1.0) 
    show keef S_normal at right_3
    with dissolve

    joonho "How about one last dinner before you head to your flight, Chace?"

    hide liang S_normal
    hide white S_normal
    hide maja S_headband
    hide perla S_normal
    hide noel S_normal
    hide keef S_normal
    show chace SP1_normal at left
    show isagani S_normal at right
    with dissolve

    show chace SP1_smile

    chace "Well… Why not, Joon-ho?"

    scene bg hotel_buffet with fade

    stop music fadeout 1.0

    play music promise_xmas_day

    narrator "{i}As we head back to the hotel for one last dinner, I can’t help but feel an overwhelming sense of gratitude to all of my friends and family.{/i}"

    show recep_juan normal at left
    show bebot normal at right
    with dissolve

    show recep_juan smiling

    recep_juan "Merry Christmas!"

    show bebot happy

    bebot "Merry Christmas! We are having a special Christmas buffet if you are interested."

    show bebot normal

    hide recep_juan normal
    hide bebot normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with dissolve

    narrator "{i}Isagani and I exchange a glance and nod before heading up to our room to quickly change. Soon enough, we’re making our way over to the buffet area, where the hotel is hosting its Christmas dinner special.{/i}"

    narrator "{i}The rich smells of roasted meats, fresh seafood, and desserts fill the air as we gather around the table. The atmosphere is festive—twinkling lights, soft Christmas music in the background, and the clinking of glasses as people celebrate.{/i}"

    hide chace CP1_normal
    hide isagani C_normal 
    show maja pink_dress_normal_face at left
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midleft
    show noel alternate_outfit_new_outfit_jeans at midright
    show keef P_normal at right
    with dissolve

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Oh it’s just like yesterday, right?"

    show keef P_normal
    keef "Yeah. Still the same. With a few additions, though."

    show noel alternate_outfit_new_outfit_jeans_talking
    noel "Yeah. But that potato au gratin looks new. Let’s go try it."

    show maja pink_dress_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 401.ogg"
    maja "Let’s go! I can see they have new flavors for the ice cream!"

    narrator "{i}I spot Liang approaching me with his arms wide, smiling.{/i}"

    hide maja C_normal
    hide perla
    hide noel
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show liang alternate_pose_1_shirt_normal at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at center
    with dissolve

    show liang alternate_pose_1_shirt_normal
    liang "Come here, bro! You know I’m gonna miss you. Gimme a hug."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "Liang… I’m gonna miss you too, man."

    narrator "{i}We hug each other.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    liang "Look, if you tell anyone this I’ll deny it, but Me, Joon-ho, Perla, and even Noel… we’re all gonna miss you. It won’t be the same without you here."

    if liang_rel >= 1:
        call extra_liang_troupe_photo from return_extra_liang_troupe_photo

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    chace "I’m gonna miss you guys a lot. By the way, when are you and Joon-ho leaving Boracay?"

    liang "Probably after New Year’s. Unless the boss decides to shut down the extreme stunts brand. Then… I might stick around to help Perla with her new venture."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "Really? Perla’s gonna start her own business?"

    narrator "{i}Perla and Noel overhear us as they return with plates of food.{/i}"

    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Yep! Well, actually… Noel and I."

    show noel alternate_outfit_new_outfit_jeans_talking
    noel "Yeah, we’ve been planning it for a while. With Perla’s experience and connections in the restaurant industry and my cooking skills, we figured we could create something special."

    perla "We talked about it! We’re still thinking of a name though."

    noel "We’ll make affordable meals for the locals and tourists alike!"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    chace "That’s amazing! I know you two will make it a success."

    show liang alternate_pose_1_shirt_normal
    liang "They’re amazing, aren’t they? Especially Perla. She’s just like her sibling."

    narrator "{i}Suddenly, I remember something.{/i}"

    stop music fadeout 1.0

    play music xmas_bells

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
    chace "Wait, Liang—I haven’t subscribed to your channel yet. Sorry, man! Let me fix that right now."

    narrator "{i}I pull out my phone, ready to search.{/i}"

    liang "There we go… Just search it and… there we go. You’re now subscribed."

    narrator "{i}I look at their videos. I see Joon-ho and Liang having lots of fun on each of them.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Liang… When I miss you and Joon-ho, all I do is watch a video here. It’s not every day you get to be friends with popular streamers."

    liang "Hahaha. You should make your own channel too. We would love to watch videos of you."

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    liang "Seriously. Don’t be a stranger, okay? I gave Isagani my personal number. Just ask him for mine. I’m sure you already have his."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "I’ll keep in touch, Liang. I promise."

    hide chace CP1_normal
    hide isagani C_normal
    hide liang
    hide perla
    hide noel
    show white alternate_pose_1_sando_normal_v2 at center
    with dissolve

    show white alternate_pose_1_sando_normal_v2
    joonho "Hey, Chace. Do you have a minute? Come with me."

    hide white
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show liang alternate_pose_1_shirt_normal at midleft
    show isagani alternate_costume_pose_2_polo_2_normal at center
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show liang alternate_pose_1_shirt_normal
    liang "Woops. Boss wants to talk. I’ll be right here."

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    perla "Get your food now, bro! Your plate is still empty!"

    hide isagani C_normal
    hide liang
    hide perla
    hide noel
    show white alternate_pose_1_sando_normal_v2 at right
    show bg pool_night
    with fade

    narrator "{i}As we step away from the lively dinner, I can see the soft glow of the hotel pool’s lights. Some guests are swimming at the pool and engaging in chatter.{/i}"

    show white alternate_pose_1_sando_normal_v2
    narrator "{i}Once we reach the pool area, he stops and turns to face me, a small, thoughtful smile on his face.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    joonho "You know. I’ve had a lot of fun here. And... a big part of that is because of you, Isagani, and Maja."

    joonho "Liang, Perla and the others too. Of course. Just so we’re clear on that one."

    joonho "This whole experience—everything—it’s been incredible. I’ve really come to love the culture here, but honestly, it wouldn’t have been the same without you."

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    chace "Really? Thank you, Joon-ho. God, you’re all making me so emotional right now."

    show white alternate_pose_1_sando_normal_v2
    show white alternate_pose_1_sando_normal_v2
    joonho "Please go to Liang if you’re getting emotional. Anyway, I would like to give you something to remember me and Liang by."

    narrator "{i}He reaches into his jacket pocket and pulls out a small item wrapped in the leftover holiday paper that seems strangely familiar. Wait… oh yeah.{/i}"

    narrator "{i}There’s no mistaking it. This is the wrapper that we used to wrap the presents for the orphans.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Ooh! I remember this wrapper. Isn’t this the one that we used to wrap the holiday gifts for the orphans?"

    show white alternate_pose_1_sando_normal_v2
    joonho "Can you just open the present?"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    chace "S-Sorry. I’ll do it now."

    narrator "{i}I carefully unwrap it, and inside is a small silver charm, engraved with intricate details—two figures. One is clearly Joon-ho, and one is Liang.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "Oh my! This is amazing! Where did you guys get this? Shoot! They really look like you guys!"

    show white alternate_pose_1_sando_normal_v2
    joonho "It’s actually our merch. A limited edition. I want you to have it. Since I consider you guys close to me and Liang."

    narrator "{i}I grip the charm tightly, feeling the cool metal press against my palm.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "I’ll definitely remember this. Joon-ho. I don’t think I would have gotten close to my sister again if it wasn’t for you. Thank you from the bottom of my heart."

    show white alternate_pose_1_sando_normal_v2
    narrator "{i}Joon-ho steps back slightly, his hands slipping into his pockets. He gives me a small but sincere smile before extending his fist.{/i}"

    narrator "{i}I return the fist bump, smiling.{/i}"

    joonho "Well, Chace, before I let you go, you're still invited to that all-men's Bible study. Isagani's already part of it, so you can join us whenever you want. We can do it through Skype."

    show white alternate_pose_1_sando_normal_v2
    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
    chace "*nervous chuckle* I'll keep that in mind, bro. Thanks for the offer though."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    stop music fadeout 1.0

    if joonho_rel > 2:
        play music stanislaw_manansala

        show white alternate_pose_1_sando_normal_v2
        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/Oh I almost forgot I um - Joon-ho missing line 1.ogg"
        joonho "Oh I almost forgot. I, um… Can we have a man-to-man talk for a sec?"

        chace "Sure, bro. What’s on your mind?"

        show white alternate_pose_1_sando_normal_v2
        narrator "{i}He fumbles with his words for a moment, glancing around to make sure no one else is within earshot.{/i}"

        show white alternate_pose_1_sando_normal_v2
        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/So uh does Maja like only - Joon-ho missing line 2.ogg"
        joonho "So... uh... does Maja, like... only date Filipinos?"

        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
        chace "Filipinos? What do you mean?"

        show white alternate_pose_1_sando_normal_v2
        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/Well I just wanna know if - Joon-ho missing line 3.ogg"
        joonho "Well I just wanna know if Maja only dates Korean men. Oh wait sorry. I meant if she only dates Filipinos. I.."

        narrator "{i}I blink, terribly confused by his question. Then it hits me.{/i}"

        show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile
        narrator "{i}A grin slowly spreads across my face as I put the pieces together.{/i}"

        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/W-Why are you smiling Chace This - Joon-ho missing line 4.ogg"
        joonho "W-Why are you smiling, Chace?  This is not what you think."

        show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile
        narrator "{i}I smirk, crossing my arms.{/i}"

        chace "You like Maja don’t you, Joon-ho?"

        show white alternate_pose_1_sando_normal_v2
        narrator "{i}His eyes widen, and his face flushes even more. He rubs the back of his neck again, embarrassed. He looks around again, glancing around to make sure no one else is within earshot.{/i}"

        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/What No I mean it_s not - Joon-ho missing line 5.ogg"
        joonho "What? No—I mean… it’s not like that, I just—okay, maybe a little."

        narrator "{i}He glares at me.{/i}"

        show white alternate_pose_1_sando_normal_v2
        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/If you tell Maja about this - Joon-ho missing line 6.ogg"
        joonho "If you tell Maja about this, I-"

        show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_happy
        chace "I never thought I’d see the day that the White Devil himself would be gushing over my sister."

        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
        narrator "{i}He groans, looking away as if trying to hide the embarrassment. [ 57.7 ]{/i}"

        show white alternate_pose_1_sando_normal_v2
        show white alternate_pose_1_sando_normal_v2
        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/Come on Chace It_s not like - Joon-ho missing line 7.ogg"
        joonho "Come on, Chace. It’s not like I planned this. Maja’s just… different, you know? She’s beautiful, funny, smart—"

        show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
        chace "Smart? Maja’s smart? *chuckes* And? You’re thinking of asking her out?"

        show white alternate_pose_1_sando_normal_v2
        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/Yeah maybe I am But I - Joon-ho missing line 8.ogg"
        joonho "Yeah, maybe I am. But I don’t know if I stand a chance. I mean, I don’t even know if she’s into guys like me. She’s been through a lot, and I respect that, you know?"

        chace "Look, if you really care about her, just be yourself. She’ll appreciate that more than anything."

        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/You really think I have a - Joon-ho missing line 9.ogg"
        joonho "You really think I have a chance?"

        show white alternate_pose_1_sando_normal_v2
        narrator "{i}I nod.{/i}"

        show white alternate_pose_1_sando_normal_v2
        chace "You’re just overthinking it. Just go for it. Worst case, she says no. But if you don’t try, you’ll never know."

        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/You wouldn_t mind if I you - Joon-ho missing line 10.ogg"
        joonho "You wouldn’t mind if I… you know, visit your sister’s place from time to time?"

        chace "Nope, not at all. In fact, she might really use the company."

        show white alternate_pose_1_sando_normal_v2
        narrator "{i}Joon-ho lets out a relieved breath, looking more at ease.{/i}"

        voice "voice/VOICE LINES EXTRA/Joon-ho Missing lines/Thanks Chace I didn_t expect to - Joon-ho missing line 11.ogg"
        joonho "Thanks, Chace. I didn’t expect to have this kind of talk tonight, but I’m glad I did."

        show white alternate_pose_1_sando_normal_v2
        stop music fadeout 1.0

    hide chace CP1_normal
    hide white
    show bg hotel_buffet 
    with fade

    play music promise_xmas_day

    narrator "{i}We go back to our table. Isagani, Maja, Noel, Perla, Keef, and Liang are busy talking with each other.{/i}"

    show liang alternate_pose_1_shirt_normal at left
    show white alternate_pose_1_sando_normal_v2 at midleft
    show perla alternate_outfit_pose_2_normal_new_pose_shirt at midright
    show keef P_normal at right
    with dissolve

    show liang alternate_pose_1_shirt_normal
    show white alternate_pose_1_sando_normal_v2
    liang "Hey! There he is—our favorite American guest!"

    narrator "{i}He lifts his glass a little higher and gestures for everyone to do the same.{/i}"

    liang "Before the night ends. I just wanna say something."

    show perla alternate_outfit_pose_2_normal_new_pose_shirt
    show keef P_normal
    liang "Chace, man, you’ve been a huge part of this trip. You brought us all together in ways I don’t think any of us expected. So, here’s to safe travels, a smooth journey back, and... one hell of a memorable Christmas."

    show white alternate_pose_1_sando_normal_v2
    narrator "{i}Joon-ho raises his glass next.{/i}"

    joonho "You’ve been great, Chace. Cheers to more adventures."

    show white alternate_pose_1_sando_normal_v2
    perla "We’re gonna miss you!"

    keef "You’re cool man. Stay cool."

    hide liang
    hide white
    hide perla
    hide keef
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at midright
    show noel alternate_outfit_new_outfit_jeans at right
    with dissolve

    show noel alternate_outfit_new_outfit_jeans_talking
    show maja pink_dress_normal_face
    show isagani alternate_costume_pose_2_polo_2_normal
    noel "You’re family now, Chace. This isn’t goodbye, it’s just ‘see you later.’ We’ll make sure of that. We’ll take care of Maja for you."

    isagani "We’ll have an amazing New Year on behalf of your stead!"

    show chace alternate_outfit_pose_1_new_outfit_long_sad
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 402.ogg"
    maja "Wait… Kuya, don’t cry! If you cry, I’m gonna cry as well."

    narrator "{i}I’m really going to miss them. I can barely lift my glass.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    chace "*teary* I... I don’t even know what to say. You guys have made this trip unforgettable. Thank you. For everything."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show maja pink_dress_normal_face
    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}I hug Maja, and the guys start laughing. They all cheer and clink their glasses together.{/i}"

    hide noel
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    show maja pink_dress_normal_face at center
    show liang alternate_pose_1_shirt_normal at midright
    show white alternate_pose_1_sando_normal_v2 at right
    show bg hotelRoom_lightsOn
    with dissolve

    narrator "{i}A few hours have passed since the toast, and now, as we gather in mine and Isagani's room. The room feels quieter, despite all of us being there—Liang, Joon-ho, Maja, Isagani, and me.{/i}"

    narrator "{i}My suitcase is zipped up, and it hits me that this is it. The last bit of packing is finally done, all of my stuff is now tucked away neatly in my bag.{/i}"

    show maja pink_dress_normal_face
    narrator "{i}Maja smiles as she hugs me.{/i}"

    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 403.ogg"
    maja "You promised, okay? Stay in touch."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "I promise, Maja. Take care of yourself, okay? And... don’t forget about the choir. Be nice to them."

    show maja pink_dress_normal_face
    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Don’t worry. I’ll make sure she behaves and not act like a diva."

    narrator "{i}Maja raises her eyebrow.{/i}"

    show maja pink_dress_normal_face
    voice "voice/VOICE LINES EXTRA/Maja Lines/Maja Line 404.ogg"
    maja "What? When did I act like a diva, Gani? Also, kuya. Don’t work too hard when you’re back. Don’t let Derek kill your spirit. Hahaha!"

    show liang alternate_pose_1_shirt_normal
    liang "Don’t forget to text us when you land, okay? We’ll be waiting to hear about your smooth flight."

    show white alternate_pose_1_sando_normal_v2
    joonho "We’ll talk soon, Chace. You, me, Liang... and Isagani."

    narrator "{i}His gaze lingers for a moment on Maja, but he quickly averts his eyes when he notices me catching it.{/i}"

    stop music fadeout 1.0

    scene bg hotel_reception 
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    with fade

    narrator "{i}Downstairs, the reception area is dimly lit. Isagani and I hold hands as we head out of the elevator.{/i}"

    narrator "{i}My attention quickly shifts when I spot a tall figure in the middle of the room, his back to me.{/i}"

    show white_overlay:
        alpha 0.0
        linear 0.2 alpha 0.5
    show 58 at truecenter 
    with dissolve
    pause

    narrator "{i}Wait… Isn’t that?{/i}"

    chace "Derek?"

    isagani "Derek? You mean your boss? Why is he here?"

    narrator "{i}Yep. That’s my boss. In the flesh.{/i}"

    narrator "{i}Beside him is a woman—looking bored as she taps her foot and checks her nails. Is she his wife? I’ve only heard about her in passing, mostly in the context of Derek’s stories about their “whirlwind romance”{/i}"

    hide white_overlay
    hide 58 
    with dissolve

    play music beachfront_hotel

    hide chace CP1_normal
    hide isagani C_normal
    show derek normal at left
    with dissolve

    derek "No, Liz, absolutely not! Your request for leave is DENIED. You’re out of leave credits! Denied. D-E-N-I-E-D. You ain’t got no alibi."

    derek "You know what that spells? It spells get your butt back to work tomorrow. Chace will be joining us at the 28th so you better make sure everything’s prepared!"

    narrator "{i}The woman beside him rolls her eyes and impatiently stamps her foot.{/i}"

    derek "Liz, if you think this is some kind of holiday miracle, you’re mistaken. I'll see you bright and early tomorrow. Yeah, yeah. Merry Christmas to you too."

    narrator "{i}He pockets his phone and then heads toward the reception desk.{/i}"

    show recep_juan normal at right with dissolve

    show recep_juan smiling

    recep_juan "Oh, Sir! Ma’am! Merry Christmas! Welcome to Hernan Resorts! Name please?"

    derek "Derek Jinglebum."

    recep_juan "Okay, sir. Please have a seat as I check our system. Thank youuuu!"

    show recep_juan normal

    hide recep_juan normal with dissolve
    
    narrator "{i}Before I can say anything else, Derek finally spots us. His eyes widen in surprise, and he strides over.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at right
    show derek normal at center
    with dissolve

    derek "Chace! My man! My star performer! What are the odds, huh?"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    narrator "{i}I force a smile, still caught off guard.{/i}"

    chace "Yeah... I wasn’t expecting to see you either, Derek."

    narrator "{i}He gestures to the woman next to him.{/i}"

    derek "This is my lovely wife, Soledad—oh, wait, let me introduce you properly."

    derek "Honey, this is Chace, the guy I was telling you about. He’s the one keeping the Jenkins-Harper project alive! He’ll be staying in this hotel with us!"

    narrator "{i}His wife, without saying a word, raises her finger at us. Talk about subtlety. She just flips us off, staring dead-eyed.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "*holding back laughter*"

    derek "Hahaha! She just has a nice sense of humor. She’s a firecracker once you get to know her. Aren’t you, babe?"

    narrator "{i}After a few minutes of silence, he pats me in the back.{/i}"

    derek "Anyway! We’re here for the holidays, treating the wife to a nice tropical Christmas and a New Year. You know how it is—gotta earn those husband points. But hey, work never stops, am I right?"

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
    chace "*nervous chuckle* Um… yeah…"

    derek "Since we’re both here, how about we hit the beach tomorrow? Boracay’s beaches are something else this time of year. Perfect for a little fun in the sun!"

    narrator "{i}I give him an awkward smile, trying to figure out how to answer that.{/i}"

    chace "Uh, I don’t know, Derek. My leave ends on the 28th, and I’ve got to get back to work pretty soon."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    derek "What? Why? Did something happen here-"

    narrator "{i}He stops dead in his tracks, raising an eyebrow at me.{/i}"

    derek "Wait a minute. Let me ask you something, Chace. Be honest. Have you even checked your work email yet?"

    menu:
        "Yes.":
            show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
            show isagani alternate_costume_pose_2_polo_2_normal
            chace "Yes, I totally read my work email."

            isagani "Really? Are you sure?"

            derek "Ahmm… Yeah, sure sure. Whatever you say. And what did the emails say?"

            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
            chace "It was, uh, very... informative."

            show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
            derek "*chuckles* You’re such a dork, Chace. I can tell you didn’t read it."

            jump common19
        "No.":
            jump common19


    label common19:
        stop music fadeout 1.0
            
    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "Okay, fine. I didn’t read it. But in my defense, it was the holidays! I had family to think about, you know?"

    derek "Well, let me enlighten you, my star performer. You, my friend, are going to love this."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    narrator "{i}He leans in closer, a mischievous glint in his eye.{/i}"

    play music more_festivities

    derek "You see, thanks to your hard work launching the Jenkins-Harper project—while you were out of the office, might I add—the management has come to a very interesting conclusion."

    derek "The higher-ups realized that renting an office? Total waste of resources. Why? Because you—yes, you—proved that we can be just as productive, if not more, without sitting in some stuffy office all day."

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_shocked
    narrator "{i}My mouth drops open. Remote work? That changes everything. Instead of having to fly back to the States immediately, I could stay here in the Philippines longer.{/i}"

    derek "That’s right! The company’s decided that remote work is the way to go, permanently. No more commute, no more endless meetings about meetings. Just straight-up productivity from wherever you are."

    narrator "{i}I blink, processing his words. Did I really just change the company’s entire approach?{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    chace "So… they’re letting everyone work remotely now?"

    derek "Yep! And guess who’s to thank for that? You. Management took notice of your performance. You handled the Jenkins-Harper launch from here, and not only did you keep everything on track, but you exceeded expectations."

    derek "Turns out, you didn’t need to be in the office to be our top performer. The Jenkins-Harper launch? That sealed the deal."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "Are you serious? I thought I’d be in trouble for not reading my emails."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    derek "Quite the opposite. They’re thrilled. You’ve basically revolutionized our workflow. The higher-ups are even thinking about reworking the whole department’s structure to embrace more flexibility."

    derek "I forgot to mention, we lost a few folks—Rose, Shann Enriquez, Frances Grace, and Kesha. Always at the office but they weren’t exactly pulling their weight. Good riddance."

    narrator "{i}I stood there, stunned. Derek’s words were still echoing in my head, and I could hardly believe what he’d just said. I changed the entire company’s policy?{/i}"

    call extra_derek_snowman from return_extra_derek_snowman

    narrator "{i}They’re going fully remote because of my work on the Jenkins-Harper project? I had thought I was just doing my job and trying my best to be a good team player, but it turned out I’d shifted the whole dynamic.{/i}"

    derek "You’re the reason we’re moving forward, Chace. The way you’ve handled the project, even from a distance, showed them that location doesn’t define performance. You’ve set the standard, and they’re all for it."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "It’s… It’s a Christmas miracle!"

    derek "Miracle? I wouldn’t go that far, my star performer. Let’s just say you earned it through a lot of hard work. Give yourself some credit!"

    isagani "Walang. Himala! *chuckles* But seriously though, you deserve it, Chace."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    chace "Thanks, Derek… For all this time I thought nobody was seeing the effort I put into the company. This means a lot…"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    derek "So, what do you say? Tomorrow, we hit the beach, relax a little, and celebrate your success. You’ve earned it, my friend."

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_happy
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing
    show isagani alternate_costume_pose_2_polo_2_normal
    chace "Sure! I’ll introduce you to my friends! This is Isagani, an amazing tour guide here in Boracay. And my… boyfriend."

    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}Isagani smiles. He extends his hand to Derek. He shakes it in return as his eyes widen.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    derek "Boyfriend? You have a boyfriend now?! That’s amazing! Soledad, look! He’s got a boyfriend now!"

    narrator "{i}Soledad glares at us and raises the finger again. She mutters something in Filipino that sounds less than friendly.{/i}"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "What was that about?"

    hide chace CP1_normal
    hide isagani C_normal 
    with dissolve

    show bebot normal at left with dissolve

    bebot "Ma’am, please refrain from giving your fellow guests the middle finger. If there’s anything I can assist you with to help make your stay merrier, please let me know. Ho ho ho!"

    derek "N-Never mind. She’s just tired from the jet lag."

    show recep_juan normal at right with dissolve

    recep_juan "Well, Sir Derek, Ma’am, your room is ready! I hope you enjoy your stay with us this holiday season. Here are your keycards."

    show recep_juan explaining

    recep_juan "Separate rooms for you both. Are you sure you want to have separate rooms, though? We have vacancies for-"

    derek "Separate rooms please. Thanks."

    show recep_juan nervous

    recep_juan "I-I won’t question that. Here you go. Room 1009 and 1010. Both have two king-sized beds and both have free breakfast at the buffet. Housekeeping is everyday."

    show recep_juan smiling

    recep_juan "If there’s anything we can do to make it more magical, you just let us know! Merry Christmas!"

    show recep_juan nervous

    narrator "{i}The wife scowls at the receptionist and also gives him the not-so-merry gesture, making him flinch a bit. What a delightful woman.{/i}"

    recep_juan "Heh- No need for that, ma’am. Enjoy your stay?"
    
    narrator "{i}He hands over the keycards, and Derek gives him a half-hearted thumbs up as he leads his wife toward the elevator.{/i}"

    show recep_juan normal

    derek "Let’s go, honey. See you soon, Chace! Again, check your work emails!"

    hide derek normal with dissolve

    show recep_juan worried

    recep_juan "Guys, we have a terror guest. Yeah… Total meanie. Watch yourselves."

    show bebot happy

    bebot "Operation: Discreet Guest Service Alert activated! I shall proceed with… impeccable customer service. Let’s keep it extra sparkly and seasonably delightful!"

    show bebot normal

    hide bebot normal
    hide recep_juan normal 
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile at left
    show isagani alternate_costume_pose_2_polo_2_normal at midleft
    with dissolve

    stop music fadeout 1.0

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    narrator "{i}My heart races with excitement as it all sank in. I’m staying here. I’m not going back to the office. I could keep living this tropical life in Boracay, working remotely while surrounded by the people I care about. A huge grin spread across my face.{/i}"

    chace "I’m staying. I’m STAYING!"

    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Are-Are you sure you’re staying?"

    play music chace_theme

    show isagani alternate_costume_pose_2_polo_2_normal
    narrator "{i}I nod. Without a word, Isagani pulls me into a tight embrace, his arms wrapping around me as if he never wanted to let go.{/i}"

    isagani "I’m so happy. We get to stay together."

    chace "Yeah. We do. I’m not going anywhere, Gani."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show isagani alternate_costume_pose_2_polo_2_normal
    show maja pink_dress_normal_face at center with dissolve
    narrator "{i}Maja came running, and she practically tackled me in a hug.{/i}"

    show maja pink_dress_normal_face
    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    maja "I heard everything! Ahhh! Oh my God! Kuya, that’s amazing! You did it! You get to stay!"

    show maja pink_dress_normal_face    
    show white alternate_pose_1_sando_normal_v2 at midright
    show liang alternate_pose_1_shirt_normal at right
    with dissolve

    show white alternate_pose_1_sando_normal_v2
    joonho "Looks like you get to live the dream. I’m happy for you, man."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked
    chace "Huh? How did you guys get here?"

    show white alternate_pose_1_sando_normal_v2
    joonho "We were here the entire time, Chace."

    show liang alternate_pose_1_shirt_normal
    liang "We saw how that woman flipped you guys out! HAHAHA!"

    show maja pink_dress_normal_face
    show maja pink_dress_normal_face
    maja "Hahaha! Omg! She was so mean! What is up with her?"

    show maja pink_dress_normal_face
    show isagani alternate_costume_pose_2_polo_2_normal
    isagani "Anyway, what now? You get to stay with us. Maybe we can do another activity."

    show chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing
    chace "I need to check on my work emails though. I might have missed a lot."

    show isagani alternate_costume_pose_2_polo_2_normal
    joonho "You can do that later. Besides, it’s 9pm in the evening."

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy
    show isagani alternate_costume_pose_2_polo_2_normal
    show maja pink_dress_normal_face
    liang "Oh! I know what we can do right now! LET’S GO TO THE BAR!"

    narrator "{i}Isagani and I held each other a little longer. It was perfect—this whole thing was perfect.{/i}"

    show chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile
    show white alternate_pose_1_sando_normal_v2
    joonho "I wanna go parasailing tomorrow. You’re staying, so no excuses, Chace."

    narrator "{i}And tomorrow, apparently, I’d be flying high in the sky with my ridiculous friends, my beautiful sister, and my handsome boyfriend.{/i}"

    window hide
    show white_overlay
    show 59 at truecenter 
    with dissolve
    pause
    hide white_overlay
    hide 59 
    with dissolve
    window show

    narrator "{i}It couldn’t get any better than this. Merry Christmas to me.{/i}"

    hide chace CP1_normal
    hide isagani C_normal
    hide maja C_normal
    hide white
    hide liang
    show recep_juan normal
    with dissolve

    show recep_juan smiling

    recep_juan "Wait so, does that mean you’re all celebrating the New Year here? AWESOME!!"

    show recep_juan normal

    window hide
    stop music fadeout 1.0
    scene bg black with Dissolve(1.0)

    $ renpy.movie_cutscene("videos/Credits Real Update.webm")

    show bg ending_screen 
    window show
    narrator "{i}Don't forget to save your playthrough before exiting.{/i}"

    pause

    return
