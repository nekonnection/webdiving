init python:
    import os

    def get_device_username():
        for env_var in ('USERNAME', 'USER', 'LOGNAME', 'LNAME'):
            name = os.environ.get(env_var)
            if name:
                return name.strip()
        return "hi" # [REVIEW]

##########^^^^^^^^^^^ sysname import ^^^^^^^^^^^###############

# [REVIEW] defaults / variables
default name = "hi"
default sysname = get_device_username()
default pronouns = "they"