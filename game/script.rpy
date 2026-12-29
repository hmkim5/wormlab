
# variables for characters
define h = Character('Hain')
define p = Character("[player_name]")
define w = Character('Wormy')

# variables for pronouns
default p_subject = "they"    # subject : he, she, they
default p_object = "them"    # object : him, her, them
default p_possessive = "their" # possessive : his, hers, their
default p_possessive_obj = "theirs" # possessive object : theirs..
default p_verb = "are"        # is/are
default p_verb_contract = "'re" # this can't be the simplest way to do this

define config.automatic_images_strip = ["_"]

default interest = "other"

transform dimmed:
    matrixcolor BrightnessMatrix(-0.1)

transform left_dimmed:
    xpos 0.0
    ypos 1.0
    matrixcolor BrightnessMatrix(-0.1)

transform right_dimmed:
    xpos 1.0
    ypos 1.0
    matrixcolor BrightnessMatrix(-0.1)

#lock in, diva
label start:
    #call screen vocab_game
    #call screen prologue_worm_id_game

    scene bg lab general
    "The soft hum of equipment feels like white noise."
    "It’s early in the morning. Rays of sun shine through the window screen and the whole place feels a little magical."
    "With a flip of the light switch, the lab comes to life."

    show hain celebrate
    h "Good morning, worms!"

    hide hain
    "Hain is the first person in lab today."
    "It’s quiet and there’s a comforting calm in the ambience of it all."
    "Then, the door opens."

    show hain pleased
    h "Hi there! You must be the Worm Lab's new undergraduate researcher!"
    h "What's your name?"

    show hain pleased at dimmed
    python:
        player_name = renpy.input("Player name (20 character limit):", length=20)
        player_name = player_name.strip()
    
        if not player_name:
            player_name = "Player"

menu choose_pronouns:

    "He / Him":
        $ p_subject = "he"
        $ p_object = "him"
        $ p_possessive = "his"
        $ p_verb = "is"
        $ p_verb_contract = "'s"

    "She / Her":
        $ p_subject = "she"
        $ p_object = "her"
        $ p_possessive = "her"
        $ p_verb = "is"
        $ p_verb_contract = "'s"

    "They / Them":
        $ p_subject = "they"
        $ p_object = "them"
        $ p_possessive = "their"
        $ p_verb = "are"
        $ p_verb_contract = "'re"

hide hain
show hain idea
h "Nice to meet you, [player_name]!"

show hain introduce
h "My name's Hain! My pronouns are she/her, and I'm an undergraduate researcher in the Worm Lab."

show hain ponder
h "It's pretty early in the morning so there's not a lot of people here yet."
h "I love my lab. Everyone's so kind and talented! I look up to them a lot."

show hain pleased
h "It feels like we're all one big family."

show hain explain
h "Great timing, actually. I was actually just about to run an experiment."

show hain idea
h "Since you're here early too, you're welcome to join!"

show hain idea at dimmed
menu:
    "Let's do it!":
        pass
    "Sounds good.":
        pass

hide hain
show hain proud
h "Super exciting!"

show hain explain
h "Glad you can join me."

show hain idea
h "It’s totally normal for things to look or feel unfamiliar, so if there’s anything confusing, feel free to ask questions!"
h "I remember feeling like there were so many things to keep track of all at once when I started in lab. Lots of practice and asking questions helped me get more comfortable!"

hide hain
"Hain puts on a pair of gloves and pulls out her lab notebook, flipping open to a page marked 'genetic crosses'."

show hain pleased
h "If there happens to be anything you're curious about, feel free to ask!"
h "Even if it's something like my perspective on what it's like being a university student, undergraduate researcher, or any of my hobbies, I'd love to chat."

#who is hain? segment
label prologue_question_scene:
    default ask_uni = False
    default ask_ugr = False
    default ask_hain = False

    show hain pleased at dimmed

    menu:
        "What's it like being a university student?" if not ask_uni:
            $ ask_uni = True
            hide hain
            jump uni_scene
        "What's it like being an undergraduate researcher?" if not ask_ugr:
            $ ask_ugr = True
            hide hain
            jump ugr_scene
        "What's it like being Hain?" if not ask_hain:
            $ ask_hain = True
            hide hain
            jump hain_intro_scene
        "Take me to the science!" if ask_uni or ask_ugr or ask_hain:
            hide hain
            jump science_start_scene

