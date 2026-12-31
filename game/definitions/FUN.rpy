label FUN:
    menu:
        cur "wanna have some 'FUN'?"

        "Yes":
            $ FUN = True
            cur "who will give me da catnip"
            cur "^_~ ^_~ ^_~ ^_~"

            jump FUNfirst_one

        "No":
            $ FUN = False
            cur "aw, lore is nice too!"
            cur "oo makiba wa midori ^o^"

    jump pastFUN