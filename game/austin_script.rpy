init python:
    import functools
    import collections

    def austin_img(filename, fallback):
        path = "images/" + filename
        if renpy.loadable(path):
            return path
        return fallback

    def austin_audio(channel, filename, **kwargs):
        path = "audio/" + filename
        if renpy.loadable(path):
            renpy.music.play(path, channel=channel, **kwargs)

    austin_focus_state = collections.OrderedDict()

    def austin_focus(tag, trans, st, at):
        speaker = renpy.get_say_image_tag()
        target = 1.0 if speaker is None or speaker == tag else 0.55
        level, last = austin_focus_state.get(tag, (target, st))
        dt = st - last
        if dt < 0 or dt > 0.5:
            dt = 0
        step = dt * 2.0
        if level < target:
            level = min(target, level + step)
        else:
            level = max(target, level - step)
        austin_focus_state[tag] = (level, st)
        trans.matrixcolor = TintMatrix(Color(rgb=(level, level, level)))
        return 0


define austin_sam   = Character("Sam",   image="austin_sam", color="#ffffff")
define austin_rowan = Character("Rowan", image="austin_rowan", color="#ffffff")
define austin_todo  = Character("Todo",  image="austin_todo", color="#ffffff")
define austin_mayor = Character("Mayor Final(2)", image="austin_mayor", color="#ffffff")


transform austin_left:
    xcenter 0.17
    yalign 1.0

transform austin_right:
    xcenter 0.83
    yalign 1.0

transform austin_mid:
    xcenter 0.5
    yalign 1.0

transform austin_mid_right:
    xcenter 0.64
    yalign 1.0

transform austin_focus_sam:
    function functools.partial(austin_focus, "austin_sam")

transform austin_focus_rowan:
    function functools.partial(austin_focus, "austin_rowan")

transform austin_focus_todo:
    function functools.partial(austin_focus, "austin_todo")

transform austin_focus_mayor:
    function functools.partial(austin_focus, "austin_mayor")


image austin_bg car = austin_img("austin_bg_car.png", Solid("#2b2b3a"))

image austin_bg portal = austin_img("austin_bg_portal.png", Solid("#5b2a86"))

image austin_bg arrive = austin_img("austin_bg_arrive.png", Solid("#f5f2e8"))

image austin_bg dimension = austin_img("austin_bg_dimension.png", Solid("#f5f2e8"))

image austin_bg end = austin_img("austin_bg_end.png", Solid("#c9713a"))

image austin_sam happy = "images/austin_sam_happy.png"
image austin_sam sad   = "images/austin_sam_sad.png"
image austin_sam angry = "images/austin_sam_angry.png"

image austin_rowan happy = "images/austin_rowan_happy.png"
image austin_rowan sad   = "images/austin_rowan_sad.png"
image austin_rowan angry = "images/austin_rowan_angry.png"

image austin_todo neutral = "images/austin_todo_sad_wave.png"
image austin_todo think   = "images/austin_todo_sad_think.png"
image austin_todo smile   = "images/austin_todo_smile_wave.png"
image austin_todo happy   = "images/austin_todo_happy_wave.png"
image austin_mayor smile  = "images/austin_mayor.png"


default austin_choice = ""


label austin_start:

    scene austin_bg car
    with fade

    $ austin_audio("music", "austin_music_car.mp3", fadein=1.0)

    show austin_sam happy at austin_left, austin_focus_sam
    show austin_rowan sad at austin_right, austin_focus_rowan

    "They've been driving forever... Sam's steering with one knee. Rowan's been working on the same postcard for hours."

    $ austin_audio("sound", "austin_sfx_pencil.mp3")

    show austin_rowan happy

    austin_rowan "Okay. This is the one. Draft... well whatever, I've lost count."

    austin_sam "It says 'Dear Mom.' So... that's progress at least?"

    show austin_rowan angry

    austin_rowan "It has to sound right. None of them have sounded right."

    austin_sam "So what comes after 'Dear Mom'?"

    show austin_rowan sad

    austin_rowan "...Nothing yet."

    show austin_sam angry

    austin_sam "Rowan."

    austin_rowan "That's all I've got. Everything else I write sounds weird or forced."

    show austin_sam happy

    austin_sam "Don't stress about it too much. Nobody's ever been mad about getting a postcard."

    austin_rowan "I guess."

    "Up ahead, the road changes. It's not a dead end. It looks more like nobody got around to drawing the rest of it."

    jump austin_portal_enter


