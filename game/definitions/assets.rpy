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

## wallpaper changing
init python:
    import os
    import ctypes
    import subprocess

    def get_current_wallpaper():
        try:
            if renpy.windows:
                buf = ctypes.create_unicode_buffer(260)
                ctypes.windll.user32.SystemParametersInfoW(0x0073, 260, buf, 0)
                return buf.value

            elif renpy.macintosh:
                script = 'tell application "System Events" to get picture of current desktop'
                result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
                return result.stdout.strip()
        except Exception:
            pass
        return None

    def apply_wallpaper_file(abs_path):
        if not abs_path or not os.path.exists(abs_path):
            return
        try:
            if renpy.windows:
                ctypes.windll.user32.SystemParametersInfoW(20, 0, abs_path, 3)

            elif renpy.macintosh:
                script = f'tell application "System Events" to tell every desktop to set picture to "{abs_path}"'
                subprocess.run(["osascript", "-e", script])
        except Exception:
            pass

    def set_wallpaper(image_path):
        if not persistent.original_wallpaper:
            current = get_current_wallpaper()
            if current and os.path.exists(current):
                persistent.original_wallpaper = current
                renpy.save_persistent()

        dest_path = os.path.join(config.savedir, "wallpaper.png")
        with renpy.open_file(image_path) as src, open(dest_path, "wb") as dst:
            dst.write(src.read())

        apply_wallpaper_file(os.path.abspath(dest_path))

    def restore_wallpaper():
        if persistent.original_wallpaper:
            apply_wallpaper_file(persistent.original_wallpaper)
            persistent.original_wallpaper = None
            renpy.save_persistent()

    config.quit_callbacks.append(restore_wallpaper)
