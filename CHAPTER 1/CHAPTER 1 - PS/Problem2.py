# Install an external module and use it to perform an operation of your intrest.

# we have two kinda modules in python, one is built-in modules and the other is external modules. Built-in modules are those that come pre-installed with python, while external modules are those that need to be installed separately using pip or other package managers.

import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("Hey i'm good")
engine.runAndWait()