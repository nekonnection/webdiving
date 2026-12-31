label first_one:

    $ discord.set(details = "going on adventure!!",
                state = "heading to the web..")

    "it's been 30 minutes already... is the web that far away?"
    cur "so... we've been walking for a while."
    cur "i'd like to talk to you... it's getting quite boring in silence."
    cur "don't think that you can directly talk to me..."
    cur "and by you i mean the REAL you. the diver."
    cur "maybe someday i'll get the chance to talk to you."
    cur "but for now you can ask me something i give..."
    cur "few topics i have prepared..."
    cur "something i think you'd like to know. about me or this place..."
    cur "or someone else."

    $ discord.update(state = "questioning cursor..")

label question:
    menu:

        # [TODO: code] maybe make another line if a question was asked already
        cur "so... what you'd like to know?"

        # [TODO: lore] add more questions, idk

        "who or what are you??":
            cur "haha... good one. let me think..."
            cur "..."
            cur "well, i'm [cur]! ^_~"
            cur "a cursor cat, obviously..."
            cur "you see... being a cursor cat is rare."
            cur "usually there's just cats... not cursor ones, haha!"
            cur "and i'm 214th cursor cat in this life!! pretty unique..."
            cur "we all have like... the number on our shoulder, i guess.."
            cur "i'm not gonna show you it though. i think i can have my own secrets, don't i?"
            cur "since we're getting into my species... sure, i'll tell you more."
            cur "visually you can tell that it's a cursor cat by... some features."
            cur "like the ears! they're obviously... cursor shaped!!"
            cur "and tail... the same thing as ears. i think you got the logic."
            cur "lemme think if there's something else..."
            cur "oh right!! the thing on our back... i don't know how it's called but it looks cool!"
            cur "i think that's all for basic recognition..."
            cur "..."
            cur "well... about my wings. they're not common in species."
            cur "actually... only i have them. others are either without them or with fake ones.."
            cur "mm... you'll understand why later. everything comes with time, haha!"
            cur "anyways... i don't think i have anything else to say, hehe!!"

            jump question

        "do you have any more friends?":
            cur "hmm, in fact, i do! a few..."
            cur "for example, nikku! she's a doc and well... helps me sometimes..."
            cur "especially when everything goes, haha... insane for me."
            cur "i should make you guys meet sometime! she might look scary though, hehe..."
            cur "..."
            cur "to be honest she's only friend of mine right now, haha..."
            cur "..."
            cur "i had a best friend before too. like 6 years ago maybe? i don't keep up with time."
            cur "oh, despair... he was like a brother to me, specifically older one."
            cur "after some... situation he disappeared. can't find him since then..."
            cur "we should try to find him later... haha, you give me some hope that he would come back."
            diver "i'm sure he will"
            cur "haha, we'll see!"
            cur "don't think i have anything else to say about my friends."

            jump question

        "where did you come from?":
            cur "...?"
            cur "i don't understand your question."
            cur "i was born here and... nothing else actually. i was born in the web like a normal cursor cat."
            cur "even if i don't remember my parents. sigh..."
            cur "alright, this question is stupid. i have nothing to say about it."
            cur "i... don't miss my parents. don't ask about them."

            jump question

        "how many cursor cats is there?":
            cur "well.. i'm not really sure. i think i was the last one.. or..."
            cur "or maybe around 500 cursor cats.. i guess so."
            cur "someday i'll tell you something important but not... now. not yet."
            cur "i'd tell you right now but.. i'm not ready for that being revealed."
            cur "haha.. you know.. everyone has their secrets.."
            cur "so.. yeah.. i guess that answers your question?"
            diver "actually i have something else on this topic.. but yeah you're not good at hiding stuff."
            diver "where do you even find cursor cats?"
            cur "the web, obviously.. or they just roam in tech.. preferably computers, since you know.."
            cur "cursor.. cats. i mean i would prefer living in a computer. mmm..."

            if renpy.variant("pc") and not renpy.android:
                cur "maybe you could spare me yours? look out.."

                $ set_wallpaper("images/placeholder.jpg")

                cur "i like your wallpapers."
                cur "don't you think it's cute? the wallpapers i mean..."
                cur "hehe.. alright, alright.. there."

                $ restore_wallpaper()

                cur "just wanted to scare you. that's all..."
                cur "..."

            else:
                cur "not like you have one anyway.."
                cur "if you did i probably would live there, who knows..."

            jump question

        
        # [TODO: code] change this if question was asked already
        "nothing, i'm good.":
            cur "welp, alright then..."
            cur "thought you'd be a curious one."
            cur "that's alright, [name]... that's alright..."
            cur "i'll talk to someone else.. they were here for a while though.."
            diver "who are you talking about? i didn't notice anyone."
            cur "i thought you'd notice... why are you looking at me like that."
            diver "there's... no one here. are you okay? do you need some rest?"
            cur "he's right here, dude... i'm a bit confused now."
            diver "we should take a break probably then... you seem... tired, i suppose."
            cur "..."
            cur "i see now... i'm... i'm sorry for scaring you, haha."
            diver "huh? did you... understand what is it? will you tell me??"
            cur "will explain later, when the time comes. i don't think i'm ready to tell you right now."
            diver "i... alright, i will wait."
            "i think i know already. it was pretty obvious... he didn't seem stable."
            cur "sigh... let me calm down for a bit."
            cur "..."

    $ discord.update(state = "heading to the web..")
    
    cur "let's go now... we're getting close."
    cur "hope it goes well, haha!! i didn't forget anything this time, hopefully!"
    cur "last time i was there my head was... um. i don't remember actually."
    cur "it was bad though, haha! but i hope it goes better than this..."
    cur "aaaalright!! this door... leads to the web. wait a second."
    cur "i... i don't feel well. give me a minute... i'll catch you up."
    diver "okay, i'll... wait behind the door."
    "..."
    "it's been a while. is he coming? should i check-"
    cur "..."
    cur "i'm back... haha see... i forgot something again..."
    diver "are you... okay?? you seem a bit off... cursor?"
    cur "lets.. move. i think i'm good... am i...?"
    diver "wait...! there's-"
    cur "ow..."
    diver "a pebble... are you okay??"
    "he doesn't move, that's... fucking amazing."
    "i wonder if... there's like a hospital nearby... it's the web, isn't it?"
    "wait, he probably got a phone. i can check the contacts in case i see something useful..."
    "..."
    "uhh... i don't think i'll understand anything by these names..."
    "oh fuck, someone is calling... i can't even wake him up, dude..."

    menu:
        "what the FUCK do i do??"

        "answer":
            "i'll... answer. and just listen..."

            $ discord.set(details = "meeting nikku!!")

            meat "Cursor. You've skipped your appointment."
            meat "You know what happens if you do, right?"
            "oh fuck... is it his... doc?? do i tell them about this..."
            meat "Don't be silent now, boy. Tell me what's going on."
            meat "Or, how I can guess... You're not him, are you?"
            "oh fuck."
            diver "um... yeah... hello."
            meat "I'm listening."
            diver "so we've been going to the web and-"
            meat "Of course he would go there. Sigh. What's next?"
            diver "he kinda... got unwell and i waited for him behind the door, i suppose..."
            diver "after he came back he was... weird i'd say. cursor wanted to go so... he went and slipped on a pebble..."
            diver "i tried to wake him up but yeah... he doesn't..."
            meat "I see. Did he... tell about his condition? Anything?"
            diver "not really... only thing i noticed that cursor sees someone else besides me..."
            meat "Oh... That's. Not that bad. Not yet."
            diver "he's... schizophrenic, isn't he? i could've guessed."
            meat "I can't talk about that. You know."
            meat "Wait for me, I'll be there soon."
            "how long is soon though..."
            diver "i guess it will be a while..."
            meat "I'm not that slow."
            diver "oh... hello..."

            $ nikku.name = "nikku"

            meat "Greetings. I'm... Nikku. Mostly a doc, but for Cursor a friend too."
            meat "Trying to save that guy and stuff... You?"
            diver "well um... i'm [name].. apparently cursor's friend..."
            meat "You're new here, aren't you?"
            diver "yeaaahh... i have no idea how i got here..."
            meat "Let's discuss that later."

        "ignore":
            "i'm too scared to answer..."
            "don't think anything will happen if i just won't answer..."
            "..."
            "i'll just wait until he wakes up... nothing will happen, right?"

            $ discord.set(details = "meeting nikku!!")

            meat "There you are."
            diver "w.. what?"
            meat "Cursor. He's..."
            diver "he slipped on a pebble... that's... a long story."
            meat "Tell me. I need to know context before I do anything..."
            diver "so we we're going to the web, because he wanted to get... fun, i guess."
            diver "and before entering the door cursor told me to go without him and he will catch up"
            diver "i just waited behind the door... after a while he came back but was... a bit weird."
            meat "Weird in what way?"
            diver "he was moving weirdly, talking weirdly, basically like.. um... like he's sleepy or something..."
            meat "Oh. I see. It's... not sleepy. You see... that little guy was addicted before."
            meat "And lately he started skipping his appointments... You may guess what's going on now."
            diver "he used something..."
            meat "Right. I can't blame him though. Will everything that's going on..."
            diver "...?"
            meat "I can't tell you. He will if he wants to."
            meat "Just know... He might be a bit... selfless sometimes. Or the opposite."

            $ nikku.name = "nikku"
            
            meat "I'm.. Nikku. Probably his doc..."

    $ discord.update(state = "heading to the hospital..")
    
    meat "Now... I'll need your help. We have to bring him to the hospital."
    meat "Not like it's far away, but Cursor is.. heavy enough."
    diver "alright..."
    diver "cursor.. wait a bit... you'll be alright."

    jump first_two