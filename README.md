# Command-line Password Generator
#### CS50P Final Week Project
#### Description:

For my project, I have made a simple command-line password generator.
By default, I have made the program generate a password consisting of
all types of characters, uppercase, lowercase, digits, and symbols, of
desired length. Optionl arguments can be passed to the program to refine
the characters used to generate the password. I have used a module
called pyperclip so that the password is automatically copied to the
clipboard.

I have used the argparse module which is the recommended command-line
parsing module in the Python standard library. One positional argument,
an integer is required, the length of the desired password. There are 
four optional arguments that can be passed to the program to tell the
program what type of characters the password needs to composed of (see
boxes below). If the program is run without arguments, the user is
informed that the required password length argument is required, as 
shown below: 

```
usage: project.py [-h] [-d] [-l] [-u] [-s] length
project.py: error: the following arguments are required: length
```
Running with the -h shows the help menu, as shown below:
```
usage: project.py [-h] [-d] [-l] [-u] [-s] length

Generate a password of requested length using the given options.
If no options are given, a password using all options is generated.

positional arguments:
  length         length of password

optional arguments:
  -h, --help     show this help message and exit
  -d, --digits   use digits
  -l, --lower    use lowercase
  -u, --upper    use uppercase
  -s, --symbols  use symbols
  ```

I used the string module to select the letters, numbers, and
symbols used in the password.

I have used an external module called pyperclip to automatically copy
the password to the clipboard for ease of use, and a message
is displayed to inform the user of this.

I have separated the program into three separate functions. The first
to take care of the program arguments, The second is for generating
the password and the last simply copies the password to the clipboard.

I have used the secrets module to generate the password. This module
is recommend to be used in preference to the default pseudo-random
number generator in the random module. The secrets module generates
cryptographically strong random numbers and therefore is more secure
when generating passwords and reset tokens etc.

