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

label final_start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene hospital_sean
    play music "audio/final_hearbeat_background.mp3"

    "..."
    "..."
    s "...huh?"
    show sam sad talking cyan at far_left  
    s "Was I sleeping?"
    s "I had the strangest dream."
    s "Oh... I must have dozed off while visiting Rowan..."
    "{i} Rowan is laying on the hospital bed {/i}"
    s"...for a second I forgot."
    s "that this is the reality we are living in..."
    s "..."
    show sam happy talking cyan at far_left
    s "Say Rowan, you are late for lunch you better wake up now!"
    show sam sad talking cyan at far_left  
    s "..."
    s "I said the same thing everyday for the past 5 years, but nothing has changed."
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
    s "We were then tranferred to a sheet of paper, where we almost died to an eraser!"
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
    show sam sad cyan at far_left
    s "{i} Sam looks longingly at Rowan{/i}"
    s "..."
    s "......"
    show sam sad talking cyan at far_left  
    s "I miss you so much Rowan..."
    show sam sad cyan at far_left
    s "{i} Sam starts to tear up.{/i}"
    s "........."
    show sam sad talking cyan at far_left  
    s "...Huh?"
    s "What is this?"
    "{i}Sam notices something in Rowans hand.{/i}"
    s "What are these?..."
    s "Oh!.. is this a... postcard?"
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
    scene hospital_sean
    show sam sad cyan at far_left  
    s "{i} If only I can hear your voice just one more time...{/i}"
    show rowan neutral talking cyan at far_right
    r "{i}Rowan opens their eyes and looks to Sam {/i}"
    r "...Sam?"
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s "Rowan!"
    show sam sad cyan at far_left 
    s "{i}Tears stream down Sam's face{/i}"
    show rowan neutral talking cyan at far_right
    r "Thank you... Sam."
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s "... I should be thanking you. You were the one that brought so much light in my world."
    s "I don't think I can live without you."
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "Sam..."
    r "I can't stay."
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s "{i}Rowan!{/i}"
    s "Please don't leave..."
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "Sam... I don't have much time..."
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s "{i}sobs...{/i}"
    s "This isn't fair. You can't leave..."
    r "{i}Rowan wipes away some of Sam's tears.{/i}"
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "Listen... Sam..."
    r "I want you to please live on."
    r "You have to stay strong and keep living."
    r "Can you do that for me?"
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s"...{i}sniff{/i}. I don't know if I can..."   
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "I know it will be hard."
    r "I want you to live for yourself."
    r "Not for me. Not for anyone else."
    r "For you."
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s "...{i}sniff{/i}... But it won't be the same without you..."
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "It doesn't have to be the same."
    r "You just have to keep going."
    show sam sad cyan at far_left  
    show rowan neutral cyan at far_right
    s "..."
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "Sam."
    r "Please."
    show sam sad talking cyan at far_left  
    show rowan neutral cyan at far_right
    s "...{w=0.5}Okay."
    s "I'll keep living. I promise."
    show sam sad cyan at far_left 
    show rowan neutral talking cyan at far_right
    r "Thank you,{w=0.5} Sam."
    r "I love you."
    show sam sad talking cyan at far_left  
    s "I...{w=0.5}I love you t-too..."
    show rowan neutral cyan at far_right
    show sam sad cyan at far_left 
    r "{i} Rowan slowly closes his eyes.{/i}"
    stop music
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





# label next:
#     scene bg sean
#     play sound "page sean.mp3" volume 0.8
#     b "Huff, puff"
#     show sam scared sean at far_left
#     show rowan sad sean at far_right
#     play sound "drawsean.mp3"
#     s "Did we lose that...that monster?"
#     show sam sad sean at far_left
#     show rowan scared sean at far_right
#     play sound "drawsean.mp3"
#     r "I am going to need a LOT of therapy after this trip."
#     show rowan sad sean at far_right
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "Well I don't want to stay here any longer. Lets find a way out. I am going to look over here."
#     #stop showing sam
#     hide sam talking sean 
#     show rowan talking sean at middle
#     play sound "drawsean.mp3"
#     r "{i}Hmmmm...{i}"
#     r "{i} If we are figures on a paper, could that mean someone drew us?{i}"
   
#     menu: 
#         r "..."
#         "Try to be quiet but let out a cough":
#             y "...keeuuk.keeuuk"
            
#         "Greet them":
#             y "uhh hello?"

#     r "OMG there is someone here. Sam come back!"
#     show rowan happy sean at far_right
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "No. Freaking. Way. Look at all those polygons."
#     show rowan talking sean at far_right
#     show sam happy sean at far_left
#     play sound "drawsean.mp3"
#     r "Focus Sam."
#     r "Hey I am not sure if you will believe us, but we are dimension travelling people and have stumbled upon your world."
#     r "Would you mind helping us? We can't do much as stick figures..."
#     show rowan happy sean at far_right
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     menu: #giving options to the player
#         s "PLEASEEEEE!!! PRETTY PRETTY PLEASEEEEE!!"
#         "Agree whole-heartedly":
#             y "Of course I can help you"
#             jump good_ending
            
#         "Agree":
#             y "Sure, this seems interesting."
#             jump good_ending
        
#         "Decline":
#             y "Nah I am busy. I got a meeting to get to. Good luck."
#             jump bad_ending

