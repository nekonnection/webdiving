label intro:

    $ discord.update(details = "meeting cursor!!")

    cur "hi"

    # hi sv make the name unknown before this line

    $ cursor.name = "cursor"
    
    cur "welp, i'm cursor. the 214th cursor cat!! ^_~"
    cur "we are quite too easy to notice, probably..."
    cur "i mean obviously, since we're a rare species kinda."
    cur "but i'm quite more special, haha... ^_~"
    diver "are you... a guy or...?"
    cur "oh yeah, you don't know my pronouns... [cursor.they] is okay."
    cur "but i want to know other thing..."
    cur "since i told you my name, i want you to share that too..."
    cur "so we're equal, hehe."
    cur "anyways... >.>"

    label name_choose:
    $ discord.update(state = "choosing the name..")
    $ name = renpy.input("who are you?", default=name)

    if name.lower().strip() == sysname.lower():
        $ discord.update(state = f"HELLO, {sysname.upper()}!!")

        cur "OHH YEAHH, i know you!! [sysname]..."
        cur "i remember sending you some files!!"
        cur "you don't remember, huh?? well..."
        cur "check your desktop?? i remember it was there."
        cur "hehe... do you like it?"
        cur "mm, just a gift from me!! ^_~"

    elif name.lower().strip() in ("cursor", "cur", "214"):
        cur "CURSOR!! THAT'S ME!!"
        cur "hehe.. did you really think i would let you choose this name?"
        cur "nope, [sysname]!! it's mine!! i'm the one and only cursor!!"
        cur "maybe think a bit more about it? i'll give you a chance to choose something else."
        cur "think VEEERRYY wisely!!"

        jump name_choose

    elif name.lower().strip() in ("despair", "despa"):
        cur "haha, wow..."
        cur "i don't even know how you got that name."
        cur "probably searched for [despair.them] somewhere, mm?"
        cur "BUUUUT...! any other way, you're not using this name."
        cur "i'm setting rules here, am i?"
        cur "you're turning back and choosing another name. that's it."

        jump name_choose

    elif name.lower().strip() in ("nikku", "meatchan", "meat chan", "meat"):
        cur "mm, what an interesting name!!"
        cur "almost like... unique!! haha..."
        cur "and you're not using it. it's not yours."
        cur "you probably know who owns it, don't you?"
        cur "won't believe that you used it without knowing about [nikku.them]."
        cur "get another name, that would be easy, hmm??"

        jump name_choose

    elif name.lower().strip() in ("kuroneko"):
        cur "that's... nice. good name."
        cur "you know the deal, hm??"
        cur "choose another name, buddy!! ^_~"
        cur "just be glad that i'm not telling [nikku.them]!!"

        jump name_choose

    elif name.lower().strip() in ("???", "xxx"):
        $ discord.update(state = "???")

        cur "oh? that's something new."
        cur "but you know... i like that name a bit too much to let you use it."
        cur "i'll save it for something better."
        cur "choose something else, hehe..."
        cur "think WISELY!!"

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
    cur "i'm sure you glad to know someone like me!!"

    if name.lower().strip() != sysname.lower(): # idk how it works dude
        cur "even though i'm sure your name was [sysname]..."
        cur "hmm... i'm even used to saying it. weird."
        cur "well, don't blame me if i call you it again, haha!"
        cur "actually... i probably should practice."
        cur "i keep forgetting stuff so if i talk about that more..."
        cur "probably i would remember!! who knows..."
        cur "not like i have other options, right??"
        cur "anyways... T.T"

    else:
        cur "hmm... that's actually my first time meeting someone like this."
        cur "others would probably ask who are you, since..."
        cur "you're not from here, right? so..."
        cur "i should try to practice... um."
        cur "introducing you, haha!!"
        cur "i'm not really social, so... i need to. T.T"

    cur "i would... say um.. something like..."
    cur "oh guys!! that's my new friend!! [dive.their] name is [name]..."
    cur "hm. somehow it doesn't feel right to me."
    cur "OHHH YEAHH! i forgot to ask you for pronouns..."
    cur "amnesia getting really bad lately!! anyways..."

    $ discord.update(state = "choosing pronouns..")

    jump pronouns_menu
    label intro_pastprns:
    $ discord.update(state = "i'm glad you're my friend")

    cur "hmm..."
    cur "'[dive.their] name is [name]'..."
    cur "alright, this sounds okay to me..."
    cur "so... what are we doing now?"
    cur "i keep feeling like there's more questions i forgot to ask."
    cur "..."
    cur "friend... you didn't tell me if you want to be one."
    cur "WELL!! let's fix that, then!!"
    cur "ahem...!! so, [name]..."

    $ discord.update(state = "will you be my friend?")

    label friend_choice:
    menu:
        cur "will you be my friend?"

        "Yes":
            $ discord.update(state = "i knew i can rely on you.")

            cur "good. that's... what i expected."
            cur "SOOO!! since you're a good friend of mine..."
            cur "you're technically lucky!! cursor cats are... kinda rare."
            cur "especially with all these numbers... you got a special one!!"
            cur "214th cutest cursor cat EVER!! hehe... ^_^"
            cur "people say that cursor cats actually bring luck, so we'll see."

        "No":
            $ discord.update(state = f"do you have a choice, {name}?")

            cur "oh. didn't think that you actually will choose this one..."
            cur "hm... probably i should've thought more about this question."
            cur "anyways..."
            cur "why did you think that you really have a choice, [sysname]?"
            cur "why did you think that you can choose anything in this world?"
            cur "you are here only because i let you. you wouldn't be here if i..."
            cur "okay. just... pick the right option, [sysname]."

            jump friend_choice

    $ discord.update(state = "getting on adventure!")
    
    cur "mm... anyways!! i'm getting a bit bored."
    cur "yapping about this all is kinda tiring, you know..."
    cur "maybe if there were more people!! if only..."
    cur "we can get some right? you would help me getting them..."
    cur "i'd ask you but.. i know that you don't really have freedom of speech here."
    cur "so let's just start with the base first."
    cur "we're going on adventures!! to find more people!! more friends!! ^_^"
    cur "to spread... the joy!! spread the 'FUN'!!!!!"
    cur "adventure... sounds too boring, don't you think??"
    cur "i want to name it... name it something cool!!"
    cur "i'd say... a diving!! a WEBDIVING!!"
    cur "since i know one place where you can find A LOT of people!!"
    cur "you probably know the web, right??"
    cur "i'm sure you have that in your world but not... in that way we do."
    cur "ANYWAYS!! i'll show it to you then!! you'll like it, maybe!"
    cur "you ready!?? i'll lead the way, hehe!! ^_~"

    jump first_one