label austin_portal_enter:

    $ austin_audio("sound", "austin_sfx_portal.mp3")

    scene austin_bg portal
    with Fade(0.2, 0.0, 0.6, color="#ffffff")

    show austin_sam happy at austin_left, austin_focus_sam
    show austin_rowan sad at austin_right, austin_focus_rowan
    with dissolve

    "There's a portal where the road should be. It keeps flickering like it's still loading."

    show austin_rowan angry

    austin_rowan "Uhhh... Sam? You're not slowing down."

    austin_sam "It's probably fine..."

    jump austin_arrival


label austin_arrival:

    stop music fadeout 1.0

    scene austin_bg arrive
    with Fade(0.3, 0.3, 1.0, color="#ffffff")

    $ austin_audio("music", "austin_music_dimension.mp3", fadein=1.0)

    "Everything is white. Somebody outlined a whole town in black pen, roofs and windows and everything, and then never came back to colour it in."

    scene austin_bg dimension
    with dissolve

    show austin_sam sad at austin_left, austin_focus_sam
    show austin_rowan sad at austin_right, austin_focus_rowan

    austin_sam "Did we break it??? Rowan, I think we broke the universe."

    austin_rowan "Look, there's a sign."

    "WELCOME TO insert town name here. POPULATION: to be determined."

    $ austin_audio("sound", "austin_sfx_gasp.mp3")

    "A crowd shows up. They're all stick figures."

    show austin_mayor smile at austin_mid, austin_focus_mayor
    with dissolve

    austin_mayor "Whoa. Look at them. Look at how much detail they have."

    austin_mayor "That one has eyebrows. TWO EYEBROWS!!"

    show austin_sam happy

    austin_sam "Thanks. I grew them myself."

    austin_mayor "I'm the Mayor. Full name is Mayor Final(2). Welcome to town, Finished Ones."

    austin_rowan "Finished Ones?"

    austin_mayor "You're coloured in. You have clothes. You even have shading."

    austin_sam "I've always been told I have great shading."

    show austin_rowan angry

    austin_rowan "When has anyone said that to you? When has anyone said that ever?"

    hide austin_mayor
    with dissolve

    jump austin_adventure


label austin_adventure:

    show austin_todo neutral at austin_mid, austin_focus_todo
    with dissolve

    "One of the stick figures walks up. Above him are the words To-Do."

    austin_sam "Hey, Todo."

    show austin_todo smile

    austin_todo "Oh, that's not... actually, yeah. Todo works."

    show austin_rowan sad

    austin_rowan "How is that name tag staying on? You don't have a shirt... or a name tag..."

    austin_todo "It's more of an implied sort of thing..."

    show austin_todo neutral

    austin_todo "Can I ask you guys something? What's it like being finished?"

    austin_sam "Honestly it's pretty great. I peaked in elementary and I've been coasting ever since."

    show austin_rowan happy

    austin_rowan "He isn't lying... Anyways, what do you all do here?"

    show austin_todo think

    austin_todo "We wait."

    austin_rowan "For what?"

    austin_todo "To get finished of course! You can't really start anything when you look like this."

    austin_todo "I've also got a joke. I've been working on it for decades."

    austin_sam "Decades? Okay, let's hear it."

    austin_todo "No way! It's not ready. I'll tell it once I'm finished. Once it's perfect."

    show austin_rowan sad

    "Rowan looks down at her unfinished postcard."

    menu:
        "Rowan looks back at Todo."

        "Tell Todo nobody's really finished":
            $ austin_choice = "truth"
            jump austin_branch_a

        "Ask to hear the joke anyway":
            $ austin_choice = "joke"
            jump austin_branch_b


label austin_branch_a:

    austin_rowan "Todo, despite what it looks like, we're not finished either."

    austin_todo "You have eyebrows."

    austin_rowan "I have eyebrows, yes, but I've spent the last six hours on one postcard."

    show austin_sam sad

    austin_sam "I don't know how taxes work, and at this point I'm just hoping nobody ever asks me to pay them."

    $ austin_audio("sound", "austin_sfx_vineboom.mp3")

    "Rowan and Todo both look at Sam, concerned."

    austin_rowan "Uhhh... anyways, the point I'm trying to make, and what I'm also just starting to realize is nobody out there is done."

    austin_rowan "From the day we are born, until the day we die, we are all \"in progress\"."

    show austin_todo neutral

    austin_todo "So when do you get to start stuff?"

    show austin_rowan happy

    austin_rowan "I think you just start. Even if it's bad at first."

    show austin_sam happy

    austin_sam "Especially if it's bad at first."

    austin_sam "So come on, Todo, let's hear what you've got."

    jump austin_climax


