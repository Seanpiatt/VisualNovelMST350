# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define s = Character("Sam", color="#00f")
define r = Character("Rowan", color="#f00")
define b = Character("Sam and Rowan", color="#f0f")
define e = Character("Eraser")
define y = Character("You")

# The game starts here.
# Sam and Rowan enter a world wherethey are 2d stick figures with faces (image or drawn?)
# They are first confused and wonder why they are drawn so crudely
# the writer coughs
# they start arguing with the writer about why they are so crude
# They demand they get sent to the next dimension
# I crumple up a piece of paper and throw it at a portal. 
# thus ends the scen
# Define custom transforms
transform far_left:
    xcenter 0.2
    yalign 1.0

transform middle:
    xcenter 0.5
    yalign 1.0

transform far_right:
    xcenter 0.8
    yalign 1.0

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene final_black_screen
    play music "audio/final_hearbeat_background.mp3"

    "..."
    "......"
    s "...huh?"
    s "Was I sleeping?"
    s "I had the strangest dream."
    s "Oh... I must have dozed off while visiting Rowan..."
    scene ending-1
    "{i} Rowan is laying on the hospital bed {/i}"
    s"...for a second I forgot."
    s "That this is the reality we are living in..."
    s "..."
    show sam happy talking cyan at far_left
    s "Say Rowan, you are late for lunch you better wake up now!"
    show sam sad talking cyan at far_left  
    s "..."
    s "I said the same thing everyday for the past 5 years..."
    s "I wonder if you are really in there anymore..."
    show sam happy talking cyan at far_left
    s "Well, I might as well tell the dream I had."
    s "I feel like we were portal jumping into different worlds..."
    s "Initially, we were in a car, and I was worried about your headache."
    s "We then pulled over and watched a sunset and a beautiful firework display."
    s "It felt so real to be with you in that moment."
    s "Then we went to a crazy world called Nowhere, where we met a 500 year old artist."
    s "Even though they were the only one there, and no one will see his work, he still kept painting."
    s "I learned that it is important to keep dedicated on your creative craft, no matter the outcome."
    s "Then all of a sudden we we were on the moon, and I tried to eat it."   
    show sam joy cyan at far_left
    s "It wasn't very good haha."
    show sam happy talking cyan at far_left
    s "We were then transferred to a sheet of paper, where we almost died to an eraser!"
    s "However, we mangaed to make it out alive. That fear brought us closer together."
    show sam joy cyan at far_left
    s "While I could of done without the fear, I really liked how we stuck it out and survived."
    show sam happy talking cyan at far_left
    s "Finally, we encounterd a half-drawn town because everyone was afraid to finish."
    s "We met someone named Todo, who spent years perfecting one joke."
    show sam joy cyan at far_left
    s "We told him to say it, and we all had a chuckle."
    show sam happy talking cyan at far_left
    s "It goes to show things don't have to be perfect to be complete."
    show sam sad talking cyan at far_left  
    s "{i} Somberly gazes at Rowan...{/i}"
    s "Those dreams felt so vivid... I can't help but feel you were there with me..."
    s "No... that would be impossible."
    scene ending-1
    s "{i} Sam looks longingly at Rowan{/i}"
    s "..."
    s "......"
    scene ending-2
    s "I miss you so much Rowan..."
    s "........."
    scene ending-1
    s "...Huh?"
    s "What are these?"
    "{i}Sam notices the postcards in Rowans hand.{/i}"
    s "What are these?..."
    s "Oh!.. are these the... postcards?"
    s "{i} Sam shuffles around the bed to look at them.{/i}"
    scene postcard_front
    s "Is this... no wait. These are the dreams I just had."
    s "..."
    s "How did it end up here?..."
    s "How could Rowan have this?..."
    s "Could it mean that... that dream was..."
    s "Real?"
    s "..."
    s "There's something on the back."
    scene postcard_back
    s "..."
    s "...This is Rowans handwriting..."
    s "Oh Sam..."
    s "I...I can't believe that was the real you..."
    scene ending-2
    s "{i} If only I can hear your voice just one more time...{/i}"
    scene ending-3
    s "!!!"
    scene ending-4
    r "{i}Rowan opens their eyes and looks to Sam {/i}"
    r "...Sam?"
    scene ending-5
    s "Rowan!"
    s "{i}Tears stream down Sam's face{/i}"
    scene ending-4
    r "Thank you... Sam."
    scene ending-2
    s "... I should be thanking you. You were the one that brought so much light in my world."
    s "I don't think I can live without you."
    scene ending-3
    r "Sam..."
    r "I can't stay."
    scene ending-2
    s "{i}Rowan!{/i}"
    s "Please don't leave..."
    scene ending-3
    r "Sam... I don't have much time..."
    scene ending-2
    s "This isn't fair. You can't leave..."
    scene ending-4
    r "{i}Rowan wipes away some of Sam's tears.{/i}"
    r "Listen... Sam..."
    r "I want you to please live on."
    r "You have to stay strong and keep living."
    r "Can you do that for me?"
    scene ending-5
    s"...{i}sniff{/i}. I don't know if I can..."
    scene ending-4   
    r "I know it will be hard."
    r "I want you to live for yourself."
    r "Not for me. Not for anyone else."
    r "For you."
    scene ending-5
    s "...{i}sniff{/i}... But it won't be the same without you..."
    scene ending-4
    r "It doesn't have to be the same."
    r "You just have to keep going."
    s "..."
    r "Sam."
    r "Please."
    scene ending-5
    s "...{w=0.5}Okay."
    s "I'll keep living. I promise."
    scene ending-4
    r "Thank you,{w=0.5} Sam."
    r "I love you."
    scene ending-5
    s "I...{w=0.5}I love you t-too..."
    scene ending-6
    r "I can finally..."
    stop music
    scene ending-7
    r "..."
    scene ending-8
    r "{i} And Rowan peacfully... {/i}"
    scene final_black_screen
    play sound "audio/final_heartbeat_flatline.mp3"
    r "..."
    menu:
        s "..."
        "Sam will listen to Rowan's request":
            return
        "Sam will not listen to Rowan's request":
            return











