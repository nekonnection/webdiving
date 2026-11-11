label intro:

    cur "umm.. can you hear me?"
    cur "can you- okay, okay. i see..."
    cur "first of all, i need to know your name. i should call you something, after all."

    label name_choose:
    $ name = renpy.input("who are you?", default=name)

    if name.lower() == sysname.lower():
        cur "so, [name]... i see..."
        cur "yeah, i thought so..."
        cur "you're not really unique in names, aren't ya?"
        cur "it's okay though, i'll take that."
    elif name.lower() == "cursor":
        cur "hey.. that's my name."
        cur "go choose your own..."
        cur "i'm the only cursor in this game."
        cur "haha... i'm special. go away."
        jump name_choose
    else:
        cur "thought it would be [sysname]... haha..."
        cur "well... is it your name though?"
        cur "that's alright dude, at least it's not something bad..."
        cur "is it...?"
        cur "anyways...!"
    
    cur "..."
    cur "what about pronouns though?"

    jump pronouns_menu
    label intro_pastprns:

    cur "[they] / [them], amazing. moving next, without any more personal questions."
    cur "..."
    cur "i'm sure you're aware of... sensitive content coming next, don't you?"
    cur "but again, i should say it again. before you go any further."
    cur "be prepared to see drugs, at least..."
    cur "hmm..."
    cur "that seems to be all i wanted to say. so..."

    label friend_choice:
    menu:
        cur "will you be my friend?"

        "Yes":
            jump yes.local
        "No":
            cur "then why are you here?"
            cur "seriously, you dont have a choice."
            jump friend_choice

    label yes.local:
    cur "good! now i have a new friend."
    cur "maybe it's time to get few more?"
    xxx "..."
    
    jump after_intro