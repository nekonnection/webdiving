default they = "they"
default them = "them"
default their = "their"
default is_are = "are"
default selves = "themselves"

label pronouns_menu:
    menu:
        "what's your pronouns?"

        "they / them":
            $ they = "they"
            $ them = "them"
            $ their = "their"
            $ is_are = "are"
            $ selves = "themselves"

        "he / him":
            $ they = "he"
            $ them = "him"
            $ their = "his"
            $ is_are = "is"
            $ selves = "himself"

        "she / her":
            $ they = "she"
            $ them = "her"
            $ their = "her"
            $ is_are = "is"
            $ selves = "herself"

    jump intro_pastprns