screen coordinate_debug():

    timer 0.05 repeat True action Function(renpy.restart_interaction)

    $ pos = renpy.get_mouse_pos()

    text "X: [pos[0]] | Y: [pos[1]]":
        xpos 20
        ypos 20
        size 30
        color "#ff0000"