label uni_scene:
    # scene bg scope

    show hain proud
    h "Oh, I love that question!"

    show hain think
    h "I just finished my first year at university."
    h "It's been such a meaningful experience, and I'm grateful to have met so many supportive people along the way."

    show hain introduce
    h "I'm a second year now."
    h "Being able to explore everything that I'm passionate about during my first year helped me build a direction that I want to take my interests this year."
    
    show hain explain
    h "I love science, art, and education. Since starting university, I've been able to pursue all three of my favorite things all at once!"

    show hain idea
    h "It's been fun getting to combine my interests while studying what I love."
    h "Do you want to try and guess my major?"

    hide hain
    p "Oh! Hm..."

    label major_guess:
        default guessed_bme = False
        default guessed_hyphy = False
        default guessed_neuro = False

        menu:
            "Art":
                $ guessed_bme = True
                hide hain
                show hain introduce
                h "Oh, nice guess!"
                h "Illustration is my favorite way to tell a story, and I think it's a really powerful tool for science education as well."
                h "I study something different though."
                show hain introduce at dimmed
                jump major_guess

            "Education":
                $ guessed_neuro = True
                hide hain
                show hain introduce
                h "Close! I'm definitely passionate about education."
                h "Some of my most meaningful teaching experiences have been creating my original curricula and teaching them in the classroom in front of students."
                h "Such an increidble experience! I study something different though."
                show hain introduce at dimmed
                jump major_guess

            "Biochemistry":
                hide hain
                show hain celebrate
                jump correct_major

        label correct_major:
            h "You got it!"

    show hain idea
    h "I'm a biochemistry student in my second year of university."

    show hain ponder
    h "The classes that are the most relevant to my major that I take are general chemistry, organic chemistry, biology, biochemistry, and a little bit of physical chemistry."
    h "I also take elective classes that can range from STEM (Science, Technology, Engineering, and Math) to classes about social sciences and humanities."

    show hain idea
    h "Last year, I took class where we learned how to create STEAM (STEM + Art) curricula for K-12 students!"

    hide hain
    "(Fun fact, this class is part of what inspired real-life Hain to make this game!)"

    p "Do I need to be a biochemistry major to do research in the Worm Lab?"

    show hain explain
    h "A lot of our undergraduate researchers study disciplines like biology, neuroscience, and biochemsitry."
    h "But, regardless of what you choose to study in university, as long as you're inspired to seek answers to scientific questions, you're more than qualified!"
    h "What about you? What kinds of fields of study interest you the most?"

    p "Hmm..."
    p "As of now, I think I want to study something related to..."

    menu:
        "Science":
            $ interest = "STEM"
        "Art":
            $ interest = "art"
        "Humanities":
            $ interest = "humanities"
        "Business":
            $ interest = "business"
        "Other":
            $ interest = "something other than STEM"
        "I'm not quite sure yet...":
            $ interest = "something other than STEM"
    hide hain
    show hain pleased

    if interest in ["art", "humanities", "business", "something other than STEM"]:
        h "Oh how awesome!"
        h "Doing research in the Worm Lab could be a great way of exploring science alongside your interests."
    else:
        h "You're in the perfect place."
    
    hide hain
    "Hain walks over to a table and takes the scope cover off of the microscope."
    "She flips the switch on and she moves to a smaller room in the back of the lab with a row of incubators."
    "[player_name] follows, looking around at the equipment."
    "Opening the one marked '25 degrees Celsius', she pulls out two petri plates."

    if ask_uni == True and ask_ugr == True and ask_hain == True:
        jump science_start_scene
    if ask_uni == True or ask_ugr == True or ask_hain == True:
        show hain introduce
        "Is there anything else that you're curious about?"
        jump prologue_question_scene