label austin_branch_b:

    austin_rowan "Tell it anyway."

    austin_todo "It's a draft."

    austin_rowan "So tell us the draft."

    austin_todo "What if it's bad?"

    show austin_sam happy

    austin_sam "Then it's a bad joke and people will probably laugh anyways because of how terrible it was. That happens to me all the time."

    show austin_rowan happy

    austin_rowan "It does."

    show austin_todo neutral

    austin_todo "You tell them before they're ready? Before you're ready...?"

    austin_sam "Todo, I have never been ready for anything in my life."

    jump austin_climax


label austin_climax:

    show austin_todo neutral

    "The whole town leans in."

    austin_todo "A stick figure walks into a bar."

    austin_rowan "And?"

    austin_todo "And that's it. Somebody forgot to draw the door."

    $ austin_audio("sound", "austin_sfx_badum.mp3")

    "Ba dum. (tss still in development)"

    $ austin_audio("sound", "austin_sfx_crickets.mp3")

    "Nothing. Dead silent."

    stop sound fadeout 0.5

    show austin_sam happy

    austin_sam "Oh! I get it!"

    show austin_rowan happy

    "Rowan looks at Sam and then Todo and begins to laugh."

    show austin_mayor smile at austin_mid_right, austin_focus_mayor
    with dissolve

    "Then the Mayor starts laughing. Then everybody. It's the first joke anyone has ever told in insert town name here."

    hide austin_mayor
    with dissolve

    show austin_todo think

    austin_todo "I think the pacing around the middle needs some work..."

    austin_rowan "It's two sentences."

    austin_todo "I guess..."

    austin_todo "I just thought I had to be done before I was allowed to start."

    austin_rowan "I think starting might just be how you get done."

    austin_rowan "But hey, I'm on at least draft nine, so don't quote me."

    show austin_todo happy

    austin_todo "Sam, Rowan, thank you both for everything. I think today will be the beginning of something wonderful."

    hide austin_todo
    with dissolve

    jump austin_portal_exit


label austin_portal_exit:

    stop music fadeout 1.0

    $ austin_audio("sound", "austin_sfx_portal.mp3")

    scene austin_bg portal
    with dissolve

    show austin_sam happy at austin_left, austin_focus_sam
    show austin_rowan happy at austin_right, austin_focus_rowan

    "The portal's still flickering where they left it."

    show austin_todo smile at austin_mid, austin_focus_todo
    with dissolve

    "Todo waves goodbye."

    jump austin_end


label austin_end:

    scene austin_bg end
    with fade

    $ austin_audio("music", "austin_music_car.mp3", fadein=1.0)

    show austin_sam happy at austin_left, austin_focus_sam
    show austin_rowan happy at austin_right, austin_focus_rowan

    "Back on the road. The real one, with all the lines filled in."

    if austin_choice == "truth":
        austin_sam "You told a stick figure you don't have your life together. That's growth."

        show austin_rowan angry

        austin_rowan "You told him about the taxes."

        austin_sam "I panicked."
    else:
        austin_sam "You really made him tell that joke before it was ready."

        austin_rowan "He needed a push."

        austin_sam "Kind of like someone's postcard needs a push?"

        $ austin_audio("sound", "austin_sfx_vineboom.mp3")

        show austin_rowan angry

        austin_rowan "...Shut up."

    show austin_rowan happy

    "Rowan pulls out the postcard."

    austin_sam "Draft ten?"

    $ austin_audio("sound", "austin_sfx_pencil.mp3")

    "Rowan hurriedly writes: 'Dear Mom. Sam is driving. We're a little bit lost, but things are good. I miss you.'"

    austin_rowan "Pull over at the next post office. I'm ready."

    austin_sam "Yeah, that might not be for a while..."

    "Up ahead, the road starts glowing again."

    austin_sam "Do you think the next one's finished?"

    austin_rowan "I hope not."

    stop music fadeout 1.0

    jump final_start
