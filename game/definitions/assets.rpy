init python:
    import os

    def get_device_username():
        for env_var in ('USERNAME', 'USER', 'LOGNAME', 'LNAME'):
            name = os.environ.get(env_var)
            if name:
                return name.strip()
        return "null"

default name = "john webdiving"
default sysname = get_device_username()
default prefix = ""
default suffix = ""
default FUN = False

default they = "they"
default them = "them"
default their = "their"
default is_are = "are"
default selves = "themselves"