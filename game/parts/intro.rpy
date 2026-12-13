label intro:

    $ discord.update(details = "meeting cursor!!")

    cur "dude, for how long this guy have been here already??"
    cur "did anyone even try to wake them up?? it's been like a day??"
    cur "i guess everything is up to me. always me, cmon..."
    cur "FINEE. i'll do it. just because i'm the hero here, haha..."
    cur "ayy... hello dude?? are you alive??"
    cur "..."
    cur "heey! hello!! there you are."
    cur "do you even hear me? i've been calling you for 5 minutes already."
    cur "or maybe even more, i don't have clocks here. haha."
    cur "took you long enough to wake up anyway... that's alright though."
    cur "i sleep even more than that. especially after-"
    cur "something that isn't your business...!"
    cur "haha... almost spilled something important to the Big Lore!!"
    cur "how unfortunateee!!!!!!!! okay, that's enough."
    cur "i'm moving on again. didn't even ask your name..."
    cur "not like i wanted to anyway. but sure, that's more for me to ask..."
    cur "i LOOOVE asking questions. kinda. or not, who knows!"
    cur "so tell me, what's your name?"

    label name_choose:
    $ discord.update(state = "choosing the name..")
    $ name = renpy.input("who are you?", default=name)

    if name.lower().strip() == sysname.lower():
        $ discord.update(state = f"HELLO, {sysname.upper()}!!")

        cur "i know. it was pretty obvious that you're [sysname]."
        cur "surprising that you don't use any other names..."
        cur "or you just used the one you usually use, who knows..."
        cur "not like i'm capable of knowing that much, am i?"
        cur "haha... am i?"

    elif name.lower().strip() in ("cursor", "cur", "214"):
        cur "VERYYY FUNNY JOKE, [sysname.upper()]!!"
        cur "that's MY name. not yours."
        cur "i'm the ONE and ONLY cursor here."
        cur "always was and always will be."
        cur "you understood me? yeah? good."
        cur "so. what's your REAL name?"

        jump name_choose

    elif name.lower().strip() in ("despair", "despa"):
        cur "..."
        cur "are you SURE it's your name?"
        cur "any other way. i... i wont let you use it."
        cur "it's not yours. at least for me. for this game."
        cur "and my heart... so..."
        cur "how about you choose another name, haha."

        jump name_choose

    elif name.lower().strip() in ("nikku", "meatchan", "meat chan", "meat"):
        cur "such an interesting name... for you."
        cur "but... i'm afraid that it isn't your name...!"
        cur "haha... but guess what? i know what you're trying to do..."
        cur "she will be here soon though. i'll think if i should tell her about this situation..."
        cur "you know how... nikku is. you either getting spared or... haha."
        cur "anyways! what's your REAL name, [sysname]?"

        jump name_choose

    elif name.lower().strip() in ("???", "xxx"):
        $ discord.update(state = "???")

        cur "what the fuck. now how did you know about this one..."
        cur "i have no words, [sysname]. that's... interesting."
        cur "where are you getting that information from."
        cur "i won't even tell you who's name is it but..."
        cur "you surely know anyway... if you don't then it's not your business anyway."
        cur "choose something else. go."

        jump name_choose

    elif sysname.lower().strip() in ("ilovemizukiakiyama") or name.lower().strip() in ("seii", "seiikuro"):
        $ name = "seiikuro"
        $ prefix = "{shader=alien}"
        $ suffix = "{/shader}"

        cur "yoo! isn't that my best friend!! hello there!!"
        cur "i'm glad you decided to visit me, haha..."
        cur "or how i'd say... that's amazing seii!"
        cur "hehe... hope you'll get 'FUN' while listening to my humble story!!"
        cur "or watching... or participating... you'll see which way it is."
        cur "and you'll meet despair later... i guess!"

        jump FUN

    elif name.lower().strip() in ("poetic", "percival"):
        $ name = "poetic"
        $ prefix = "{shader=buge}"
        $ suffix = "{/shader}"

        cur "hey, cutie..."
        cur "it's nice to see you here."
        cur "i'm sure you came here because you missed a certain someone... or just wanted to try this out."
        cur "hope this will be good enough for you... well. i know you'd like anything i do."
        cur "i'm just having expectations from myself. big ones. so i want to give everything i can."
        cur "especially for you. you'd probably do the same..."
        cur "so... i hope you'll have fun! a lot of fun..."
        cur "i love you."

        jump FUN

    elif name.lower().strip() in ("awaredofcats"):
        $ name = "katie"
        $ prefix = "{shader=cats}"
        $ suffix = "{/shader}"

        cur "hello there!! i remember you!!"
        cur "you got me some stuff i wear, didn't you??"
        cur "how do people call this... ummm..."
        cur "designer...? you're my designer, right?"
        cur "well, one of them. my creator was here too..."
        cur "but anyways... was nice to meet you, [name]!"
        cur "i hope you'll like being my friend, haha..."
        cur "have 'FUN', as they say!!"

        jump FUN

    elif name.lower().strip() in ("epsilon") or sysname.lower().strip() in ("doom", "sleep"):
        $ name = "epsilon"
        $ prefix = "{shader=rainbow}"
        $ suffix = "{/shader}"
        
        cur "do i really have to say something here..."
        cur "it's basically talking to myself."
        cur "i'm doing it everyday anyway so..."
        cur "oo makiba wa midori ^o^"

        jump FUN

    else:
        cur "interesting!! don't think i've heard that name before."
        cur "but that's the fun! new people for me to remember..."
        cur "and gather information... mm..."
        cur "we didn't meet before, right?"
        cur "right, [sysname]? haha.."
        cur "okay, i have to stop scaring you like that."
        cur "hehe... [sysname]."
    
    label pastFUN:
    $ discord.update(state = f"howdy, {name}!!")

    cur "anyways!! nice to meet you, [name]!!"
    cur "though i still prefer saying [sysname]..."
    cur "hehe.. i'll try to call you that name though."
    cur "let's try... i'm gonna practice!!"
    cur "i would say to people something like..."
    cur "HEY!! i got a nice friend!! their- wait."
    cur "your pronouns... i forgot to ask, haha!"
    cur "you might guess what's the next question now..."

    $ discord.update(state = "choosing pronouns..")

    jump pronouns_menu
    label intro_pastprns:
    $ discord.update(state = "i'm glad you're my friend")

    cur "here we go!! i would say something like..."
    cur "i got a nice friend!! [their] name is [name]!!"
    cur "i think that's good enough..."
    cur "amazing!! aren't we nice friends, huh!??"
    cur "surely everyone would want a friend like me!!"
    cur "mm... i think i'm forgetting something..."
    cur "ooohh rightt!! i didn't ask if you wanted to be one, haha..."
    cur "sure, alright. i'll give you that choice. but think wisely."
    cur "think REAALLLYY wisely. time goes... now."

    $ discord.update(state = "will you be my friend?")

    label friend_choice:
    menu:
        cur happy "will you be my friend?"

        "Yes":
            $ discord.update(state = "i knew i can rely on you.")

            cur "AMAZING!!!!!! the right answer!!"
            cur "consider yourself lucky, because you have me now!!"
            cur "a cursor cat!! that's kinda rare here..."
            cur "i'm like... 214th cursor cat!! for some reason they count every..."
            cur "but that means you get an unique number!!"
            cur "i would tell more but i'm not really talking about myself much..."
            cur "maybe when you'll get my trust, haha!!"

        "No":
            $ discord.update(state = f"do you have a choice, {name}?")

            cur "oh... well..."
            cur "not like i could've stopped you from answering that."
            cur "but... did you really think that i'll really give you a choice like this?"
            cur "very... very interesting. and very naive!!"
            cur "you don't have a choice. at least in this."
            cur "so please... think about this again and pick the right answer."
            jump friend_choice

    $ discord.update(state = "getting on adventure!")
    
    cur "anyways... it's getting a bit boring in here."
    cur "maybe we should... go on some ADVENTURES!!"
    cur "since i want more friends... it might help for sure!!"
    cur "i could spread the joy!! spread more 'FUN' to people!!"
    cur "or we both, i suppose... if you want to."
    cur "let's... name it!! so it would be more successful!!"
    cur "i'd say... a diving!! a WEBDiVING!!"
    cur "you know... like we dive in web, haha..."
    cur "well, we should get to the web first..."
    cur "are you ready!?? i will show you the path now."

    jump first_one