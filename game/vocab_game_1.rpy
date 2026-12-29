default genotype_solved = False
default phenotype_solved = False


style vocab_word:
    size 42
    color "#3D2B4D"


init python:

    def vocab_dragged(drags, drop):

        # Get the word being dragged.
        dragged = drags[0]

        # If it wasn't dropped on a target,
        # put it back in the word bank.
        if drop is None:

            if dragged.drag_name == "genotype":
                dragged.snap(700, 285, 0.2)

            elif dragged.drag_name == "phenotype":
                dragged.snap(1050, 285, 0.2)

            return


        
        # GENOTYPE
        if dragged.drag_name == "genotype":

            if drop.drag_name == "genotype_target":

                # player moves the word to the correct blank
                store.genotype_solved = True

                # snaps image to the correct (first) blank
                dragged.snap(850, 740, 0.2)

            else:

                # wrong blank
                dragged.snap(700, 285, 0.2)


        # PHENOTYPE
        elif dragged.drag_name == "phenotype":

            if drop.drag_name == "phenotype_target":

                store.phenotype_solved = True
                dragged.snap(1110, 870, 0.2)

            else:

                dragged.snap(1050, 285, 0.2)


screen vocab_game():
    add "images/comp_check_1.png"


    draggroup:

        # range where to place genotype word

        drag:
            drag_name "genotype_target"

            xpos 722
            ypos 732

            xsize 476
            ysize 61

            draggable False
            droppable True


        # range where to place phenotype word

        drag:
            drag_name "phenotype_target"

            xpos 992
            ypos 862

            xsize 476
            ysize 60

            draggable False
            droppable True


        # genotype

        drag:
            drag_name "genotype"

            xpos 700
            ypos 285

            draggable True
            droppable False

            dragged vocab_dragged

            text "genotype":
                style "vocab_word"


        # genotype

        drag:
            drag_name "phenotype"

            xpos 1050
            ypos 285

            draggable True
            droppable False

            dragged vocab_dragged

            text "phenotype":
                style "vocab_word"

    textbutton "Continue":
        xpos 1600
        ypos 900
        action Return()