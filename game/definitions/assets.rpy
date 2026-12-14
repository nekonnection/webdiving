## os name import
init python:
    import os

    def get_device_username():
        for env_var in ('USERNAME', 'USER', 'LOGNAME', 'LNAME'):
            name = os.environ.get(env_var)
            if name:
                return name.strip()
        return "null"

# variables
default FUN = False

# character defaults
default name = "john webdiving" # might change someday 
default sysname = get_device_username() # for FUN reasons
default prefix = ""
default suffix = ""

# pronouns
default they = "they"
default them = "them"
default their = "their"
default is_are = "are"
default selves = "themselves"