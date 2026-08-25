# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define y = Character("[playername]", default = "Y/N")



# The game starts here.
label start:
"Hello, welcome to my game!"

$ playername = renpy.input("What is your name?", length=10)
$ playername = playername.strip()
if playername == "":
    $ playername = "Y/N"

y 'My name is [playername].'

"Hello [playername]! Have fun!"