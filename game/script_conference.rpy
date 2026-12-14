image bg_walk_in = "images/backgrounds/conference/walk in.jpg"
image bg_look_down = "images/backgrounds/conference/walk in look down.jpg"
image bg_side_projector = "images/backgrounds/conference/projector in slide.png"
image bg_side_projector_podium = "images/backgrounds/conference/projector in podium.png"
image bg_look_to_left = "images/backgrounds/conference/side look.png"

image boss_ready = "images/characters/ready.png"

define B2 = Character(
    "Boss", 
    window_background = Solid("#000000aa"),
    color = "#b88052", 
    what_font = "Elronmonospace.ttf", 
    who_font = "NimbusRomNo9L-Reg.otf"
)

# clapping could be sparse since ppl dont like him that much or mabe they dont laugh and stuff
# instead of slowly zooming in we coult cut to audience for a line, then cut back and it's zoomed in
label conference:
    
    stop music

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
    B2 "It feels like just yesterday I was writing workflows on an old scroll I rented out from a convenience store."
    # audience laughter because they find it endearing down to earth
    B2 "And now... well just look at us!" with vpunch
    # cheering clapping
    B2 "Today I integrated someone."
    B2 "I want everyone to give a warm welcome to our new solutions engineer, Susie Granger!"
    # cheering clapping
    B2 "She was a real heavy hitter in the interview room, so I knew we had to bring her on right away."

    camera:
        subpixel True
        ease 9.0 zoom 3.12 align (0.7, 0.65) 

    B2 "Susie, what we do here at my company, Aztech, is completely unlike the drivel that the modern man would have you believe is 'cutting-edge'."
    B2 "We're scrappy.  We don't wait for something to happen, we MAKE it happen.  We say what we do and do what we say."
    B2 "We integrated the past into our system to allow us to stand tall, past the dark that blankets our world."
    B2 "I will continue to build our tower.  Brick by brick.  Horse by carriage."

    B2 "Enough business."
    B2 "I want everyone in this room to close their eyes."

    scene black with fade # TODO: could be eye blink transition if it exists or make a small shader lol

    B2 "And take a sip out of the revenue stream." # TODO: mabe like sparkle sound effect with a quiet calming sound of waterfall
    B2 "Don't worry!{p}I will not anger, for all in this room are within it.{p}And now, it shall be within you too."

    scene bg_side_projector
    show bg_side_projector_podium
    show boss_ready behind bg_side_projector_podium: # this is from some action editor plugin i installed, do shift+p in a scene to see, let's you move stuff around like photoshop
        subpixel True pos (0.69, 0.29) anchor (0.75, 16) matrixtransform ScaleMatrix(0.3, 0.3, 1.0) matrixcolor InvertMatrix(0.0)*ContrastMatrix(1.0)*SaturationMatrix(1.0)*BrightnessMatrix(-0.0)*HueMatrix(0.0) xpan 342.0
    with fade 
    camera:
        subpixel True
        zoom 3.12 align (0.7, 0.65) 

    B2 "\"Even jades fracture, even gold ruptures, even quetzal plumes tear: Not forever on earth, only a brief time here!\""
    B2 "My friend King Nezahualcoyotl, the man who spoke this pearl, I believe, would've been happy to see us all gathered here."

    B2 "Thank you everyone."
    # cheering clapping

    scene bg_look_to_left
    camera
    with fade