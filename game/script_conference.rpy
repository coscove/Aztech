image bg_walk_in = "images/backgrounds/conference/walk in.jpg"
image bg_look_down = "images/backgrounds/conference/walk in look down.jpg"
image bg_side_projector = "images/backgrounds/conference/projector in slide.png"
image bg_side_projector_podium = "images/backgrounds/conference/projector in podium.png"

image boss_ready = "images/characters/ready.png"

define B2 = Character(
    "Boss", 
    window_background = Solid("#00000077"),
    color = "#b88052", 
    what_font = "Elronmonospace.ttf", 
    who_font = "NimbusRomNo9L-Reg.otf"
)

label conference:

    scene bg_walk_in with fade
    pause 3.0

    camera:
        subpixel True
        align (0.5, 0.5) # x and y
        zoom 1.5

    scene bg_side_projector
    show bg_side_projector_podium
    show boss_ready behind bg_side_projector_podium: # this is from some action editor plugin i installed, do shift+p in a scene to see, let's you move stuff around like photoshop
        subpixel True pos (0.69, 0.29) anchor (0.75, 16) matrixtransform ScaleMatrix(0.3, 0.3, 1.0) matrixcolor InvertMatrix(0.0)*ContrastMatrix(1.0)*SaturationMatrix(1.0)*BrightnessMatrix(-0.0)*HueMatrix(0.0) xpan 342.0
    with fade 

    B2 "Well, if this isn't a fine howdy-you-do."
    B2 "I've got all of you in one place."
    B2 "This, this is great."
    B2 "This is GREAT STUFF."
    B2 "Are you all ready?"
    B2 "Witness."

    B2 "I want you all to close your eyes."

    scene black with fade # TODO: could be eye blink transition if it exists or make a small shader lol

    B2 "Now, take a sip out of the revenue stream." # TODO: mabe like sparkle sound effect with a quiet calming sound of waterfall
    B2 "Do not fear.{p}I will not anger, for you are part of it.{p}And now, it shall be part of you too."