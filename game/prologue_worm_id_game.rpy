default head_solved = False
default tail_solved = False


style vocab_word:
    size 42
    color "#3D2B4D"


init python:

    def vocab_dragged_worm_anatomy_id(drags, drop):

        # Get the word being dragged.
        dragged = drags[0]

        # If it wasn't dropped on a target,
        # put it back in the word bank.
        if drop is None:

            #these are the words' starting positions
            if dragged.drag_name == "head":
                dragged.snap(700, 285, 0.2)

            elif dragged.drag_name == "tail":
                dragged.snap(1050, 285, 0.2)

            return


        
        # head
        if dragged.drag_name == "head":

            if drop.drag_name == "head_target":

                # player moves the word to the correct blank
                store.head_solved = True

                # snaps image to the correct (first) blank
                #this is the correct first blank
                dragged.snap(1390, 590, 0.2)

            else:

                # wrong blank aka the starting spot
                dragged.snap(700, 285, 0.2)


        # PHENOTYPE
        elif dragged.drag_name == "tail":

            if drop.drag_name == "tail_target":

                store.tail_solved = True
                #this is the correct second blank
                dragged.snap(425, 683, 0.2)

            else:
                #again, the starting spot
                dragged.snap(1050, 285, 0.2)


screen prologue_worm_id_game():
    add "images/prologue fa worm anatomy.png"

    #use coordinate_debug

    draggroup:

        # range where to place genotype word

        drag:
            drag_name "head_target"

            xpos 1390
            ypos 570

            xsize 150
            ysize 50

            draggable False
            droppable True


        # range where to place phenotype word

        drag:
            drag_name "tail_target"

            xpos 407
            ypos 683

            xsize 150
            ysize 60

            draggable False
            droppable True


        # genotype

        drag:
            drag_name "head"

            xpos 700
            ypos 285

            xsize 150
            ysize 60

            draggable True
            droppable False

            dragged vocab_dragged_worm_anatomy_id

            text "head":
                style "vocab_word"
                xalign 0.5
                yalign 0.5


        # genotype

        drag:
            drag_name "tail"

            xpos 1050
            ypos 285

            xsize 150
            ysize 60

            draggable True
            droppable False

            dragged vocab_dragged_worm_anatomy_id

            text "tail":
                style "vocab_word"
                xalign 0.5
                yalign 0.5

    textbutton "Continue":
        xpos 1600
        ypos 900
        action Return()