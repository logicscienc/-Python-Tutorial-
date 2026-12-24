# we install pyjokes using pip install pyjokes and this helps us to get jokes from the pyjokes library.
# pip: pip is a package manager for python that allows you to install and manage additional libraries and dependencies that are not included in the standard library.
import pyjokes

print("Printing Jokes......")
joke = pyjokes.get_joke()
print(joke)