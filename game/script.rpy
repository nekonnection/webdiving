init python:
    import os

    def get_device_username():
        for env_var in ('USERNAME', 'USER', 'LOGNAME', 'LNAME'):
            name = os.environ.get(env_var)
            if name:
                return name.strip()
        return "hi" # [REVIEW]

##########^^^^^^^^^^^ sysname import ^^^^^^^^^^^###############

# [REVIEW] defaults / variables
default name = "hi"
default sysname = get_device_username()
default pronouns = "they"

# [REVIEW] gradients
define rainbow_gradient = "{shader=gradient.linear}{u_gradient_colors=#FF5555,#FFAA55,#FFFF55,#55FF55,#55FFFF,#AA55FF}{u_gradient_angle=0.0}"

# [REVIEW] characters
define cur = Character("cursor", 
    who_prefix=rainbow_gradient, 
    who_suffix="{/shader}"
)

label start:

    # intro

    # "umm.. can you hear me?"
    # "can you- okay, okay. i see..."
    # "first of all, i need to know your name. i should call you something, after all."

    # [TODO] name pick

    # "so, [name]... i see..."
    # "thought it would be [sysname]... haha..."
    # "..."
    # "what about pronouns though?"

    # [TODO] pronouns pick

    # "[pronouns], amazing. moving next, without any more personal questions."
    # "..."
    # "i'm sure you're aware of... sensitive content coming next, don't you?"
    # "but again, i should say it again. before you go any further."
    # "be prepared to see le le le i don't know what's next yet"
    # "hmm..."
    # "that seems to be all i wanted to say. enjoy yourself, i guess."

    #################################################################################

    return