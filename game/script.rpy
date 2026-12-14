# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define S = Character(" ", what_color = "#d9f1fa", what_font = "fonts/ShadowsIntoLight-Regular.ttf", what_size = 55, what_ypos = -1.9)
define B = Character("Boss", color = "#b88052", what_font = "Elronmonospace.ttf", who_font = "NimbusRomNo9L-Reg.otf", who_xpos = 557, who_ypos = -460, what_xpos = 1100, what_ypos = -600)
define Siri = Character("Siri")
define tb = Character(" ", color = "#b88052", what_font = "Elronmonospace.ttf", who_xpos = 557, who_ypos = -460, what_xpos = 1100, what_ypos = -600)

image GunHand:
    "GunShot1Trans.png"
    0.3
    "GunShot2TransScuffed.png"
    0.5
    repeat
image BlankHands:
    "Hands2Trans.png"
    0.4
    "HandsTrans.png"
    0.8
    repeat
image ThumbsUpMoving:
    "thumbsupsingle2.png"
    0.5
    "thumbsupsingle.png"
    0.9
    repeat
image IntoThumbs:
    "hands2trans.png"
    0.4
    "handstrans"
    0.1
    "thumbsupsingle.png"
    0.7
    repeat
# The game starts here.

label start:

    jump conference

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    stop music
    scene scene1background with fade

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    show textbackground behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "I could tell \nfrom your app, \nyou’re a rough \nand tumble kind \nof gal."
    hide chillsmile
    show yougotit:
        xalign 0.5
        yalign 0.435
    B "I’m a no - \nnonsense kind \nof guy, so I \ndo all the \ninterviews \nmyself"
    hide textbackground
    S "Yeah! I can tell you’re a straight shooter."
    show exclamation with easeinbottom:
        xalign 0.7
        yalign 0.7
        zoom 1.8
    S "Shoot me in the head why dontcha!"
    hide exclamation with moveoutbottom
    S "Heh…"
    hide yougotit
    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    show textbackground behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "So, tell me \nabout how you’d \nfurther our \nAztech cause \nand how you \nfit into the \nAztech \nmentality."
    hide textbackground
    S "Yeah so I was just really struck by how streamlined the workflow seemed here."

    show exclamation with easeinright:
        xalign 0.7
        yalign 0.7
        zoom 1.6
    S "I was reading the application and I just thought that I would really fit!"
    hide exclamation with easeoutbottom
    hide chillsmile
    show yougotit:
        xalign 0.5
        yalign 0.435
    show textbackground:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "Tell me what \nyou LOVE about \nthe Aztech \nmentality,\ngo ahead. \nDon’t be shy." with vpunch
    hide textbackground

    show BlankHands with easeinbottom:
        xalign 0.5
        yalign 0.6
        zoom 1.6
    S "Oh wow…"
    S "I really just thought it was…"
    hide BlankHands
    show thumbsupdouble:
        xalign 0.43
        zoom 1.6
    S "Really cool!"
    hide thumbsupdouble
    show ThumbsUpMoving:
        xalign 0.5
        zoom 1.6
    S "And a lot more workflow I mean like um…"
    show textbackground behind ThumbsUpMoving:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "Yeah, yeah!" with hpunch
    hide ThumbsUpMoving with easeoutbottom
    hide yougotit
    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    B "This is great \nstuff."
    # MAYBE WIPE SWEAT HERE
    # ADD SOUND EFFECTs HERE:
    B "Hey siri. \nIntegrate this \nplease."
    Siri "I'm sorry, I didn't quite get that."
    hide chillsmile
    show yougotit:
        xalign 0.5
        yalign 0.435
    B "Haha, you can \ntell she wasn’t \ndesigned by \nour Aztech \nArchitectsTM"
    hide yougotit
    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    B "But maybe you \ncan be?"
    B "I hope I don’t \ncome off as \ntoo forward \nhere, but I \ncan tell \nyou’re Aztech \nmaterial."
    B "You know, back \nduring the \nAztec empire..."
    hide textbackground
    show ceramiccolor behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "{color=#e1ddd1}They used \nceramic...{/color}"
    show ceramic with moveintop:
        xalign 0.25
        yalign 0.65
        zoom 0.1
    show ceramic with vpunch:
        xalign 0.25
        yalign 0.65
        zoom 0.1
    hide ceramiccolor
    show jadecolor behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "jade..."
    show jade with moveintop:
        xalign 0.8
        yalign 0.67
        zoom 0.25
    show jade with vpunch:
        xalign 0.8
        yalign 0.67
        zoom 0.25
    hide jadecolor
    show obsidiancolor behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "{color=#71627a}and obsidian...{/color}"
    show obsidian with moveintop:
        xalign 0.5
        yalign 0.64
        zoom 0.3
    show obsidian with vpunch:
        xalign 0.5
        yalign 0.64
        zoom 0.3
    hide obsidiancolor
    show textbackground behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    B "To mold their \ninfrastructure."
    show obsidian:
        xalign 0.5
        yalign 0.55
    show jade:
        xalign 0.5
        yalign 0.55
    show ceramic:
        xalign 0.5
        yalign 0.55
    with move
    show pyramidofsun with vpunch:
        xalign 0.33
        yalign 0.6
        zoom 0.9
    show chillsmile with move:
        xalign 0.55
        yalign 0.3
    show BlankHands with easeinbottom:
        xalign 0.5
        yalign 0.6
        zoom 1.6
    S "(That’s… not…)"
    show chillsmile with move:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    hide pyramidofsun
    hide BlankHands 
    hide obsidian 
    hide jade 
    hide ceramic
    with wipeleft
    B "And in that \nsense, welcome \nto our empire. \nWe are GLAD to \nhave you. I’m \nglad to have \nyou. You’re \nglad to be \nhad, and glad \nto be here."
    show IntoThumbs with easeinbottom:
        zoom 1.6
        xalign .5
    S "Wow… cool, thank you!"
    hide IntoThumbs with easeoutbottom
    hide chillsmile
    show yougotit:
        xalign 0.5
        yalign 0.435
    B "Woah! We \nbreezed through \nthat, talk \nabout seamless \nintegration, \nthat’s how I \nknow you’re \ngonna do jus’ \nfine round here \npartner."
    show cowboyhat with easeintop:
        xalign 0.504
        yalign 0.345
        zoom 0.2
    show cowboyhatcopy with easeintop:
        xalign 0.67
        yalign 0.1
        zoom 0.2
    B "YEEE HAW! \nWelcome to the \nrodeo. Saddle \nup, an’ come \nround the \nstable! You’re \ngetting on to \nriiide."
    hide yougotit
    hide cowboyhat
    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    show cowboyhat:
        xalign 0.494
        yalign 0.34
        zoom 0.25
        xzoom -1.0
    B "Oh and, by the \nway, this’ my \ncowboy mode."
    show thumbsupdouble with easeinbottom:
        zoom 1.6
        xalign .45
    S "Oh! Nice!"
    hide thumbsupdouble with easeoutbottom
    # maybe spit sfx
    hide chillsmile
    hide cowboyhat
    show yougotit:
        xalign 0.5
        yalign 0.435
    show cowboyhat:
        xalign 0.504
        yalign 0.345
        zoom 0.2
    B "You bes’ not \ntake any notes \nduring my \ncowboy mode, \nless’ I GUN ya \ndown like a \nturkey on \nthanksgivin’, \nptui!"
    show GunHand with easeinbottom:
        xalign 0.66
        yalign 0.75
        zoom 1.6
    S "Haha, yeah… \n partner..!"
    hide GunHand
    show exclamation with moveinright:
        xalign 0.7
        yalign 0.7
        zoom 1.6
    S "I’d jus’ HATE to be linin’ up for dinner!"
    hide exclamation with easeoutbottom
    hide cowboyhat with easeouttop
    hide cowboyhatcopy with easeouttop
    hide yougotit
    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    B "Ok, that’s \nenough \nhorseplay for \nnow. Just a \nlittle joke. \nI like to play \naround the \noffice."
    show thumbsupdouble with easeinbottom:
        zoom 1.6
        xalign .45
    S "Sounds like fun!"
    hide thumbsupdouble with easeoutbottom
    B "Wonderful, it’s \ntime for you to \nget a little \ntaste of \nAztech; It’s \ntime for our \nweekly Aztech \n‘Addressing The \nNation’ press \nconference."
    S "(The nation..?)"
    show exclamation with easeinbottom:
        xalign 0.7
        yalign 0.7
        zoom 1.6
    S "That’s so exciting! I was actually able to go to one last week!"
    hide exclamation with easeoutbottom
    B "(Hmm... don’t \nremember seeing \nher there...)"
    scene bossaudiencedrawing with fade:
        zoom 1.4
    scene scene1background with fade
    show textbackground behind chillsmile:
        xalign 0.686
        yalign 0.235
        zoom 0.23
    show yougotit:
        xalign 0.5
        yalign 0.435
    B "That’s great. \nAztech is \nstronger with \nyou before I \neven knew it!"
    hide yougotit
    show chillsmile:
        xalign 0.52
        yalign 0.37
        zoom 0.76
    B "Aztech becomes \nstronger \neveryday."
    B "Let’s get to \nthat press \nconference."
    show BlankHands with easeinbottom:
        xalign 0.5
        yalign 0.6
        zoom 1.6
    S "Oh… now?!"
    hide chillsmile with fade
    tb "Let’s get to \nthat press \nconference."
    scene black with fade
    S ".. alright."


    # These display lines of dialogue.

    # This ends the game.

    jump conference

    return
