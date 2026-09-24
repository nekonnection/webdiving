label intro:

    cur "umm.. can you hear me?"
    cur "can you- okay, okay. i see..."
    cur "first of all, i need to know your name. i should call you something, after all."

    $ name = renpy.input("who are you?", default="hi")

    cur "so, [name]... i see..."

    if name.lower() == sysname.lower():
        cur "yeah, i thought so..."
    else:
        cur "thought it would be [sysname]... haha..."
    
    cur "..."
    cur "what about pronouns though?"

    jump pronouns_menu
    label intro_pastprns:

    cur "[they] / [them], amazing. moving next, without any more personal questions."
    cur "..."
    cur "i'm sure you're aware of... sensitive content coming next, don't you?"
    cur "but again, i should say it again. before you go any further."
    cur "be prepared to see le le le i don't know what's next yet"
    cur "hmm..."
    cur "that seems to be all i wanted to say. enjoy yourself, i guess."