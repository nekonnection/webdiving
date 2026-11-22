label intro:

    cur "psst... hey? hi??"
    cur neutral "heey! hello!"
    cur angry "do you even hear me? i've been calling you for 5 minutes already."
    cur neutral "took you long enough to wake up... that's alright though."
    cur high "i sleep more than that. especially after-"
    cur neutral "i'm moving on again. didn't even ask your name..."
    cur thinking "anyways... about your name..."

    label name_choose:
    $ name = renpy.input("who are you?", default=name)

    if name.lower().strip() == sysname.lower():
        cur happy "so, [name]... i see..."
        cur "yeah, i thought so..."
        cur "you're not really unique in names, aren't ya?"
        cur "it's okay though, i'll take that."

    elif name.lower().strip() in ("cursor", "cur", "214"):
        cur amused "hey.. that's my name."
        cur "go choose your own..."
        cur "i'm the only cursor in this game."
        cur laughing "haha... i'm special. go away."
        jump name_choose

    elif name.lower().strip() in ("despair", "despa"):
        cur empty "you're not him."
        cur "you are not despa..."
        cur "don't name yourself that."
        cur "don't do it again."
        jump name_choose

    elif name.lower().strip() in ("nikku", "meatchan", "meat chan", "meat"):
        cur angry "i said no."
        cur "are you trying to make me mad?"
        cur "purposely just ragebaiting me..."
        cur empty "choose something else."
        jump name_choose

    elif name.lower().strip() in ("???", "xxx"):
        cur confused "..."
        cur "excuse me, what?"
        cur "are we sure you are... that name?"
        cur neutral "you can come up with something better, i know you do."
        jump name_choose

    elif sysname.lower().strip() in ("ilovemizukiakiyama") or name.lower().strip() in ("seii", "seiikuro"):
        $ name = "seii"
        $ prefix = "{shader=green}"
        $ prefix = "{/shader}"

        cur "that's amazing seii"

        jump FUN

    elif name.lower().strip() in ("ren", "dani", "perc", "percival"):
        $ name = "ren"
        $ prefix = "{shader=buge}"
        $ suffix = "{/shader}"

        cur "knew you'd try to come here..."
        cur "hehe... i can bless you with saying something..."
        cur "92"

        jump FUN

    elif name.lower().strip() in ("doom", "inaba", "sanya", "013") or sysname.lower().strip() in ("doom", "sleep"):
        $ name = "doom"
        $ prefix = "{shader=rainbow}"
        $ suffix = "{/shader}"
        $ FUN = True

        cur "oo makiba wa midori ^o^"

    else:
        cur happy "thought it would be [sysname]... haha..."
        cur "well... is it your name though?"
        cur "that's alright dude, at least it's not something bad..."
        cur "is it...?"
        cur "anyways...!"
    
    label pastFUN:
    cur thinking "now i know your name, [name]..."
    cur "soon i'll be saying people like..."
    cur realizing "hey guys! i got a nice friend! their- oh wait."
    cur thinking "your pronouns... mind sharing?"

    jump pronouns_menu
    label intro_pastprns:

    cur looking "got it... so i'll be saying people that-"
    cur smiling "i got a nice friend! [their] name is [name]..."
    cur happy "heheheeheheee... having friends is nice..."
    cur realizing "wait, i didn't even ask you if you want to be one..."
    cur neutral "ahem, sorry... going too way ahead. so..."

    label friend_choice:
    menu:
        cur happy "will you be my friend?"

        "Yes":
            jump yes.local
        "No":
            if FUN:
                cur "sorry i didn't have a joke for this one"
                jump friend_choice

            else:
                cur upset "oh..."
                cur "then... why you're still here and listening to me?"
                cur smile "i'd say its a... choice without choice... heheehehehee..."
                cur upset "stay with me, [name]."
                cur "i don't want to be alone again."
                jump friend_choice

    label yes.local:
        if FUN:
            cur "yes! yes! yes!!!"

        else:
            cur "okay, good...!"
            cur "my first friend! hehheehehehe..."
            cur "i'm sure it's nice to be friends with a cursor cat like me!"
            cur thinking "hmm..."
            cur "maybe i should get more friends... so i could spread the joy!"
            cur happy "spread more 'FUN' to people!"
            cur euphoric "let's call it... a diving... a WEBDiVING!"
            cur "you know.. like we dive in web as looking for people here..."
            cur looking "should we start then?"
    
    jump first_one