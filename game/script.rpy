init python:
    import os

    def get_device_username():
        for env_var in ('USERNAME', 'USER', 'LOGNAME', 'LNAME'):
            name = os.environ.get(env_var)
            if name:
                return name.strip()
        return "hi"

default name = "hi"
default sysname = get_device_username()

define cur = Character('cursor')

label start:

    # name test, not doing more today

    cur "hey there, [sysname]..."

    return