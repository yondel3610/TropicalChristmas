# Sprite, background, and illustration definitions.

init:
    ## character images
    ### young chace
    image chace_young_xmas = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_young_xmas.webp", crop=(0,0,550,1440), size=(275,720), fit="contain")
    image chace young_xmas = At('chace_young_xmas', sprite_highlight('chace'))

    image chace_young_normal = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Chace/kid chace base.webp",crop=(0,0,497,900),size=(275,720), fit="contain")
    image chace young_normal = At('chace_young_normal', sprite_highlight('chace'))

    image chace_young_cry = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_young_cry.webp", crop=(0,0,550,1440), size=(275,720), fit="contain")
    image chace young_cry = At('chace_young_cry', sprite_highlight('chace'))


    ### young mateo
    image mateo_xmas = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/mateo_xmas.webp", crop=(0,0,600,1440), size=(300,720), fit="contain")
    image mateo xmas = At('mateo_xmas', sprite_highlight('mateo'))

    image mateo_normal = Transform("images/CROPPED_CHARACTERS/OPENING SPRITES/Kid Mateo/kid mateo 4 yrs old.webp",crop=(0,0,565,600),size=(300,720), fit="contain")
    image mateo normal = At('mateo_normal', sprite_highlight('mateo'))

    image mateo_cry = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/mateo_cry.webp", crop=(0,0,600,1440), size=(300,720), fit="contain")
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

    image chace_SP1_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_SP1_normal.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
    image chace SP1_normal = At('chace_SP1_normal', sprite_highlight('chace'))

    image chace_SP1_blush = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_SP1_blush.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
    image chace SP1_blush = At('chace_SP1_blush', sprite_highlight('chace'))

    image chace_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_cosplay_normal.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
    image chace cosplay_normal = At('chace_cosplay_normal', sprite_highlight('chace'))

    image chace_xmas_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_xmas_normal.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
    image chace xmas_normal = At('chace_xmas_normal', sprite_highlight('chace'))

    ### Maja
    image maja_C_normal = Transform("images/CROPPED_CHARACTERS/Maja Angeles/CASUAL/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1542,2300),size=(370,720), fit="contain")
    image maja C_normal= At('maja_C_normal', sprite_highlight('maja'))

    image maja_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_S_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain")
    image maja S_normal= At('maja_S_normal', sprite_highlight('maja'))
    
    image maja_S_headband = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_S_headband.webp", crop=(0,0,740,1440), size=(370,720), fit="contain")
    image maja S_headband= At('maja_S_headband', sprite_highlight('maja'))

    image maja_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_cosplay_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain")
    image maja cosplay_normal= At('maja_cosplay_normal', sprite_highlight('maja'))

    image maja_xmas_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_xmas_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain")
    image maja xmas_normal= At('maja_xmas_normal', sprite_highlight('maja'))
    
    ### Isagani
    image isagani_C_normal = Transform("images/CROPPED_CHARACTERS/Isagani Natividad/CASUAL/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1616,2200),size=(450,720), fit="contain")
    image isagani C_normal = At('isagani_C_normal', sprite_highlight('isagani'))

    image isagani_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_S_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image isagani S_normal = At('isagani_S_normal', sprite_highlight('isagani'))

    image isagani_fire_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_fire_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image isagani fire_normal = At('isagani_fire_normal', sprite_highlight('isagani'))

    image isagani_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_cosplay_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image isagani cosplay_normal = At('isagani_cosplay_normal', sprite_highlight('isagani'))

    image isagani_xmas_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_xmas_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image isagani xmas_normal = At('isagani_xmas_normal', sprite_highlight('isagani'))
    
    ### Liang
    image liang_highlight = Transform("images/CROPPED_CHARACTERS/Liang Go/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1766,2400),size=(450,720), fit="contain")
    image liang = At('liang_highlight', sprite_highlight('liang'))

    image liang_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_S_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image liang S_normal= At('liang_S_normal', sprite_highlight('liang'))

    image liang_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_cosplay_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image liang cosplay_normal= At('liang_cosplay_normal', sprite_highlight('liang'))

    image liang_xmas_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_xmas_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image liang xmas_normal= At('liang_xmas_normal', sprite_highlight('liang'))

    ### White/ Joon-ho
    image white_highlight = Transform("images/CROPPED_CHARACTERS/Hwang Joon-ho/CASUAL/1. CASUAL - NORMAL FACE.webp",crop=(0,0,1660,2400),size=(425,720), fit="contain")
    image white = At('white_highlight', sprite_highlight('white'))

    image white_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_S_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image white S_normal= At('white_S_normal', sprite_highlight('white'))

    image white_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_cosplay_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image white cosplay_normal= At('white_cosplay_normal', sprite_highlight('white'))

    image white_xmas_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_xmas_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image white xmas_normal= At('white_xmas_normal', sprite_highlight('white'))

    ### Perla
    image perla_highlight = Transform("images/CROPPED_CHARACTERS/Perla/Perla Normal.webp",crop=(0,0,840,1057),size=(425,720), fit="contain")
    image perla = At('perla_highlight', sprite_highlight('perla'))

    image perla_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_S_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image perla S_normal = At('perla_S_normal', sprite_highlight('perla'))

    image perla_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_cosplay_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image perla cosplay_normal = At('perla_cosplay_normal', sprite_highlight('perla'))


    ### Keef
    image keef_highlight = Transform("images/CROPPED_CHARACTERS/Keef/Keef Normal.webp",crop=(0,0,818,1138),size=(425,720), fit="contain")
    image keef = At('keef_highlight', sprite_highlight('keef'))

    image keef_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_S_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef S_normal = At('keef_S_normal', sprite_highlight('keef'))

    image keef_S_shirtless = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_S_shirtless.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef S_shirtless = At('keef_S_shirtless', sprite_highlight('keef'))
    ### Keef polo outfit used in the Simbang Gabi sequence
    image keef_P_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_P_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef P_normal = At('keef_P_normal', sprite_highlight('keef'))
    image keef_P_smile = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_P_smile.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef P_smile = At('keef_P_smile', sprite_highlight('keef'))
    image keef_P_sad = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_P_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef P_sad = At('keef_P_sad', sprite_highlight('keef'))
    image keef_P_thinking = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_P_thinking.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef P_thinking = At('keef_P_thinking', sprite_highlight('keef'))
    image keef_P_surprised = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_P_surprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image keef P_surprised = At('keef_P_surprised', sprite_highlight('keef'))


    ### Noel
    image noel_highlight = Transform("images/CROPPED_CHARACTERS/Noel Bautista/Noel Normal.webp",crop=(0,0,758,1134),size=(425,720), fit="contain")
    image noel = At('noel_highlight', sprite_highlight('noel'))

    image noel_S_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_S_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image noel S_normal = At('noel_S_normal', sprite_highlight('noel'))

    image noel_cosplay_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_cosplay_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image noel cosplay_normal = At('noel_cosplay_normal', sprite_highlight('noel'))

    image noel_xmas = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_xmas.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image noel xmas = At('noel_xmas', sprite_highlight('noel'))

    ### Alon
    image alon_C_normal = Transform("images/CROPPED_CHARACTERS/Father Alon/father-by-ico normalface.webp",crop=(0,0,876,1300),size=(380,720), fit="contain")
    image alon C_normal = At('alon_C_normal', sprite_highlight('alon'))

    image alon_C_sad = Transform("images/CROPPED_CHARACTERS/Father Alon/father-by-ico sad face.webp",crop=(0,0,876,1300),size=(380,720), fit="contain")
    image alon C_sad = At('alon_C_sad', sprite_highlight('alon'))

    image alon_ST_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/alon_ST_normal.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
    image alon ST_normal = At('alon_ST_normal', sprite_highlight('alon'))

    image alon_SS_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/alon_SS_normal.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
    image alon SS_normal = At('alon_SS_normal', sprite_highlight('alon'))

    image alon_cosplay = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/alon_cosplay.webp", crop=(0,0,760,1440), size=(380,720), fit="contain")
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

    ### Amelia
    image amelia_regular = Transform(
        "images/CROPPED_CHARACTERS/Amelia/Amelia Regular Outfit.webp",
        crop=(625, 50, 750, 1300), size=(360, 720), fit="contain")
    image amelia regular = At('amelia_regular', sprite_highlight('amelia'))

    ## Facial expressions use the existing outfit framing and speaker highlighting.
    python:
        def _expression_sprite(base_image, filename, speaker):
            framed_sprite = renpy.get_registered_image(base_image)
            return At(framed_sprite("images/CROPPED_CHARACTERS/" + filename), sprite_highlight(speaker))

    image chace young_happy = _expression_sprite(
        "chace_young_normal",
        "OPENING SPRITES/Kid Chace/kid chace happy.webp",
        "chace")
    image chace young_talking = _expression_sprite(
        "chace_young_normal",
        "OPENING SPRITES/Kid Chace/kid chace talking.webp",
        "chace")
    image chace young_demure = _expression_sprite(
        "chace_young_normal",
        "OPENING SPRITES/Kid Chace/kid chace demure.webp",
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
    # These expression sets include canvas padding around the same base poses.
    image liang_S_expression = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_S_expression.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image liang S_laugh = At("liang_S_expression", sprite_highlight("liang"))
    image liang S_happy = _expression_sprite(
        "liang_S_expression",
        "Liang Go/Swimwear/1. BEACH WEAR - LIANG happy.webp",
        "liang")
    image liang S_shocked = _expression_sprite(
        "liang_S_expression",
        "Liang Go/Swimwear/1. BEACH WEAR - LIANG shocked.webp",
        "liang")

    image keef_C_expression = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_C_expression.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image liang S_angry = _expression_sprite(
        "liang_S_expression",
        "Liang Go/Swimwear/1. BEACH WEAR - LIANG angry.webp",
        "liang")

    image keef C_normal = At("keef_highlight", sprite_highlight("keef"))
    image keef C_smile = At("keef_C_expression", sprite_highlight("keef"))
    image keef C_surprised = _expression_sprite(
        "keef_C_expression",
        "Keef/Normal Outfit/Keef SUPRISED.webp",
        "keef")
    image keef C_sad = _expression_sprite(
        "keef_C_expression",
        "Keef/Normal Outfit/Keef Normal sad.webp",
        "keef")
    image keef C_thinking = _expression_sprite(
        "keef_C_expression",
        "Keef/Normal Outfit/Keef Normal thinking.webp",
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
    image chace xmas_smile = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/2. SANTA - SMILE.webp",
        "chace")
    image chace xmas_sad = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/4. SANTA - SAD.webp",
        "chace")
    image chace xmas_scared = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/11. SANTA - SCARED.webp",
        "chace")
    image maja xmas_sad = _expression_sprite(
        "maja_xmas_normal",
        "Maja Angeles/CHRISTMAS COSTUME/3. XMAS COSTUME - SAD.webp",
        "maja")
    image maja xmas_shy = _expression_sprite(
        "maja_xmas_normal",
        "Maja Angeles/CHRISTMAS COSTUME/7. XMAS COSTUME - SHY.webp",
        "maja")
    image isagani xmas_angry = _expression_sprite(
        "isagani_xmas_normal",
        "Isagani Natividad/CHRISTMAS COSTUME/5. DEER - ANGRY FACE.webp",
        "isagani")
    image white xmas_angry = _expression_sprite(
        "white_xmas_normal",
        "Hwang Joon-ho/CHRISTMAS/5. CHRISTMAS - ANGRY.webp",
        "white")
    image chace xmas_shocked = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/12. SANTA - SHOCKED.webp",
        "chace")
    image chace xmas_shy = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/10. SANTA - SHY.webp",
        "chace")
    image chace xmas_blush = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/8. SANTA - BLUSHING.webp",
        "chace")
    image chace xmas_angry = _expression_sprite(
        "chace_xmas_normal",
        "Chace Mcshane/SANTA/5. SANTA - ANGRY.webp",
        "chace")
    image maja xmas_annoyed = _expression_sprite(
        "maja_xmas_normal",
        "Maja Angeles/CHRISTMAS COSTUME/5. XMAS COSTUME - ANNOYED.webp",
        "maja")
    image maja xmas_blush = _expression_sprite(
        "maja_xmas_normal",
        "Maja Angeles/CHRISTMAS COSTUME/6. XMAS COSTUME - BLUSHING.webp",
        "maja")
    image isagani xmas_sad = _expression_sprite(
        "isagani_xmas_normal",
        "Isagani Natividad/CHRISTMAS COSTUME/3. DEER - SAD FACE.webp",
        "isagani")
    image isagani xmas_shy = _expression_sprite(
        "isagani_xmas_normal",
        "Isagani Natividad/CHRISTMAS COSTUME/8. DEER - SHY FACE.webp",
        "isagani")
    image liang_santa_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_santa_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image liang santa_normal = At("liang_santa_normal", sprite_highlight("liang"))
    image liang santa_angry = _expression_sprite(
        "liang_santa_normal",
        "Liang Go/Santa Liang/santa angry.webp",
        "liang")
    image liang santa_happy = _expression_sprite(
        "liang_santa_normal",
        "Liang Go/Santa Liang/santa happy.webp",
        "liang")
    image liang santa_laughing = _expression_sprite(
        "liang_santa_normal",
        "Liang Go/Santa Liang/santa laughing.webp",
        "liang")
    image liang santa_shocked = _expression_sprite(
        "liang_santa_normal",
        "Liang Go/Santa Liang/santa shocked.webp",
        "liang")
    image white xmas_sad = _expression_sprite(
        "white_xmas_normal",
        "Hwang Joon-ho/CHRISTMAS/3. CHRISTMAS - SAD.webp",
        "white")
    image chace cosplay_smile = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/2. CHUNG-HEE - SMILE FACE.webp",
        "chace")
    image chace cosplay_happy = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/3. CHUNG-HEE - HAPPY FACE.webp",
        "chace")
    image chace cosplay_sad = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/4. CHUNG-HEE - SAD FACE.webp",
        "chace")
    image chace cosplay_angry = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/5. CHUNG-HEE - ANGRY FACE.webp",
        "chace")
    image chace cosplay_happy2 = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/6. CHUNG-HEE - HAPPY FACE(2).webp",
        "chace")
    image chace cosplay_scared = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/9. CHUNG-HEE - SCARED FACE.webp",
        "chace")
    image perla_cosplay_expression = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_cosplay_expression.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image perla cosplay_annoyed = _expression_sprite(
        "perla_cosplay_expression",
        "Perla/Reflection Link/Perla Camilla Reflection Link annoyed.webp",
        "perla")
    image perla cosplay_happy = _expression_sprite(
        "perla_cosplay_expression",
        "Perla/Reflection Link/Perla Camilla Reflection Link happy.webp",
        "perla")
    image perla cosplay_rolled_eyes = _expression_sprite(
        "perla_cosplay_expression",
        "Perla/Reflection Link/Perla Camilla Reflection Link rolled eyes.webp",
        "perla")
    image perla cosplay_sad = _expression_sprite(
        "perla_cosplay_expression",
        "Perla/Reflection Link/Perla Camilla Reflection Link sad.webp",
        "perla")
    image perla cosplay_surprised = _expression_sprite(
        "perla_cosplay_expression",
        "Perla/Reflection Link/Perla Camilla Reflection Link supprised.webp",
        "perla")
    image liang C_normal = At("liang_highlight", sprite_highlight("liang"))
    image liang_C_pose2 = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_C_pose2.webp", crop=(0,0,900,1440), size=(450,720), fit="contain")
    image liang C_happy = At("liang_C_pose2", sprite_highlight("liang"))
    image liang C_shocked = _expression_sprite(
        "liang_C_pose2",
        "Liang Go/Normal/Pose 2/wacky regular suprised.webp",
        "liang")
    image white C_normal = At("white_highlight", sprite_highlight("white"))
    image perla C_normal = At("perla_highlight", sprite_highlight("perla"))
    image perla_C_pose2 = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_C_pose2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image perla C_smile = At("perla_C_pose2", sprite_highlight("perla"))
    image perla C_annoyed = _expression_sprite(
        "perla_C_pose2",
        "Perla/Normal Pose 2/Perla Normal new pose annoyed.webp",
        "perla")
    image perla C_happy = _expression_sprite(
        "perla_C_pose2",
        "Perla/Normal Pose 2/Perla Normal new pose happy.webp",
        "perla")
    image perla C_rolled_eyes = _expression_sprite(
        "perla_C_pose2",
        "Perla/Normal Pose 2/Perla Normal new pose rolled eyes.webp",
        "perla")
    image perla C_sad = _expression_sprite(
        "perla_C_pose2",
        "Perla/Normal Pose 2/Perla Normal new pose sad.webp",
        "perla")
    image perla C_surprised = _expression_sprite(
        "perla_C_pose2",
        "Perla/Normal Pose 2/Perla Normal new pose supprised.webp",
        "perla")
    image noel_festive_normal = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_festive_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image noel festive_normal = At("noel_festive_normal", sprite_highlight("noel"))
    image noel festive_sad = _expression_sprite(
        "noel_festive_normal",
        "Noel Bautista/xmas/Noel New outfit xmas sad.webp",
        "noel")
    image noel festive_surprised = _expression_sprite(
        "noel_festive_normal",
        "Noel Bautista/xmas/Noel New outfit xmas suprised.webp",
        "noel")
    image noel festive_talking = _expression_sprite(
        "noel_festive_normal",
        "Noel Bautista/xmas/Noel New outfit xmas talking.webp",
        "noel")
    image noel festive_thinking = _expression_sprite(
        "noel_festive_normal",
        "Noel Bautista/xmas/Noel New outfit xmas thinking.webp",
        "noel")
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
    image perla_S_expression = Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_S_expression.webp", crop=(0,0,850,1440), size=(425,720), fit="contain")
    image perla S_happy = At("perla_S_expression", sprite_highlight("perla"))
    image perla S_surprised = _expression_sprite(
        "perla_S_expression",
        "Perla/Swimsuit/Perla Normal Real supprised.webp",
        "perla")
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

    # Match the base sprite frames so the scene's anchors stay consistent across poses.
    image chace_CP3_shy = Composite(
        (380, 627),
        (1, 0), Transform(
            "images/CROPPED_CHARACTERS/Chace Mcshane/CASUAL/14. CASUAL(3) - SHY FACE.webp",
            crop=(0, 0, 1622, 2328), size=(436, 720), fit="contain"))
    image chace CP3_shy = At("chace_CP3_shy", sprite_highlight("chace"))
    python:
        def _chace_second_swim_pose(filename):
            return Composite(
                (380, 590),
                (5, 0), Transform(
                    "images/CROPPED_CHARACTERS/Chace Mcshane/SWIM WEAR/" + filename,
                    crop=(0, 0, 1524, 2399), size=(375, 720), fit="contain"))

    image chace_SP2_shy = _chace_second_swim_pose("8. SWIM WEAR(2) - SHY FACE.webp")
    image chace SP2_shy = At("chace_SP2_shy", sprite_highlight("chace"))
    image chace SP2_normal = At(
        _chace_second_swim_pose("1. SWIM WEAR(2) - NORMAL.webp"), sprite_highlight("chace"))
    image chace SP2_smile = At(
        _chace_second_swim_pose("2. SWIM WEAR(2) - SMILE.webp"), sprite_highlight("chace"))
    image chace SP2_happy = At(
        _chace_second_swim_pose("3. SWIM WEAR(2) - HAPPY.webp"), sprite_highlight("chace"))
    image chace SP2_blush = At(
        _chace_second_swim_pose("7. SWIM WEAR(2) - BLUSHING FACE.webp"), sprite_highlight("chace"))
    image chace SP2_shocked = At(
        _chace_second_swim_pose("10. SWIM WEAR(2) - SHOCKED FACE.webp"), sprite_highlight("chace"))
    image chace SP1_laugh = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/6. SWIM WEAR - HAPPY FACE(2).webp",
        "chace")
    image chace SP1_angry = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/5. SWIM WEAR - ANGRY FACE.webp",
        "chace")
    image chace SP1_shy = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/8. SWIM WEAR - SHY FACE.webp",
        "chace")
    image chace SP1_scared = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/9. SWIM WEAR - SCARED FACE.webp",
        "chace")
    image chace SP1_shocked = _expression_sprite(
        "chace_SP1_normal",
        "Chace Mcshane/SWIM WEAR/10. SWIM WEAR - SHOCKED FACE.webp",
        "chace")
    image maja S_smile = _expression_sprite(
        "maja_S_headband",
        "Maja Angeles/SWIM SUIT/2. SWIM SUIT - SMILE.webp",
        "maja")
    image maja S_sad = _expression_sprite(
        "maja_S_headband",
        "Maja Angeles/SWIM SUIT/3. SWIM SUIT - SAD.webp",
        "maja")
    image maja S_happy = _expression_sprite(
        "maja_S_headband",
        "Maja Angeles/SWIM SUIT/4. SWIM SUIT - HAPPY.webp",
        "maja")
    image maja S_annoyed = _expression_sprite(
        "maja_S_headband",
        "Maja Angeles/SWIM SUIT/5. SWIM SUIT - ANNOYED.webp",
        "maja")
    image maja S_blush = _expression_sprite(
        "maja_S_headband",
        "Maja Angeles/SWIM SUIT/6. SWIM SUIT - BLUSHING.webp",
        "maja")
    image maja S_shy = _expression_sprite(
        "maja_S_headband",
        "Maja Angeles/SWIM SUIT/7. SWIM SUIT - SHY.webp",
        "maja")

    image chace cosplay_blush = _expression_sprite(
        "chace_cosplay_normal",
        "Chace Mcshane/CHUNG-HEE COSPLAY/7. CHUNG-HEE - BLUSHING FACE.webp",
        "chace")
    python:
        def _isagani_stretch_pose(expression):
            filename = (
                "images/CROPPED_CHARACTERS/Isagani Natividad/CASUAL/Pose 3/"
                f"isagani new outfit base 1 {expression}.webp")
            return Composite(
                (450, 613),
                (-12, 0), Transform(
                    filename, crop=(1079, 191, 2316, 2200), size=(645, 720), fit="contain"))

    image isagani_C_stretch_smile = _isagani_stretch_pose("smile")
    image isagani C_stretch_smile = At("isagani_C_stretch_smile", sprite_highlight("isagani"))
    image isagani C_stretch_confused = At(_isagani_stretch_pose("confused"), sprite_highlight("isagani"))
    image isagani C_stretch_nonchalant = At(_isagani_stretch_pose("nonchalant"), sprite_highlight("isagani"))
    image isagani C_stretch_normal = At(_isagani_stretch_pose("normal"), sprite_highlight("isagani"))
    image isagani C_stretch_blush = At(_isagani_stretch_pose("blushing"), sprite_highlight("isagani"))
    image isagani C_stretch_sleeping = At(_isagani_stretch_pose("sleeping"), sprite_highlight("isagani"))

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
    # Magalhães, Rain in the Philippines (public domain). Cropped from the original photograph.
    # https://commons.wikimedia.org/wiki/File:Rain_in_the_Philippines.jpg
    image bg airport_storm_walk = im.Scale("images/BACKGROUNDS/Rainy Road - Bohol.webp", 1280, 720)
    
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
    image 46 = Transform(
        "images/NUMBERED_ILLUS/46.webp",
        crop=(2, 160, 3504, 1971), size=(1280, 720), fit="contain")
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
    image 57 = Transform(
        "images/NUMBERED_ILLUS/57.webp",
        crop=(2, 160, 3504, 1971), size=(1280, 720), fit="contain")
    image 58 = Transform("images/NUMBERED_ILLUS/58.webp", ysize=720, fit="contain")
    image 59 = Transform("images/NUMBERED_ILLUS/59.webp", ysize=720, fit="contain")
    image 60 = Transform(
        "images/NUMBERED_ILLUS/60.webp",
        crop=(2, 176, 3504, 1971), size=(1280, 720), fit="contain")
    image 61 = Transform(
        "images/NUMBERED_ILLUS/61.webp",
        crop=(2, 0, 3504, 1971), size=(1280, 720), fit="contain")
    image 62 = Transform(
        "images/NUMBERED_ILLUS/62.webp",
        crop=(2, 280, 3504, 1971), size=(1280, 720), fit="contain")
    image 63 = Transform(
        "images/NUMBERED_ILLUS/63.webp",
        crop=(2, 0, 3504, 1971), size=(1280, 720), fit="contain")
    image 64 = Transform(
        "images/NUMBERED_ILLUS/64.webp",
        crop=(2, 0, 3504, 1971), size=(1280, 720), fit="contain")
    image 65 = Transform(
        "images/NUMBERED_ILLUS/65.webp",
        crop=(2, 280, 3504, 1971), size=(1280, 720), fit="contain")

    image white_overlay="#fff"

    ## Crystal Cove montage
    image crystal_cove_montage swimming = Fixed(
        Solid("#000"),
        Transform("images/Untitled299_20261122104956.webp", ysize=720, fit="contain", align=(0.5, 0.5)),
    )
    image crystal_cove_montage wrestling = Fixed(
        Solid("#000"),
        Transform("images/Crystal Cove - Alon and Noel.webp", ysize=720, fit="contain", align=(0.5, 0.5)),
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


    # Newly imported variants from the SPRITES staging folder. Scene usage remains unchanged.

    image perla alternate_outfit_pose_1_new_outfit_shirt_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_1_new_outfit_shirt_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_1_new_outfit_shirt_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_1_new_outfit_shirt_happy.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_1_new_outfit_shirt_rolled_eyes = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_1_new_outfit_shirt_rolled_eyes.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_1_new_outfit_shirt_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_1_new_outfit_shirt_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_1_new_outfit_shirt_supprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_1_new_outfit_shirt_supprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_1_new_outfit_shirt = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_1_new_outfit_shirt.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_2_normal_new_pose_shirt_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_2_normal_new_pose_shirt_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_2_normal_new_pose_shirt_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_2_normal_new_pose_shirt_happy.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_2_normal_new_pose_shirt_rolled_eyes = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_2_normal_new_pose_shirt_rolled_eyes.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_2_normal_new_pose_shirt_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_2_normal_new_pose_shirt_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_2_normal_new_pose_shirt_supprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_2_normal_new_pose_shirt_supprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla alternate_outfit_pose_2_normal_new_pose_shirt = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_alternate_outfit_pose_2_normal_new_pose_shirt.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla dress_new_outfit_dress_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_dress_new_outfit_dress_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla dress_new_outfit_dress_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_dress_new_outfit_dress_happy.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla dress_new_outfit_dress_roll_eyes = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_dress_new_outfit_dress_roll_eyes.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla dress_new_outfit_dress_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_dress_new_outfit_dress_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla dress_new_outfit_dress_supprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_dress_new_outfit_dress_supprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla dress_new_outfit_dress = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_dress_new_outfit_dress.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla reflection_link_camilla_reflection_link_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_reflection_link_camilla_reflection_link_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla swimsuit_normal_real_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_swimsuit_normal_real_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla swimsuit_normal_real_rolled_eyes = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_swimsuit_normal_real_rolled_eyes.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla swimsuit_normal_real_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_swimsuit_normal_real_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image perla swimsuit_normal_real = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/perla_swimsuit_normal_real.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("perla"))
    image noel alternate_outfit_new_outfit_jeans_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_alternate_outfit_new_outfit_jeans_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel alternate_outfit_new_outfit_jeans_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_alternate_outfit_new_outfit_jeans_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel alternate_outfit_new_outfit_jeans_talking = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_alternate_outfit_new_outfit_jeans_talking.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel alternate_outfit_new_outfit_jeans_thinking = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_alternate_outfit_new_outfit_jeans_thinking.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel alternate_outfit_new_outfit_jeans = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_alternate_outfit_new_outfit_jeans.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel sauna_new_outfit_sauna_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_sauna_new_outfit_sauna_sad.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel sauna_new_outfit_sauna_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_sauna_new_outfit_sauna_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel sauna_new_outfit_sauna_talking = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_sauna_new_outfit_sauna_talking.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel sauna_new_outfit_sauna_thinking = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_sauna_new_outfit_sauna_thinking.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image noel sauna_new_outfit_sauna = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/noel_sauna_new_outfit_sauna.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("noel"))
    image maja alternate_outfit_dress_confused_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_alternate_outfit_dress_confused_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja alternate_outfit_dress_happy_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_alternate_outfit_dress_happy_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja alternate_outfit_dress_normal_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_alternate_outfit_dress_normal_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja alternate_outfit_dress_sad_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_alternate_outfit_dress_sad_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja alternate_outfit_dress_smile_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_alternate_outfit_dress_smile_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja carinosa_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_carinosa_confused.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja carinosa_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_carinosa_happy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja carinosa_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_carinosa_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja carinosa_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_carinosa_sad.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja carinosa_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_carinosa_smile.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja choir_outfit_quire_confused_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_choir_outfit_quire_confused_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja choir_outfit_quire_happy_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_choir_outfit_quire_happy_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja choir_outfit_quire_normal_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_choir_outfit_quire_normal_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja choir_outfit_quire_sad_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_choir_outfit_quire_sad_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja choir_outfit_quire_smile_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_choir_outfit_quire_smile_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja elias_cosplay_elisha_costume = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_elias_cosplay_elisha_costume.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja pink_dress_confused_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_pink_dress_confused_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja pink_dress_happy_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_pink_dress_happy_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja pink_dress_normal_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_pink_dress_normal_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja pink_dress_sad_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_pink_dress_sad_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja pink_dress_smile_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_pink_dress_smile_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_1_xmas_costume_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_1_xmas_costume_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_2_xmas_costume_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_2_xmas_costume_smile.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_3_xmas_costume_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_3_xmas_costume_sad.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_4_xmas_costume_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_4_xmas_costume_happy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_5_xmas_costume_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_5_xmas_costume_annoyed.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_6_xmas_costume_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_6_xmas_costume_blushing.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_alternate_7_xmas_costume_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_alternate_7_xmas_costume_shy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_dress_xmas_v2_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_dress_xmas_v2_confused.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_dress_xmas_v2_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_dress_xmas_v2_happy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_dress_xmas_v2_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_dress_xmas_v2_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_dress_xmas_v2_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_dress_xmas_v2_sad.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja christmas_costume_dress_xmas_v2_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_christmas_costume_dress_xmas_v2_smile.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_casual_normal_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_casual_normal_face.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_2_casual_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_2_casual_smile.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_3_casual_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_3_casual_sad.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_4_casual_happyy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_4_casual_happyy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_5_casual_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_5_casual_annoyed.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_6_casual_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_6_casual_blushing.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_1_7_casual_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_1_7_casual_shy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_2_casual_new_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_2_casual_new_confused.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_2_casual_new_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_2_casual_new_happy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_2_casual_new_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_2_casual_new_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_2_casual_new_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_2_casual_new_sad.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_pose_2_casual_new_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_pose_2_casual_new_smile.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_teddy_with_teddy_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_teddy_with_teddy_confused.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_teddy_with_teddy_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_teddy_with_teddy_happy.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_teddy_with_teddy_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_teddy_with_teddy_normal.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_teddy_with_teddy_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_teddy_with_teddy_sad.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image maja casual_teddy_with_teddy_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/maja_casual_teddy_with_teddy_smile.webp", crop=(0,0,740,1440), size=(370,720), fit="contain"), sprite_highlight("maja"))
    image liang new_year_costume_accessories_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_new_year_costume_accessories_angry.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang new_year_costume_accessories_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_new_year_costume_accessories_happy.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang new_year_costume_accessories_laughing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_new_year_costume_accessories_laughing.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang new_year_costume_accessories_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_new_year_costume_accessories_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang new_year_costume_accessories_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_new_year_costume_accessories_shocked.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang sauna_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_sauna_angry.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang sauna_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_sauna_happy.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang sauna_laughing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_sauna_laughing.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang sauna_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_sauna_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang sauna_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_sauna_shocked.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang swimwear_1_beach_wear = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_swimwear_1_beach_wear.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang normal_pose_1_polo_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_normal_pose_1_polo_angry.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang normal_pose_1_polo_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_normal_pose_1_polo_happy.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang normal_pose_1_polo_laughing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_normal_pose_1_polo_laughing.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang normal_pose_1_polo_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_normal_pose_1_polo_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang normal_pose_1_polo_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_normal_pose_1_polo_shocked.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_1_shirt_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_1_shirt_angry.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_1_shirt_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_1_shirt_happy.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_1_shirt_laughing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_1_shirt_laughing.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_1_shirt_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_1_shirt_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_1_shirt_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_1_shirt_shocked.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_2_wacky_boracay_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_2_wacky_boracay_happy.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image liang alternate_pose_2_wacky_boracay_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/liang_alternate_pose_2_wacky_boracay_suprised.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("liang"))
    image keef barong_by_ico_barong = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_barong_by_ico_barong.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("keef"))
    image keef normal_outfit_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/keef_normal_outfit_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("keef"))
    image isagani alternate_2_new_outfit_new_shirt_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_2_new_outfit_new_shirt_blush.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_2_new_outfit_new_shirt_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_2_new_outfit_new_shirt_confused.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_2_new_outfit_new_shirt_nonchalant = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_2_new_outfit_new_shirt_nonchalant.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_2_new_outfit_new_shirt_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_2_new_outfit_new_shirt_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_2_new_outfit_new_shirt_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_2_new_outfit_new_shirt_sleeping.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_2_new_outfit_new_shirt_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_2_new_outfit_new_shirt_smile.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani carinosa_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_carinosa_blush.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani carinosa_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_carinosa_confused.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani carinosa_nonchalant = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_carinosa_nonchalant.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani carinosa_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_carinosa_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani carinosa_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_carinosa_sleeping.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani carinosa_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_carinosa_smile.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani sauna_new_outfit_towel_base_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_sauna_new_outfit_towel_base_blush.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani sauna_new_outfit_towel_base_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_sauna_new_outfit_towel_base_confused.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani sauna_new_outfit_towel_base_nonchalant = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_sauna_new_outfit_towel_base_nonchalant.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani sauna_new_outfit_towel_base_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_sauna_new_outfit_towel_base_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani sauna_new_outfit_towel_base_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_sauna_new_outfit_towel_base_sleeping.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani sauna_new_outfit_towel_base_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_sauna_new_outfit_towel_base_smile.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_casual_normal_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_casual_normal_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_2_casual_smile_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_2_casual_smile_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_3_casual_sad_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_3_casual_sad_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_4_casual_happy_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_4_casual_happy_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_5_casual_angry_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_5_casual_angry_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_6_casual_blushing_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_6_casual_blushing_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_7_casual_sleeping_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_7_casual_sleeping_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_1_8_casual_shy_face = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_1_8_casual_shy_face.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_2_new_outfit_base_2_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_2_new_outfit_base_2_blush.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_2_new_outfit_base_2_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_2_new_outfit_base_2_confused.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_2_new_outfit_base_2_nonchalant = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_2_new_outfit_base_2_nonchalant.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_2_new_outfit_base_2_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_2_new_outfit_base_2_sleeping.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_2_new_outfit_base_2_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_2_new_outfit_base_2_smile.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani casual_pose_2_new_outfit_base_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_casual_pose_2_new_outfit_base_2.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_1_polo_1_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_1_polo_1_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_2_polo_2_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_2_polo_2_blush.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_2_polo_2_confused = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_2_polo_2_confused.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_2_polo_2_nonchalant = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_2_polo_2_nonchalant.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_2_polo_2_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_2_polo_2_normal.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_2_polo_2_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_2_polo_2_sleeping.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image isagani alternate_costume_pose_2_polo_2_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/isagani_alternate_costume_pose_2_polo_2_smile.webp", crop=(0,0,900,1440), size=(450,720), fit="contain"), sprite_highlight("isagani"))
    image white carinosa_new_outfit_carinosa_v2_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_carinosa_new_outfit_carinosa_v2_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white carinosa_new_outfit_carinosa_v2_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_carinosa_new_outfit_carinosa_v2_blush.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white carinosa_new_outfit_carinosa_v2_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_carinosa_new_outfit_carinosa_v2_smile.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white carinosa_new_outfit_carinosa_v2_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_carinosa_new_outfit_carinosa_v2_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white carinosa_new_outfit_carinosa_v2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_carinosa_new_outfit_carinosa_v2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white sauna_joonho_sauna_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_sauna_joonho_sauna_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white sauna_joonho_sauna_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_sauna_joonho_sauna_blush.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white sauna_joonho_sauna_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_sauna_joonho_sauna_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white sauna_joonho_sauna_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_sauna_joonho_sauna_smile.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white sauna_joonho_sauna_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_sauna_joonho_sauna_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white ukay_new_outfit_shirt_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_ukay_new_outfit_shirt_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white ukay_new_outfit_shirt_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_ukay_new_outfit_shirt_blush.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white ukay_new_outfit_shirt_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_ukay_new_outfit_shirt_smile.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white ukay_new_outfit_shirt_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_ukay_new_outfit_shirt_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white ukay_new_outfit_shirt = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_ukay_new_outfit_shirt.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white casual_pose_2_new_pose_casual_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_casual_pose_2_new_pose_casual_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white casual_pose_2_new_pose_casual_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_casual_pose_2_new_pose_casual_blush.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white casual_pose_2_new_pose_casual_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_casual_pose_2_new_pose_casual_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white casual_pose_2_new_pose_casual_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_casual_pose_2_new_pose_casual_smile.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white casual_pose_2_new_pose_casual_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_casual_pose_2_new_pose_casual_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_1_sando_annoyed_v2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_1_sando_annoyed_v2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_1_sando_blush_v2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_1_sando_blush_v2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_1_sando_normal_v2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_1_sando_normal_v2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_1_sando_smile_v2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_1_sando_smile_v2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_1_sando_surprised_v2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_1_sando_surprised_v2.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_2_sando_newpose_annoyed = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_2_sando_newpose_annoyed.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_2_sando_newpose_blush = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_2_sando_newpose_blush.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_2_sando_newpose_normal = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_2_sando_newpose_normal.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_2_sando_newpose_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_2_sando_newpose_smile.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image white alternate_pose_2_sando_newpose_suprised = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/white_alternate_pose_2_sando_newpose_suprised.webp", crop=(0,0,850,1440), size=(425,720), fit="contain"), sprite_highlight("white"))
    image chace carinosa_new_outfit_carinosa_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_carinosa_new_outfit_carinosa_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace carinosa_new_outfit_carinosa_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_carinosa_new_outfit_carinosa_happy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace carinosa_new_outfit_carinosa_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_carinosa_new_outfit_carinosa_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace carinosa_new_outfit_carinosa_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_carinosa_new_outfit_carinosa_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace carinosa_new_outfit_carinosa_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_carinosa_new_outfit_carinosa_smile.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_angry.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_happy_grinning_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_happy_grinning_2.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_happy_grinning = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_happy_grinning.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_happy_smiling = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_happy_smiling.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_neutral = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_neutral.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_pouting = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_pouting.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_scared = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_scared.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_shy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace santa_pose_1_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_santa_pose_1_sleeping.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace sauna_new_outfit_towel_v2_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_sauna_new_outfit_towel_v2_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace sauna_new_outfit_towel_v2_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_sauna_new_outfit_towel_v2_happy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace sauna_new_outfit_towel_v2_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_sauna_new_outfit_towel_v2_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace sauna_new_outfit_towel_v2_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_sauna_new_outfit_towel_v2_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace sauna_new_outfit_towel_v2_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_sauna_new_outfit_towel_v2_smile.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace storm_new_outfit_casual_1_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_storm_new_outfit_casual_1_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace storm_new_outfit_casual_1_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_storm_new_outfit_casual_1_happy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace storm_new_outfit_casual_1_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_storm_new_outfit_casual_1_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace storm_new_outfit_casual_1_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_storm_new_outfit_casual_1_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace storm_new_outfit_casual_1_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_storm_new_outfit_casual_1_smile.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_angry.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_happy_grinning_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_happy_grinning_2.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_happy_grinning = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_happy_grinning.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_happy_smiling = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_happy_smiling.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_neutral = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_neutral.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_scared = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_scared.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_1_pose_1_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_1_pose_1_shy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_angry.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_happy_grinning_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_happy_grinning_2.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_happy_grinning = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_happy_grinning.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_happy_smiling = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_happy_smiling.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_neutral = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_neutral.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_scared = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_scared.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace swim_wear_pose_2_pose_2_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_swim_wear_pose_2_pose_2_shy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_happy_grinning = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_happy_grinning.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_angry.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_happy_grinning_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_happy_grinning_2.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_happy_smiling = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_happy_smiling.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_neutral = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_neutral.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_pouting = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_pouting.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_scared = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_scared.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_shy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_1_pose_1_sleepy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_1_pose_1_sleepy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_happy_grinning = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_happy_grinning.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_angry = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_angry.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_happy_grinning_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_happy_grinning_2.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_happy_smiling = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_happy_smiling.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_neutral = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_neutral.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_pouting = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_pouting.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_scared = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_scared.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_shy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_2_pose_2_sleeping = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_2_pose_2_sleeping.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_3_pose_3_happy_grinning = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_3_pose_3_happy_grinning.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_3_pose_3_happy_grinning_2 = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_3_pose_3_happy_grinning_2.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace main_outfit_pose_3_pose_3_shy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_main_outfit_pose_3_pose_3_shy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_1_new_outfit_long_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_1_new_outfit_long_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_1_new_outfit_long_sleeve_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_1_new_outfit_long_sleeve_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_1_new_outfit_long_sleeve_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_1_new_outfit_long_sleeve_happy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_1_new_outfit_long_sleeve_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_1_new_outfit_long_sleeve_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_1_new_outfit_long_sleeve_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_1_new_outfit_long_sleeve_smile.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_blushing.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_happy = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_happy.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_sad = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_sad.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_shocked = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_shocked.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
    image chace alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile = At(Transform("images/CROPPED_CHARACTERS/ALIGNED_ALT_SPRITES/chace_alternate_outfit_pose_2_new_outfit_long_sleeve_hand_to_head_smile.webp", crop=(0,0,760,1440), size=(380,720), fit="contain"), sprite_highlight("chace"))
