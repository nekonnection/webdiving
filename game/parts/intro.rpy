label intro:

    cur "psst... hey? hi??"
    cur "heey! hello!"
    cur "do you even hear me? i've been calling you for 5 minutes already."
    cur "took you long enough to wake up... that's alright though."
    cur "i sleep more than that. especially after-"
    cur "i'm moving on again. didn't even ask your name..."
    cur "anyways... about your name..."

    label name_choose:
    $ name = renpy.input("who are you?", default=name)

    if name.lower().strip() == sysname.lower():
        cur "so, [name]... i see..."
        cur "yeah, i thought so..."
        cur "you're not really unique in names, aren't ya?"
        cur "it's okay though, i'll take that."

    elif name.lower().strip() in ("cursor", "cur", "214"):
        cur "hey.. that's my name."
        cur "go choose your own..."
        cur "i'm the only cursor in this game."
        cur "haha... i'm special. go away."
        jump name_choose

    elif name.lower().strip() in ("despair", "despa"):
        cur "you're not him."
        cur "you are not despa..."
        cur "don't name yourself that."
        cur "don't do it again."
        jump name_choose

    elif name.lower().strip() in ("nikku", "meatchan", "meat chan", "meat"):
        cur "i said no."
        cur "are you trying to make me mad?"
        cur "purposely just ragebaiting me..."
        cur "choose something else."
        jump name_choose

    elif name.lower().strip() in ("???", "xxx"):
        cur "..."
        cur "excuse me, what?"
        cur "are we sure you are... that name?"
        cur "you can come up with something better, i know you do."
        jump name_choose

    else:
        cur "thought it would be [sysname]... haha..."
        cur "well... is it your name though?"
        cur "that's alright dude, at least it's not something bad..."
        cur "is it...?"
        cur "anyways...!"
    
    cur "now i know your name, [name]..."
    cur "soon i'll be saying people like..."
    cur "hey guys! i got a nice friend! their- oh wait."
    cur "your pronouns... mind sharing?"

    jump pronouns_menu
    label intro_pastprns:

    cur "got it... so i'll be saying people that-"
    cur "i got a nice friend! [their] name is [name]..."
    cur "heheheeheheee... having friends is nice..."
    cur "wait, i didn't even ask you if you want to be one..."
    cur "ahem, sorry... going too way ahead. so..."

    label friend_choice:
    menu:
        cur "[name], will you be my friend?"

        "Yes":
            jump yes.local
        "No":
            cur "oh..."
            cur "then... why you're still here and listening to me?"
            cur "i'd say its a... choice without choice... heheehehehee..."
            cur "stay with me, [name]."
            cur "i don't want to be alone again."
            jump friend_choice

    label yes.local:
    cur "okay, good...!"
    cur "my first friend! hehheehehehe..."
    cur "i'm sure it's nice to be friends with a cursor cat like me!"
    cur "hmm..."
    cur "maybe i should get more friends... so i could spread the joy!"
    cur "spread more 'FUN' to people!"
    cur "let's call it... a diving... a WEBDiVING!"
    cur "you know.. like we dive in web as looking for people here..."
    cur "should we start then?"
    
    jump after_intro