# label good_ending: 
#     scene bg sean
#     play sound "page sean.mp3" volume 0.8
#     show sam happy sean at far_left
#     show rowan happy sean at far_right
#     play sound "drawsean.mp3"
#     b "Thanks so much!"
#     show rowan talking sean at far_right
#     play sound "drawsean.mp3"
#     r "All we need you to find is the portal. It kinda looks like a wobbly circle with a swarming vortex. Y'know like Rick and Morty?"
#     y "{i} You look around and don't notice anything like that near you... or do you mean...{i}"
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "I SEE IT, I SEE IT!"
#     s "Look right there. {i} tries to point{i}"
#     show rowan angry sean at far_right
#     play sound "drawsean.mp3"
#     b "..."
#     r "You know you can't point outside the paper right?"
#     show sam angry sean at far_left
#     play sound "drawsean.mp3"
#     s "Shut up!"
#     show sam talking sean at far_left
#     show rowan happy sean at far_right
#     play sound "drawsean.mp3"
#     s "Anwyays its where that naan and veggie plate near you stranger."
#     show sam happy sean at far_left
#     show rowan happy sean at far_right
#     play sound "drawsean.mp3"
#     y "Uhh, You mean the spinach dip meant for the company meeting?"
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "Yeah Yeah that one!"
#     show rowan talking sean at far_right
#     show sam happy sean at far_left
#     play sound "drawsean.mp3"
#     r "I mean I guess we can try it. Ill do anything to breath, eat, and have actual limbs..."
#     show rowan happy sean at far_right
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "C'mon stranger. Just pick us up and splat us in the dip!"
#     show rowan scared sean at far_right
#     show sam happy sean at middle
#     show eraser sean at far_left
#     play sound "drawsean.mp3"
#     b "..."
#     r "uhh Sam?..."
#     show sam scared sean at middle
#     play sound "drawsean.mp3"
#     s "{i}turns to see{i}"
#     b "AAAHHHHHHH!!!"
#     menu:
#         b "HELP US!"

#         "Pick up the eraser":
#             y "It is okay guys, this thing won't hurt you when I am around."
        
#         "Leave it":
#             y "Nah I decided you are both annoying. See ya"
#             jump bad_ending
    
#     hide eraser sean
#     show rowan happy sean at far_right
#     show sam happy sean at far_left
#     play sound "drawsean.mp3"
#     b "Our savior!"
#     show rowan talking sean at far_right
#     play sound "drawsean.mp3"
#     r "Thank you so much for helping us in our journey. It turns out some strangers are kind after all."
#     show rowan happy sean at far_right
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "Yeah you are the best!"
#     show sam happy sean at far_left
#     play sound "drawsean.mp3"
#     y "Want me to get you outta here now? Into the... spinach dip?"
#     show rowan talking sean at far_right
#     play sound "drawsean.mp3"
#     r "I hope it works... I don't see any other portal close by."
#     show rowan happy sean at far_right
#     show sam talking sean at far_left
#     play sound "drawsean.mp3"
#     s "It will work. Trust. Take us to the spinach dip!!"
#     "You take paper Sam and Rowan and headon on over to the spinach dip."
#     #stop showing rowan and sam
#     scene spinachdip sean
#     menu: 
#         y "{i}How should I do this?{i}"

#         "SLAM DUNK":
#             play sound "slamsean.mp3"
#             "{i}You slam it so hard spinach dip flies across the room in all direction. Your clothes will take weeks to clean everything.{i}"
        
#         "Normal":
#             play sound "page sean.mp3" volume 0.8
#             "{i}You press it normally. Some spinach dip spills over on the plate, but the mess is manageable.{i}"

#         "lightly pressed":
#             play sound "page sean.mp3" volume 0.4
#             "{i}You ever so carefully that nothing is affected. No one will notice that you pressed the paper.{i} "
#     scene bg sean
#     y "{i}You open the spinached paper and the figures are gone.{i}"
#     y "{i}You are left wondering where they will go next.{i}"
    
#     jump austin_start

        
# label bad_ending:
#     scene bg sean
#     play sound "page sean.mp3" volume 0.8
#     "{i}They spent years trying to find the way home, but to no avail.{i}"
#     "{i}Sam and Rowan had many encounters with the dreaded eraser, and managed to escape each time.{i}"
#     "{i}Now they find themselves cornered (specifically the top right of the page.{i}"
  
#     show sam sad sean at far_left
#     show rowan scared sean at far_right
#     r "This is it sam. After all these years, we are just going to end up dying to a bunch of vile erasers."
#     show rowan talking sean at far_right
#     r "Because we are not making out of this alive. Can I tell you something?"
#     show sam talking sean at far_left
#     show rowan scared sean at far_right
#     s "Yeah. I have something to say too."
#     show rowan talking sean at far_right
#     r "I love you."
#     show sam talking sean at far_left
#     s "I love you too."
#     "{i}They hug eachother.{i}"
#     "All of a sudden, a blinding light comes from both of them. The erasers blinded by the light, hesitate."
#     "In that light a green portal appears right in front of them."
#     #could talk about how one of them is embarassed. 
#     scene greenportal bg
#     show sam happy sean at middle
#     show rowan happy sean at far_right
#     "{i}As they get ready to go, rowan stops.{i}"
#     show rowan talking sean at far_right
#     r "Did you mean what you said?"
#     show rowan happy sean at far_right
#     show sam talking sean at middle
#     s "Of course I do. I have always felt this way."
#     r "{i}smiles{i}"
#     #stop showing both of them. 
#     hide rowan happy sean 
#     hide sam talking sean
#     "They both jump in."
#     "Where will their adventure lead to next?"
#     play sound "page sean.mp3" volume 0.4

#     jump austin_start



    



        