label ugr_scene:
    scene bg lab general

    show hain cry
    h "What can I say? It feels like a dream."

    show hain pleased
    h "I've always wanted to do research."

    show hain explain
    h "It was actually my one big goal for my first year of university: get into a lab."
    h "It could have sounded daunting at first, but I think my excitement about going from high school to university to do what I love gave me an extra energy boost."
    h "I interviewed to start working as an undergraduate lab technicain during my first term."

    show hain cry
    h "If I was given the chance to start over, I wouldn't change a thing."

    show hain cry at dimmed
    menu:
        "What does an undergraduate lab technician do?":
            pass
        "Is it different from being an undergraduate researcher?":
            pass

    hide hain
    show hain proud
    h "Great question!"

    show hain explain
    h "The Worm Lab has a lot of wetlab researchers."
    h "That basically means that a lot of direct, hands on work with organisms, chemicals, and lab equipment, go into our experiments."
    h "Since our lab works with small worms called {i}'C. elegans'{/i}, we use a lot of petri plates with special media that the worms live on."

    show hain ponder
    h "I spent most of my first year getting paid to help make all the petri plates and reagents that get shared by everyone in lab."
    h "Here's a little bit of what that looks like!"

    #remove speech gradient and insert background illust

    show hain introduce
    h "While I'd be making plates in the lab space, I'd ask other scientists what they were working on at the moment."
    h "I'd go to our weekly lab meetings and hear presentations from our people who would share about their projects and get feedback from other lab members."

    show hain proud
    h "After almost a year of working as a technician and connecting with people in lab, I'd built up a reputation as a curious, hard-working, undergraduate with a passion for the lab's science."

    show hain explain
    h "By now, I'd worked up the courage to ask the lab's PI, or primary investigator (the head of the lab) about whether it would be possible for me to learn some lab skills that would put me in the driver's seat."

    show hain surprised
    h "You should have seen the shock on my face when he said that he and our lab manager had been talking about connecting me with a lab mentor to start doing research."

    show hain explain
    h "Around the spring of my first year, I got the opportunity to start working with a mentor, helping with her research while I learned how to run molecular biology experiments."
    h "I learned lots of fundamental wetlab skills and got to see how scientists iterate and troubleshoot on a daily basis."
    h "I got to see and experience both the exciting successes and how to decide on next steps after failures."

    h "Typically, research for undergraduates is on a volunteer basis, funded through fellowships, or sometimes even paid."

    show hain celebrate
    h "This year, I was able to get funding through a year-long university fellowship to take charge on my own independent research project in the Worm Lab!"

    show hain ponder
    h "I think that my curiosity for the science that's going on in our lab was the biggest indicator that I was interested in research."

    show hain celebrate
    h "It's been absolutely awesome!"

    show hain idea
    h "But you'll get to hear more about that soon, if you're interested."

    if ask_uni == True and ask_ugr == True and ask_hain == True:
        jump science_start_scene
    if ask_uni == True or ask_ugr == True or ask_hain == True:
        show hain introduce
        "Is there anything else that you're curious about?"
        jump prologue_question_scene

