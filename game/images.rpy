# Sprite, background, and illustration definitions.

init:
    ## character images
    ### young chace
    image chace_young_xmas = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Chace/kid chace xmas.webp",crop=(0,0,497,900),size=(275,720), fit="contain")
    image chace young_xmas = At('chace_young_xmas', sprite_highlight('chace'))

    image chace_young_normal = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Chace/kid chace base.webp",crop=(0,0,497,900),size=(275,720), fit="contain")
    image chace young_normal = At('chace_young_normal', sprite_highlight('chace'))

    image chace_young_cry = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Chace/kid chace crying.webp",crop=(0,0,497,900),size=(275,720), fit="contain")
    image chace young_cry = At('chace_young_cry', sprite_highlight('chace'))


    ### young mateo
    image mateo_xmas = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old xmas.webp",crop=(0,0,565,600),size=(300,720), fit="contain")
    image mateo xmas = At('mateo_xmas', sprite_highlight('mateo'))

    image mateo_normal = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old.webp",crop=(0,0,565,600),size=(300,720), fit="contain")
    image mateo normal = At('mateo_normal', sprite_highlight('mateo'))

    image mateo_cry = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old crying.webp",crop=(0,0,565,600),size=(300,720), fit="contain")
    image mateo cry = At('mateo_cry', sprite_highlight('mateo'))

    ### belen
    image belen_normal = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Belen Mcshane/mother.webp",crop=(0,0,593,1015),size=(340,720), fit="contain")
    image belen normal = At('belen_normal', sprite_highlight('belen'))

    ### Chace
    image chace_CP1_angry = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/5. CASUAL - ANGRY FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_angry = At('chace_CP1_angry', sprite_highlight('chace'))

    image chace_CP1_angry2 = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/5. CASUAL(2) - ANGRY FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_angry2 = At('chace_CP1_angry2', sprite_highlight('chace'))

    image chace_CP1_normal = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/2. CASUAL - NORMAL FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_normal = At('chace_CP1_normal', sprite_highlight('chace'))

    image chace_CP1_sad = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/4. CASUAL - SAD FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_sad = At('chace_CP1_sad', sprite_highlight('chace'))

    image chace_CP1_happy = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/3. CASUAL - HAPPY FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_happy = At('chace_CP1_happy', sprite_highlight('chace'))

    image chace_CP1_smile = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/1. CASUAL - SMILE FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_smile = At('chace_CP1_smile', sprite_highlight('chace'))

    image chace_CP1_sleeping = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/9. CASUAL - SLEEPING FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_sleeping = At('chace_CP1_sleeping', sprite_highlight('chace'))

    image chace_CP1_scared = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/11. CASUAL - SCARED FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_scared = At('chace_CP1_scared', sprite_highlight('chace'))

    image chace_CP1_shy = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/10. CASUAL - SHY FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_shy = At('chace_CP1_shy', sprite_highlight('chace'))

    image chace_CP1_sad = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/4. CASUAL - SAD FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP1_sad = At('chace_CP1_sad', sprite_highlight('chace'))

    image chace_CP2_normal = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/2. CASUAL(2) - NORMAL FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP2_normal = At('chace_CP2_normal', sprite_highlight('chace'))

    image chace_CP2_shocked = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/12. CASUAL(2) - SHOCKED FACE.webp",crop=(0,0,1412,2328),size=(380,720), fit="contain")
    image chace CP2_shocked = At('chace_CP2_shocked', sprite_highlight('chace'))

    image chace_SP1_normal = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/SWIM WEAR/1. SWIM WEAR - NORMAL.webp",crop=(0,0,1546,2399),size=(380,720), fit="contain")
    image chace SP1_normal = At('chace_SP1_normal', sprite_highlight('chace'))

    image chace_SP1_blush = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/SWIM WEAR/7. SWIM WEAR - BLUSHING FACE.webp",crop=(0,0,1546,2399),size=(380,720), fit="contain")
    image chace SP1_blush = At('chace_SP1_blush', sprite_highlight('chace'))

    image chace_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/CHUNG-HEE COSPLAY/1. CHUNG-HEE - NORMAL FACE.webp",crop=(0,0,2763,2446),size=(650,720), fit="contain")
    image chace cosplay_normal = At('chace_cosplay_normal', sprite_highlight('chace'))

    image chace_xmas_normal = Transform("images/CROPPED_CHARACTERS/Chace Mcshane/SANTA/1. SANTA - NORMAL.webp",crop=(0,0,1412,2346),size=(350,720), fit="contain")
    image chace xmas_normal = At('chace_xmas_normal', sprite_highlight('chace'))

    ### Maja
    image maja_C_normal = Transform("images/CROPPED_CHARACTERS/Maja Angeles/CASUAL/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1542,2300),size=(370,720), fit="contain")
    image maja C_normal= At('maja_C_normal', sprite_highlight('maja'))

    image maja_S_normal = Transform("images/CROPPED_CHARACTERS/Maja Angeles/SWIM SUIT/1. SWIM SUIT - WITH HEADBAND.webp",crop=(0,0,1830,2500),size=(380,720), fit="contain")
    image maja S_normal= At('maja_S_normal', sprite_highlight('maja'))
    
    image maja_S_headband = Transform("images/CROPPED_CHARACTERS/Maja Angeles/SWIM SUIT/1. SWIM SUIT - NORMAL FACE.webp",crop=(0,0,1830,2500),size=(380,720), fit="contain")
    image maja S_headband= At('maja_S_headband', sprite_highlight('maja'))

    image maja_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Maja Angeles/MAJA - ELISHA COSTUME.webp",crop=(0,0,1448,2364),size=(360,720), fit="contain")
    image maja cosplay_normal= At('maja_cosplay_normal', sprite_highlight('maja'))

    image maja_xmas_normal = Transform("images/CROPPED_CHARACTERS/Maja Angeles/CHRISTMAS COSTUME/1. XMAS COSTUME - NORMAL.webp",crop=(0,0,1866,2500),size=(380,720), fit="contain")
    image maja xmas_normal= At('maja_xmas_normal', sprite_highlight('maja'))
    
    ### Isagani
    image isagani_C_normal = Transform("images/CROPPED_CHARACTERS/Isagani Natividad/CASUAL/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1616,2200),size=(450,720), fit="contain")
    image isagani C_normal = At('isagani_C_normal', sprite_highlight('isagani'))

    image isagani_S_normal = Transform("images/CROPPED_CHARACTERS/Isagani Natividad/SWIM WEAR/1. SWIM WEAR - NORMAL FACE.webp",crop=(0,0,1904,2300),size=(500,900), fit="contain")
    image isagani S_normal = At('isagani_S_normal', sprite_highlight('isagani'))

    image isagani_fire_normal = Transform("images/CROPPED_CHARACTERS/Isagani Natividad/FIRE DANCER COSTUME/1. FIRE DANCE - NORMAL FACE.webp",crop=(0,0,3344,2900), size=(800, 900), fit="contain")
    image isagani fire_normal = At('isagani_fire_normal', sprite_highlight('isagani'))

    image isagani_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Isagani Natividad/DORIAN COSTUME/1. DORIAN - NORMAL FACE.webp",crop=(0,0,1670,2455), size=(400, 900), fit="contain")
    image isagani cosplay_normal = At('isagani_cosplay_normal', sprite_highlight('isagani'))

    image isagani_xmas_normal = Transform("images/CROPPED_CHARACTERS/Isagani Natividad/CHRISTMAS COSTUME/1. DEER - NORMAL FACE.webp",crop=(0,0,1630,2394), size=(425, 900), fit="contain")
    image isagani xmas_normal = At('isagani_xmas_normal', sprite_highlight('isagani'))
    
    ### Liang
    image liang_highlight = Transform("images/CROPPED_CHARACTERS/Liang Go/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1766,2400),size=(450,720), fit="contain")
    image liang = At('liang_highlight', sprite_highlight('liang'))

    image liang_S_normal = Transform("images/CROPPED_CHARACTERS/Liang Go/1. BEACH WEAR - LIANG.webp",crop=(0,0,1512,2400),size=(380,720), fit="contain")
    image liang S_normal= At('liang_S_normal', sprite_highlight('liang'))

    image liang_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Liang Go/1. YUXUAN - LIANG.webp",crop=(0,0,1780,2400),size=(425,720), fit="contain")
    image liang cosplay_normal= At('liang_cosplay_normal', sprite_highlight('liang'))

    image liang_xmas_normal = Transform("images/CROPPED_CHARACTERS/Liang Go/LIANG CHRISTMAS COSTUME_.webp",crop=(0,0,1766,2400),size=(425,720), fit="contain")
    image liang xmas_normal= At('liang_xmas_normal', sprite_highlight('liang'))

    ### White/ Joon-ho
    image white_highlight = Transform("images/CROPPED_CHARACTERS/Hwang Joon-ho/CASUAL/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1660,2400),size=(425,720), fit="contain")
    image white = At('white_highlight', sprite_highlight('white'))

    image white_S_normal = Transform("images/CROPPED_CHARACTERS/Hwang Joon-ho/1. SWIM SUIT - JOONHO.webp",crop=(0,0,2068,2400),size=(525,900), fit="contain")
    image white S_normal= At('white_S_normal', sprite_highlight('white'))

    image white_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Hwang Joon-ho/1. AKIRA COSPLAY - JOONHO.webp",crop=(0,0,1696,2300),size=(450,720), fit="contain")
    image white cosplay_normal= At('white_cosplay_normal', sprite_highlight('white'))

    image white_xmas_normal = Transform("images/CROPPED_CHARACTERS/Hwang Joon-ho/CHRISTMAS/1. CHRISTMAS - JOONHO.webp",crop=(0,0,1660,2300),size=(425,720), fit="contain")
    image white xmas_normal= At('white_xmas_normal', sprite_highlight('white'))

    ### Perla
    image perla_highlight = Transform("images/CROPPED_CHARACTERS/Perla/Perla Normal.webp",crop=(0,0,840,1057),size=(425,720), fit="contain")
    image perla = At('perla_highlight', sprite_highlight('perla'))

    image perla_S_normal = Transform("images/CROPPED_CHARACTERS/Perla/Perla Normal Real.webp",crop=(0,0,840,1060),size=(450,720), fit="contain")
    image perla S_normal = At('perla_S_normal', sprite_highlight('perla'))

    image perla_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Perla/Perla Camilla Reflection Link.webp",crop=(0,0,840,1200),size=(380,720), fit="contain")
    image perla cosplay_normal = At('perla_cosplay_normal', sprite_highlight('perla'))


    ### Keef
    image keef_highlight = Transform("images/CROPPED_CHARACTERS/Keef/Keef Normal.webp",crop=(0,0,818,1138),size=(425,720), fit="contain")
    image keef = At('keef_highlight', sprite_highlight('keef'))

    image keef_S_normal = Transform("images/CROPPED_CHARACTERS/Keef/Keef Swimwear.webp",crop=(0,0,743,1132),size=(380,720), fit="contain")
    image keef S_normal = At('keef_S_normal', sprite_highlight('keef'))

    image keef_S_shirtless = Transform("images/CROPPED_CHARACTERS/Keef/Keef Shirtless.webp",crop=(0,0,743,1132),size=(380,720), fit="contain")
    image keef S_shirtless = At('keef_S_shirtless', sprite_highlight('keef'))


    ### Noel
    image noel_highlight = Transform("images/CROPPED_CHARACTERS/Noel Bautista/Noel Normal.webp",crop=(0,0,758,1134),size=(425,720), fit="contain")
    image noel = At('noel_highlight', sprite_highlight('noel'))

    image noel_S_normal = Transform("images/CROPPED_CHARACTERS/Noel Bautista/Noel Shirtless.webp",crop=(0,0,758,1128),size=(380,720), fit="contain")
    image noel S_normal = At('noel_S_normal', sprite_highlight('noel'))

    image noel_cosplay_normal = Transform("images/CROPPED_CHARACTERS/Noel Bautista/Noel Svante Cosplay.webp",crop=(0,0,1195,1141),size=(625,720), fit="contain")
    image noel cosplay_normal = At('noel_cosplay_normal', sprite_highlight('noel'))

    image noel_xmas = Transform("images/CROPPED_CHARACTERS/Noel Bautista/Noel Normal.webp",crop=(0,0,758,1134),size=(380,720), fit="contain")
    image noel xmas = At('noel_xmas', sprite_highlight('noel'))

    ### Alon
    image alon_C_normal = Transform("images/CROPPED_CHARACTERS/Father Alon/father-by-ico normalface.webp",crop=(0,0,876,1300),size=(380,720), fit="contain")
    image alon C_normal = At('alon_C_normal', sprite_highlight('alon'))

    image alon_C_sad = Transform("images/CROPPED_CHARACTERS/Father Alon/father-by-ico sad face.webp",crop=(0,0,876,1300),size=(380,720), fit="contain")
    image alon C_sad = At('alon_C_sad', sprite_highlight('alon'))

    image alon_ST_normal = Transform("images/CROPPED_CHARACTERS/Father Alon/father Alon swimsuit.webp",crop=(0,0,876,1300),size=(380,720), fit="contain")
    image alon ST_normal = At('alon_ST_normal', sprite_highlight('alon'))

    image alon_SS_normal = Transform("images/CROPPED_CHARACTERS/Father Alon/father Alon topless.webp",crop=(0,0,876,1300),size=(380,720), fit="contain")
    image alon SS_normal = At('alon_SS_normal', sprite_highlight('alon'))

    image alon_cosplay = Transform("images/CROPPED_CHARACTERS/Father Alon/father Alon Magnus cosplay.webp",crop=(0,0,1794,1450),size=(800,720), fit="contain")
    image alon cosplay = At('alon_cosplay', sprite_highlight('alon'))

    ### Princess
    image princess_normal = Transform("images/CROPPED_CHARACTERS/Princess Payapa/princess payapa pamplona colored.webp",crop=(0,0,577,826),size=(380,720), fit="contain")
    image princess normal = At('princess_normal', sprite_highlight('princess'))

    image princess_mean = Transform("images/CROPPED_CHARACTERS/Princess Payapa/princess payapa pamplona colored mean.webp",crop=(0,0,577,826),size=(380,720), fit="contain")
    image princess mean = At('princess_mean', sprite_highlight('princess'))

    ### Stanislaw
    image stanislaw_normal = Transform("images/CROPPED_CHARACTERS/Stanislaw Manansala/stanislaw colored-blackhair.webp",crop=(0,0,473,861),size=(300,720), fit="contain")
    image stanislaw normal = At('stanislaw_normal', sprite_highlight('stanislaw'))

    image stanislaw_bored = Transform("images/CROPPED_CHARACTERS/Stanislaw Manansala/stanislaw colored-blackhair- bored.webp",crop=(0,0,473,861),size=(300,720), fit="contain")
    image stanislaw bored = At('stanislaw_bored', sprite_highlight('stanislaw'))

    ### Receptionist Juan
    image recep_juan_normal = Transform("images/CROPPED_CHARACTERS/Receptionist Juan/Juan normal.webp",crop=(0,0,319,580),size=(330,720), fit="contain")
    image recep_juan normal = At('recep_juan_normal', sprite_highlight('recep_juan'))
    image recep_juan_laugh = Transform("images/CROPPED_CHARACTERS/Receptionist Juan/Juan laughing TRANSPARENT.webp",crop=(0,0,319,580),size=(330,720), fit="contain")
    image recep_juan laugh = At('recep_juan_laugh', sprite_highlight('recep_juan'))

    ### Bebot
    image bebot_normal = Transform("images/CROPPED_CHARACTERS/Bebot/Bebot Normal.webp",crop=(0,0,1295,1676),size=(380,720), fit="contain")
    image bebot normal = At('bebot_normal', sprite_highlight('bebot'))

    ### Derek
    image derek_normal = Transform("images/CROPPED_CHARACTERS/Derek/DEREK NORMAL.webp",crop=(0,0,831,1100),size=(450,720), fit="contain")
    image derek normal = At('derek_normal', sprite_highlight('derek'))

    ## Facial expressions use the existing outfit framing and speaker highlighting.
    python:
        def _expression_sprite(base_image, filename, speaker):
            framed_sprite = renpy.get_registered_image(base_image)
            return At(framed_sprite("images/CROPPED_CHARACTERS/" + filename), sprite_highlight(speaker))

    image chace young_happy = _expression_sprite(
        "chace_young_normal",
        "OPENING SPRITES/Kid Chace/kid chace happy.webp",
        "chace")
    image chace young_sad = _expression_sprite(
        "chace_young_normal",
        "OPENING SPRITES/Kid Chace/kid chace sad.webp",
        "chace")
    image mateo talking = _expression_sprite(
        "mateo_normal",
        "OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old talking.webp",
        "mateo")
    image mateo sad = _expression_sprite(
        "mateo_normal",
        "OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old sad.webp",
        "mateo")
    image belen happy = _expression_sprite(
        "belen_normal",
        "OPENING SPRITES/Belen Mcshane/mother happy.webp",
        "belen")
    image chace CP1_blush = _expression_sprite(
        "chace_CP1_normal",
        "Chace Mcshane/CASUAL/8. CASUAL - BLUSHING FACE.webp",
        "chace")
    image chace CP1_shocked = _expression_sprite(
        "chace_CP1_normal",
        "Chace Mcshane/CASUAL/12. CASUAL - SHOCKED FACE.webp",
        "chace")
    image chace SP1_happy = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/3. SWIM WEAR - HAPPY.webp",
        "chace")
    image chace SP1_sad = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/4. SWIM WEAR - SAD FACE.webp",
        "chace")
    image chace cosplay_shocked = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/10. CHUNG-HEE - SHOCKED FACE.webp",
        "chace")
    image chace cosplay_shy = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/8. CHUNG-HEE - SHY FACE.webp",
        "chace")
    image maja C_smile = _expression_sprite(
        "maja_C_normal",
        "Maja Angeles/CASUAL/2. CASUAL - SMILE.webp",
        "maja")
    image maja C_sad = _expression_sprite(
        "maja_C_normal",
        "Maja Angeles/CASUAL/3. CASUAL - SAD.webp",
        "maja")
    image maja C_happy = _expression_sprite(
        "maja_C_normal",
        "Maja Angeles/CASUAL/4. CASUAL - HAPPYY.webp",
        "maja")
    image maja C_blush = _expression_sprite(
        "maja_C_normal",
        "Maja Angeles/CASUAL/6. CASUAL - BLUSHING.webp",
        "maja")
    image maja C_shy = _expression_sprite(
        "maja_C_normal",
        "Maja Angeles/CASUAL/7. CASUAL - SHY.webp",
        "maja")
    image isagani C_sad = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/3. CASUAL - SAD FACE.webp",
        "isagani")
    image isagani C_happy = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/4. CASUAL - HAPPY FACE.webp",
        "isagani")
    image isagani C_sleeping = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/7. CASUAL - SLEEPING FACE.webp",
        "isagani")
    image isagani C_shy = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/8. CASUAL - SHY FACE.webp",
        "isagani")
    image white C_smile = _expression_sprite(
        "white_highlight",
        "Hwang Joon-ho/CASUAL/2. CASUAL - SMILE.webp",
        "white")
    image white C_blush = _expression_sprite(
        "white_highlight",
        "Hwang Joon-ho/CASUAL/6. CASUAL - BLUSHING.webp",
        "white")
    image perla S_wink = _expression_sprite(
        "perla_S_normal",
        "Perla/Perla Swimwear Wink.webp",
        "perla")
    image liang S_laugh = _expression_sprite(
        "liang_S_normal",
        "Liang Go/Swimwear/1. BEACH WEAR - LIANG laughing.webp",
        "liang")
    image keef C_normal = At("keef_highlight", sprite_highlight("keef"))
    image keef C_smile = _expression_sprite(
        "keef_highlight",
        "Keef/Normal Outfit/Keef smiling.webp",
        "keef")
    image keef C_surprised = _expression_sprite(
        "keef_highlight",
        "Keef/Normal Outfit/Keef SUPRISED.webp",
        "keef")
    image keef S_happy = _expression_sprite(
        "keef_S_normal",
        "Keef/keef Swimwear happy.webp",
        "keef")
    image noel confused = _expression_sprite(
        "noel_highlight",
        "Noel Bautista/Noel Normal Confused.webp",
        "noel")
    image recep_juan worried = _expression_sprite(
        "recep_juan_normal",
        "Receptionist Juan/Juan worried.webp",
        "recep_juan")
    image recep_juan nervous = _expression_sprite(
        "recep_juan_normal",
        "Receptionist Juan/Juan nervous.webp",
        "recep_juan")
    image bebot talking = _expression_sprite(
        "bebot_normal",
        "Bebot/Bebot Open Mouth.webp",
        "bebot")
    image bebot happy = _expression_sprite(
        "bebot_normal",
        "Bebot/Bebot Super Happy.webp",
        "bebot")

    image belen sad = _expression_sprite(
        "belen_normal",
        "OPENING SPRITES/Belen Mcshane/mother sad.webp",
        "belen")
    image recep_juan smiling = _expression_sprite(
        "recep_juan_normal",
        "Receptionist Juan/Juan smiling.webp",
        "recep_juan")
    image recep_juan explaining = _expression_sprite(
        "recep_juan_normal",
        "Receptionist Juan/Juan explaining.webp",
        "recep_juan")
    image white C_angry = _expression_sprite(
        "white_highlight",
        "Hwang Joon-ho/CASUAL/5. CASUAL - ANGRY.webp",
        "white")
    image white xmas_smile = _expression_sprite(
        "white_xmas_normal",
        "Hwang Joon-ho/CHRISTMAS/2. CHRISTMAS - SMILEE.webp",
        "white")
    image white xmas_shy = _expression_sprite(
        "white_xmas_normal",
        "Hwang Joon-ho/CHRISTMAS/7. CHRISTMAS - SHY.webp",
        "white")
    image maja xmas_happy = _expression_sprite(
        "maja_xmas_normal",
        "Maja Angeles/CHRISTMAS COSTUME/4. XMAS COSTUME - HAPPY.webp",
        "maja")
    image maja xmas_smile = _expression_sprite(
        "maja_xmas_normal",
        "Maja Angeles/CHRISTMAS COSTUME/2. XMAS COSTUME - SMILE.webp",
        "maja")
    image chace xmas_happy = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/3. SANTA - HAPPY.webp",
        "chace")

    image chace CP2_smile = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/1. CASUAL(2) - SMILE FACE.webp",
        "chace")
    image chace CP2_happy = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/3. CASUAL(2) - HAPPY FACE.webp",
        "chace")
    image chace CP2_sad = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/4. CASUAL(2) - SAD FACE.webp",
        "chace")
    image chace CP2_angry = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/6. CASUAL(2) - ANGRY FACE (2).webp",
        "chace")
    image chace CP2_blush = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/8. CASUAL(2) - BLUSHING FACE.webp",
        "chace")
    image chace CP2_shy = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/10. CASUAL(2) - SHY FACE.webp",
        "chace")
    image chace CP2_scared = _expression_sprite(
        "chace_CP2_normal",
        "Chace Mcshane/CASUAL/11. CASUAL(2) - SCARED FACE.webp",
        "chace")

    image belen demure = _expression_sprite(
        "belen_normal",
        "OPENING SPRITES/Belen Mcshane/mother demure.webp",
        "belen")
    image mateo demure = _expression_sprite(
        "mateo_normal",
        "OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old demure.webp",
        "mateo")
    image maja C_annoyed = _expression_sprite(
        "maja_C_normal",
        "Maja Angeles/CASUAL/5. CASUAL - ANNOYED.webp",
        "maja")
    image white C_sad = _expression_sprite(
        "white_highlight",
        "Hwang Joon-ho/CASUAL/3. CASUAL - SAD.webp",
        "white")
    image white C_happy = _expression_sprite(
        "white_highlight",
        "Hwang Joon-ho/CASUAL/4. CASUAL - HAPPY.webp",
        "white")
    image white C_shy = _expression_sprite(
        "white_highlight",
        "Hwang Joon-ho/CASUAL/7. CASUAL - SHY.webp",
        "white")
    image white xmas_happy = _expression_sprite(
        "white_xmas_normal",
        "Hwang Joon-ho/CHRISTMAS/4. CHRISTMAS - HAPPY.webp",
        "white")
    image white xmas_blush = _expression_sprite(
        "white_xmas_normal",
        "Hwang Joon-ho/CHRISTMAS/6. CHRISTMAS - BLUSHING.webp",
        "white")
    image isagani C_smile = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/2. CASUAL - SMILE FACE.webp",
        "isagani")
    image isagani C_angry = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/5. CASUAL - ANGRY FACE.webp",
        "isagani")
    image isagani C_blush = _expression_sprite(
        "isagani_C_normal",
        "Isagani Natividad/CASUAL/6. CASUAL - BLUSHING FACE.webp",
        "isagani")
    image isagani xmas_smile = _expression_sprite(
        "isagani_xmas_normal",
        "Isagani Natividad/CHRISTMAS COSTUME/2. DEER - SMILE FACE.webp",
        "isagani")
    image isagani xmas_happy = _expression_sprite(
        "isagani_xmas_normal",
        "Isagani Natividad/CHRISTMAS COSTUME/4. DEER - HAPPY FACE.webp",
        "isagani")
    image alon C_smirk = _expression_sprite(
        "alon_C_normal",
        "Father Alon/father Alon normal smirk.webp",
        "alon")
    image alon C_happy = _expression_sprite(
        "alon_C_normal",
        "Father Alon/father Alon normal.webp",
        "alon")
    image alon C_neutral = _expression_sprite(
        "alon_C_normal",
        "Father Alon/father-by-ico neutral face.webp",
        "alon")
    image perla S_sad = _expression_sprite(
        "perla_S_normal",
        "Perla/Perla Normal Sad.webp",
        "perla")
    image keef S_sad = _expression_sprite(
        "keef_S_normal",
        "Keef/Keef Swimwear Sad.webp",
        "keef")
    image noel smug = _expression_sprite(
        "noel_highlight",
        "Noel Bautista/Noel Normal Smug.webp",
        "noel")
    image noel xmas_confused = _expression_sprite(
        "noel_xmas",
        "Noel Bautista/Noel Normal Confused.webp",
        "noel")
    image recep_juan sad = _expression_sprite(
        "recep_juan_normal",
        "Receptionist Juan/Juan sad.webp",
        "recep_juan")

    image chace SP1_smile = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/2. SWIM WEAR - SMILE.webp",
        "chace")

    ## bg images
    image bg black = im.Scale("images/BACKGROUNDS/black.webp", 1280, 720)

    image bg chace_mateo_bedroom = im.Scale("images/BACKGROUNDS/OPENING BACKGROUNDS/Chace Mateo Bedroom.webp", 1280, 720)
    image bg chace_mateo_house = im.Scale("images/BACKGROUNDS/OPENING BACKGROUNDS/Chace Mateo House.webp", 1280, 720)

    image bg chace_mateo_crying = im.Scale("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid chace mateo crying car.webp", 1280, 720)

    image bg airport = im.Scale("images/BACKGROUNDS/Airport.webp", 1280, 720)

    image bg airplane = im.Scale("images/BACKGROUNDS/AIRPLANE.webp", 1280, 720)

    image bg maja_house_lightsOn = im.Scale("images/BACKGROUNDS/MAJA_S HOUSE.webp", 1280, 720)
    image bg maja_house_lightsOff = im.Scale("images/BACKGROUNDS/MAJA_S HOUSE LIGHTS OFF.webp", 1280, 720)

    image bg road_w_trees = im.Scale("images/BACKGROUNDS/Road with Trees - Thunderstorm.webp", 1280, 720)
    
    image bg beach_morning = im.Scale("images/BACKGROUNDS/BEACH SUNNY.webp", 1280, 720)
    image bg beach_thunderstorm = im.Scale("images/BACKGROUNDS/BEACH THUNDERSTORM.webp", 1280, 720)
    image bg beach_night = im.Scale("images/BACKGROUNDS/BEACH NIGHTTIME.webp", 1280, 720)
    
    image bg boat_thunderstorm = im.Scale("images/BACKGROUNDS/BEACH THUNDERSTORM.webp", 1280, 720)
    image bg boat_morning = im.Scale("images/BACKGROUNDS/BEACH SUNNY.webp", 1280, 720)
    
    image bg hotelRoom_lightsOn = im.Scale("images/BACKGROUNDS/HOTEL ROOM LIGHTS ON.webp", 1280, 720)
    image bg hotelRoom_lightsOff = im.Scale("images/BACKGROUNDS/Hotel Room Lights Off.webp", 1280, 720)
    image bg hotelRoom_lightsDimmed = im.Scale("images/BACKGROUNDS/HOTEL ROOM DIMMED LIGHTS  LIGHTS OFF.webp", 1280, 720)

    image bg hotel_reception = im.Scale("images/BACKGROUNDS/HOTEL RECEPTION.webp", 1280, 720)
    image bg hotel_buffet = im.Scale("images/BACKGROUNDS/restaurant.webp", 1280, 720)
    image bg hotel_lounge = im.Scale("images/BACKGROUNDS/HOTEL LOUNGE(1).webp", 1280, 720)
    image bg hotel_gym = im.Scale("images/BACKGROUNDS/Hotel Gym.webp", 1280, 720)

    image bg wave_club = im.Scale("images/BACKGROUNDS/WAVE CLUB.webp", 1280, 720)

    image bg crystal_cove_beach = im.Scale("images/BACKGROUNDS/Crystal Cove Beach.webp", 1280, 720)
    image bg banana_boat = Transform("images/BACKGROUNDS/BANANA BOAT.webp", size=(1280, 720), fit="fill")
    image bg crystal_cove_lagoon = im.Scale("images/BACKGROUNDS/Crystal Cove Lagoon.webp", 1280, 720)
    image bg crystal_cove_nipahuts = im.Scale("images/BACKGROUNDS/Crystal Cove Nipa Huts.webp", 1280, 720)
    image bg crystal_cove_pathway = im.Scale("images/BACKGROUNDS/Crystal Cove Pathway.webp", 1280, 720)

    image bg pool_thunderstorm = im.Scale("images/BACKGROUNDS/POOL THUNDERSTORM.webp", 1280, 720)
    image bg pool_night = im.Scale("images/BACKGROUNDS/POOL NIGHT.webp", 1280, 720)

    image bg beach_parasol = im.Scale("images/BACKGROUNDS/BEACH PARASOL.webp", 1280, 720)
    image bg beach_parasol_thunder = im.Scale("images/BACKGROUNDS/BEACH THUNDERSTORM.webp", 1280, 720)

    image bg sunny_side_cafe = im.Scale("images/BACKGROUNDS/Sunny Side Cafe.webp", 1280, 720)

    image bg church_outside = im.Scale("images/BACKGROUNDS/CHURCH OUTSIDE.webp", 1280, 720)
    image bg church_inside = im.Scale("images/BACKGROUNDS/CHURCH INSIDE.webp", 1280, 720)

    image bg milktea_shop = im.Scale("images/BACKGROUNDS/MILK TEA SHOP.webp", 1280, 720)

    image bg ending_screen = im.Scale("images/BACKGROUNDS/ending screen.webp", 1280, 720)

    image amelia regular = Transform("images/CROPPED_CHARACTERS/Amelia/Amelia Regular Outfit.webp", ysize=600, fit="contain")
    image dj_lolzky regular = Transform("images/CROPPED_CHARACTERS/DJ LOLZKY/Regular Outfit.webp", ysize=500, fit="contain")

    ## Numbered illus
    image 01_7 = Transform("images/NUMBERED_ILLUS/01.7.webp", ysize=720, fit="contain")
    image 05 = Transform("images/NUMBERED_ILLUS/05.webp", ysize=720, fit="contain")
    image 07 = Transform("images/NUMBERED_ILLUS/07.webp", ysize=720, fit="contain")
    image 08 = Transform("images/NUMBERED_ILLUS/08.webp", ysize=720, fit="contain")
    image 09 = Transform("images/NUMBERED_ILLUS/09.webp", ysize=720, fit="contain")
    image 10 = Transform("images/NUMBERED_ILLUS/10.webp", ysize=720, fit="contain")
    image 12 = Transform("images/NUMBERED_ILLUS/12.webp", ysize=720, fit="contain")
    image 13_2 = Transform("images/NUMBERED_ILLUS/13.2.webp", ysize=720, fit="contain")
    image 13 = Transform("images/NUMBERED_ILLUS/13.webp", ysize=720, fit="contain")
    image 14 = Transform("images/NUMBERED_ILLUS/14.webp", ysize=720, fit="contain")
    image 15 = Transform("images/NUMBERED_ILLUS/15.webp", ysize=720, fit="contain")
    image 16 = Transform("images/NUMBERED_ILLUS/16.webp", ysize=720, fit="contain")
    image 21 = Transform("images/NUMBERED_ILLUS/21.webp", ysize=720, fit="contain")
    image 22 = Transform("images/NUMBERED_ILLUS/22.webp", ysize=720, fit="contain")
    image 23 = Transform("images/NUMBERED_ILLUS/23.webp", ysize=720, fit="contain")
    image 24 = Transform("images/NUMBERED_ILLUS/24.webp", ysize=720, fit="contain")
    image 25 = Transform("images/NUMBERED_ILLUS/25.webp", ysize=720, fit="contain")
    image 26 = Transform("images/NUMBERED_ILLUS/26.webp", ysize=720, fit="contain")
    image 27 = Transform("images/NUMBERED_ILLUS/27.webp", ysize=720, fit="contain")
    image 28 = Transform("images/NUMBERED_ILLUS/28.webp", ysize=720, fit="contain")
    image 29 = Transform("images/NUMBERED_ILLUS/29.webp", ysize=720, fit="contain")
    image 30 = Transform("images/NUMBERED_ILLUS/30.webp", ysize=720, fit="contain")
    image 31 = Transform("images/NUMBERED_ILLUS/31.webp", ysize=720, fit="contain")
    image 33_2 = Transform("images/NUMBERED_ILLUS/33.2.webp", ysize=720, fit="contain")
    image 33 = Transform("images/NUMBERED_ILLUS/33.webp", ysize=720, fit="contain")
    image 35 = Transform("images/NUMBERED_ILLUS/35.webp", ysize=720, fit="contain")
    image 36 = Transform("images/NUMBERED_ILLUS/36.webp", ysize=720, fit="contain")
    image 36_5 = Transform("images/NUMBERED_ILLUS/36.5.webp", xsize=1280, fit="contain")
    image 38 = Transform("images/NUMBERED_ILLUS/38.webp", ysize=720, fit="contain")
    image 39 = Transform("images/NUMBERED_ILLUS/39.webp", ysize=720, fit="contain")
    image 40_5 = Transform("images/NUMBERED_ILLUS/40.5.webp", ysize=720, fit="contain")
    image 41 = Transform("images/NUMBERED_ILLUS/41.webp", ysize=720, fit="contain")
    image 43 = Transform("images/NUMBERED_ILLUS/43.webp", ysize=720, fit="contain")
    image 46 = Transform("images/NUMBERED_ILLUS/46.webp", ysize=720, fit="contain")
    image 47 = Transform("images/NUMBERED_ILLUS/47.webp", ysize=720, fit="contain")
    image 48 = Transform(
        Movie(
            play="videos/Princess Switcheroo the Musical.webm",
            image="images/NUMBERED_ILLUS/48.webp",
            start_image="images/NUMBERED_ILLUS/48.webp"),
        ysize=720,
        fit="contain")
    image 49 = Transform("images/NUMBERED_ILLUS/49.webp", ysize=720, fit="contain")
    image 50 = Transform("images/NUMBERED_ILLUS/50.webp", ysize=720, fit="contain")
    image 51 = Transform("images/NUMBERED_ILLUS/51.webp", ysize=720, fit="contain")
    image 52 = Transform("images/NUMBERED_ILLUS/52.webp", ysize=720, fit="contain")
    image 57 = Transform("images/NUMBERED_ILLUS/57.webp", ysize=720, fit="contain")
    image 58 = Transform("images/NUMBERED_ILLUS/58.webp", ysize=720, fit="contain")
    image 59 = Transform("images/NUMBERED_ILLUS/59.webp", ysize=720, fit="contain")
    image 60 = Transform("images/NUMBERED_ILLUS/60.webp", ysize=720, fit="contain")
    image 61 = Transform("images/NUMBERED_ILLUS/61.webp", ysize=720, fit="contain")
    image 62 = Transform("images/NUMBERED_ILLUS/62.webp", ysize=720, fit="contain")
    image 63 = Transform("images/NUMBERED_ILLUS/63.webp", ysize=720, fit="contain")
    image 64 = Transform("images/NUMBERED_ILLUS/64.webp", ysize=720, fit="contain")
    image 65 = Transform("images/NUMBERED_ILLUS/65.webp", ysize=720, fit="contain")

    image white_overlay="#fff"

    ## Crystal Cove montage
    image crystal_cove_montage swimming = Fixed(
        Solid("#000"),
        Transform("images/Untitled299_20261122104956.webp", ysize=720, fit="contain", align=(0.5, 0.5)),
    )
    image crystal_cove_montage pageant = Fixed(
        Solid("#000"),
        Transform("images/Untitled305_0014-49-44_20261209003455.webp", ysize=720, fit="contain", align=(0.5, 0.5)),
    )

    ## Food illus
    image food 01 = Transform("images/FOOD_ILLUS/FOOD01.webp", ysize=500, fit="contain")
    image food 02 = Transform("images/FOOD_ILLUS/FOOD02.webp", ysize=500, fit="contain")
    image food 03 = Transform("images/FOOD_ILLUS/FOOD03.webp", ysize=500, fit="contain")
    image food 04 = Transform("images/FOOD_ILLUS/FOOD04.webp", ysize=500, fit="contain")
    image food 05 = Transform("images/FOOD_ILLUS/FOOD05.webp", ysize=500, fit="contain")
    image food 06 = Transform("images/FOOD_ILLUS/FOOD06.webp", ysize=500, fit="contain")
    image food 07 = Transform("images/FOOD_ILLUS/FOOD07.webp", ysize=500, fit="contain")
    image food 08 = Transform("images/FOOD_ILLUS/FOOD08.webp", ysize=500, fit="contain")
    image food 09 = Transform("images/FOOD_ILLUS/FOOD09.webp", ysize=500, fit="contain")
    image food 10 = Transform("images/FOOD_ILLUS/FOOD10.webp", ysize=500, fit="contain")
    image food 11 = Transform("images/FOOD_ILLUS/FOOD11.webp", ysize=500, fit="contain")
    image food 12 = Transform("images/FOOD_ILLUS/FOOD12.webp", ysize=500, fit="contain")
    image food 13 = Transform("images/FOOD_ILLUS/FOOD13.webp", ysize=500, fit="contain")
    image food 14 = Transform("images/FOOD_ILLUS/FOOD14.webp", ysize=500, fit="contain")
    image food 15 = Transform("images/FOOD_ILLUS/FOOD15.webp", ysize=500, fit="contain")
    image food 16 = Transform("images/FOOD_ILLUS/FOOD16.webp", ysize=500, fit="contain")
    image food 17 = Transform("images/FOOD_ILLUS/FOOD17.webp", ysize=500, fit="contain")
