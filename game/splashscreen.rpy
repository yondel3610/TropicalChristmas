image temerstudio_logo = Transform("gui/temerstudio-logo.webp", ysize=648, fit="contain")

label splashscreen:
    scene expression Solid("#feffff")
    pause 1.0

    show temerstudio_logo at truecenter with Dissolve(1.0)
    pause 1.5

    return