label hain_intro_scene:
    show hain cry
    h "You'd think this one's the easiest to answer, but I usually never know where to start."

    show hain think at dimmed
    "Hain fiddles with the buttons on her lab coat, deep in thought."

    hide hain
    show hain ponder
    h "Ah. How about this?"

    show hain introduce
    h "I'm a scientist-educator."
    h "I'm also a storyteller at heart."

    show hain celebrate
    h "I love being able to share the enthusiasm that I have for science, the enthusiasm that I have for learning, with those around me."

    show hain explain
    h "Art is the medium through which I choose to do that."

    show hain think
    h "You know, my answer to this question was actually supposed to be me integrating some of my interests outside of science. But I can't really imagine much of my life witout science and art."
    
    show hain proud
    h "I'm grateful that they're both my hobbies and my passions."

    show hain pleased
    h "Oh, I know!"

    hide hain
    show lulu

    h "I absolutely adore my orange cat, Lulu!"
    h "He's an absolute angel. Here's a picture."

    hide lulu
    show hain pleased

    h "I also play the flute, I love to read, and I love mint chocolate ice cream!"

    if ask_uni == True and ask_ugr == True and ask_hain == True:
        jump science_start_scene
    if ask_uni == True or ask_ugr == True or ask_hain == True:
        show hain introduce
        "Is there anything else that you're curious about?"
        jump prologue_question_scene

    #SKIP TO THE SCIENCE

    label science_start_scene: 
        hide hain

        "Hain shuffles the petri plate from the incubator onto the microscope stage, trying to get something into focus."

        show plate generic

        "She crouches as she peers into the lenses, absentmindedly nudging a chair in front of the microscope with her feet."
        "With her hands she messes with the coarse focus knob and then the fine focus knob."

        hide plate generic
        show hain celebrate
        h "There you are, worms!"

        show hain explain
        h "[player_name], take a look!"

        hide hain
        hide plate generic
        show elegans plate
    
        h "These are {i}C. elegans{/i}, or {i}Carnorhabditis elegans{/i}. They’re a kind of small, transparent roundworm, or nematode."
        h "These worms use their pharynx to pump bacteria into their intestine and out of their anus. Do you see where their heads are?"

        hide elegans plate

        label head_and_tail_learn:
            call screen prologue_worm_id_game

        show hain ponder
        h "What do you notice about their tails?"

        hide hain
        show elegans plate

        "[player_name] uses the knobs on the microscope to adjust the focus. Slowly but surely, the worms came into view."

        label tail_guess:
            menu:
                "Some of them have a little fan.":
                    jump tail_guess_correct

                "I don't notice anything.":
                    hide hain
                    show hain explain
                    h "I didn't notice anythign at first too."
                    hide hain
                    show elegans plate
                    h "Some of them have different looking tails."
                    jump tail_guess

                "Which end is the tail again?":
                    jump head_and_tail_learn
                    show hain explain
                    h "That's a {i}C. elegans{/i} that can self-fertilize, so it has a long, thin tail."
                    hide hain
                    show elegans plate
                    h "Some of the other worms have a different tail."
                    jump tail_guess
                    

            label tail_guess_correct:
                hide hain
                show hain celebrate
                h "Yes! The worms with the little fan on their tails are the male worms."
    
        hide hain
        show hain idea
        h "Here, let me swap out the plates. I want to show you a different {i}Caenorhabditis{/i} species."

        hide hain
        show remanei plate

        "[player_name] takes a minute to closely observe the worms on the petri plate."

        #PNC
        menu:
            "This looks...exactly like the plate I just saw.":
                pass
            "There's more males on this plate.":
                hide hain
                show hain celebrate
                h "Yes!"
                pass
        
        hide remanei plate
        hide hain
        show hain explain
        h "These are {i}C. remanei{/i}. {i}C. elegans{/i} females can self-fertilize, or produce offspring by themselves."
        h "{i}C. remanei{/i} need both male and female worms in order to create offspring."
        h "Because of this {i}C. remanei{/i} usually have a ratio of males to females that's closer to 50/50. Males are more rare for {i}C. elegans{/i} because of this self-fertilization."

        show hain pleased
        h "For our experiemnt, we'll be using {i}C. remanei{/i}, but I like to just call them worms."

        show hain introduce
        h "If you ever get curious about anything, feel free to ask. I'll do my best to answer."

        show hain pleased
        h "If I don't know off the top of my head, we can research together!"

        label prologue_question_scene_2:
            default ask_why_worms_prologue = False
            default ask_RFP_prologue = False
            default ask_Lon_prologue = False

            show hain pleased at dimmed

            menu:
                "Why these worms?" if not ask_why_worms_prologue:
                    $ ask_why_worms_prologue = True
                    hide hain
                    jump worm_genome_intro
                "Can you make them glow?" if not ask_RFP_prologue:
                    $ ask_RFP_prologue = True
                    hide hain
                    jump RFP_intro
                "Can you make them longer?" if not ask_Lon_prologue:
                    $ ask_Lon_prologue
                    hide hain
                    jump Lon_intro
                "I'm ready to learn about the experiment!" if ask_why_worms_prologue or ask_RFP_prologue or ask_Lon_prologue:
                    hide hain
                    jump prologue_end

            label worm_genome_intro:
                pass

            label RFP_intro:
                pass

            label Lon_intro:
                pass

            label prologue_end:
                pass

        show hain surprised
        h "Oh!"

        show hain ponder
        h "I have class soon, so I've gotta run."

        show hain think
        h "If you plan on showing up around this time tomorrow, we can continue our experiment."

        show hain think at dimmed

        #PNC
        menu:
            "Sounds good!":
                pass
            "I'll be there.":
                pass
        
        hide hain
        show hain celebrate
        h "Awesome! I'll see you then!"

        hide hain
        "Just then, from a cloud of mist in front of [player_name], a worm appeared. Except..."

        #PNC
        menu:
            "That worm is the size of a toddler!":
                pass
            "Am I dreaming...?":
                pass
        
        "[player_name] blinked in an attempt to make sense of it. Roughly the size of a cat, this worm looked exactly like {i}C. remanei{/i} if not for its size and the two eyes on its head."

        show hain surprised at right
        h "Who...I've never..."

        show wormy happy at left
        w "Hi, I'm Wormy!"

        #INSERT DAY 1 DONE SCREEN

        #NOTEBOOK BACKGROUND

        "At the library, [player_name] opened [p_possessive] notebook and sketched out what [p_subject] learned."

        #REFLECTION 1



        

        


    
            
            






return