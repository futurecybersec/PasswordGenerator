import sys, argparse, string, secrets, pyperclip

def main():
    # Make a call to the arguments function. Generate password using arguments
    # Display password along with length and copied to clipboard message
    options = arguments(sys.argv[1:])
    length = options.length
    length_check(length)
    password = generate_characters(options, length)
    print(f'password of length {length}: {password} (copied to clipboard)')
    pyperclip.copy(password)
    
def arguments(args):
    # Parse the command-line arguments
    des = 'Generate a password of requested length using the given options. \
            If no options are given, a password using all options is generated. \
            Password length must be at least 8 characters.'
    parser = argparse.ArgumentParser(description=des)
    parser.add_argument('length', type=int, help='length of password')
    parser.add_argument('-d', '--digits', help='use digits', action='store_true')
    parser.add_argument('-l', '--lower', help='use lowercase', action='store_true')
    parser.add_argument('-u', '--upper', help='use uppercase', action='store_true')
    parser.add_argument('-s', '--symbols', help='use symbols', action='store_true')
    return parser.parse_args(args)

def length_check(length):
    if length < 8:
        sys.exit('Password must be 8 characters or more!')
    if length > 100:
        sys.exit('Password must be 100 characters or fewer!')

def generate_characters(options, length):
    # Generate the characters to be used in password
    # Call generate_password function to generate password
    characters = ''
    default = string.digits + string.ascii_lowercase + string.ascii_uppercase + string.punctuation
    if options.digits and options.lower and options.upper and options.symbols:
        password = generate_pass_default(length, default)
        return password
    
    if options.digits:
        characters += string.digits
    if options.lower:
        characters += string.ascii_lowercase
    if options.upper:
        characters += string.ascii_uppercase
    if options.symbols:
        characters += string.punctuation
    if characters:
        password = generate_password(length, characters, options)
    else:
        password = generate_pass_default(length, default)
    return password

def generate_password(length, string, options):
    # Generate password according to string and ensure each password contains the required chars
    if options.digits and options.upper and options.lower:
        print('digits, uppercase, lowercase')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.islower() for c in password)
                    and any(c.isupper() for c in password)
                    and any(c.isdigit() for c in password)):
                break
    
    elif options.digits and options.upper and options.symbols:
        print('digits, uppercase, symbols')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isdigit() for c in password)
                    and any(c.isupper() for c in password)
                    and ispunc(password)):
                break
    
    elif options.digits and options.lower and options.symbols:
        print('digits, lowercase, symbols')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isdigit() for c in password)
                    and any(c.islower() for c in password)
                    and ispunc(password)):
                break
    
    elif options.upper and options.lower and options.symbols:
        print('uppercase, lowercase, symbols')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isupper() for c in password)
                    and any(c.islower() for c in password)
                    and ispunc(password)):
                break
    
    elif options.digits and options.lower:
        print('digits and lower: ')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isdigit() for c in password)
                    and any(c.islower() for c in password)):
                break
    
    elif options.digits and options.upper:
        print('digits and upper: ')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isdigit() for c in password)
                    and any(c.isupper() for c in password)):
                break

    elif options.digits and options.symbols:
        print('digits and symbols: ')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isdigit() for c in password)
                    and ispunc(password)):
                break
    
    elif options.lower and options.upper:
        print('lower and upper: ')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.islower() for c in password)
                    and any(c.isupper() for c in password)):
                break
    
    elif options.upper and options.symbols:
        print('upper and symbols: ')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.isupper() for c in password)
                    and ispunc(password)):
                break
    
    elif options.lower and options.symbols:
        print('lower and symbols: ')
        while True:
            password = ''.join(secrets.choice(string) for i in range(length))
            if (any(c.islower() for c in password)
                    and ispunc(password)):
                break
    
    elif options.digits or options.upper or options.lower or options.symbols:
        print('single')
        password = ''.join(secrets.choice(string) for i in range(length))
        

    return password

def generate_pass_default(length, string):
    # Generate password using all chars
    print('all characters')
    while True:
        password = ''.join(secrets.choice(string) for i in range(length))
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)
                and ispunc(password)):
            break
    return password

def ispunc(password):
    # Function to check presence of at least one symbol
    symbols = string.punctuation
    for i in symbols:
        if i in password:
            return True
    return False


if __name__ == "__main__":
    main()