define cur = Character("cursor.name", 
    who_textshader="rainbow",
    who_color="#fff",
    image="cur",
    voice_tag="cur",
    dynamic=True
)

default cursor = pron.Person(name="???", gender=pron.MALEGENDER)

define despa = Character("despair.name",
    who_textshader="despaired",
    who_color="#fff",
    image="despa",
    voice_tag="despa",
    dynamic=True
)

default despair = pron.Person(name="???", gender=pron.MALEGENDER)

define meat = Character("nikku.name",
    who_textshader="meat",
    who_color="#fff",
    image="nikku",
    voice_tag="nikku",
    dynamic=True
)

default nikku = pron.Person(name="???", gender=pron.FEMALEGENDER)

define kuro = Character("kuroneko",
    who_textshader="kuroneko",
    who_color="#fff",
    image="kuroneko",
    voice_tag="kuroneko"
)

define xxx = Character("???",
    who_color="#fff",
    image="who",
    voice_tag="who"
)

define md = Character("MAYDAY",
    who_textshader="md",
    who_color="#fff",
    image="mayday",
    voice_tag="mayday"
)

define diver = Character("[name]",
    who_color="#fff",
    dynamic=True,
    who_prefix="[prefix]",
    who_suffix="[suffix]"
)

default dive = pron.Person(name=name, gender=pron.NEUTRALGENDER)