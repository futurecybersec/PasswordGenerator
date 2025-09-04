from project import arguments, length_check, generate_password, ispunc
import pytest, string, argparse, secrets

def test_arguments(self):
    parser = arguments(['-d'])
    self.assertTrue(parser.digits)

def test_length_check():
    with pytest.raises(SystemExit):
        length_check(7)
    with pytest.raises(SystemExit):
        length_check(101)

def test_generate_characters():
    pass

def test_generate_password():
    pass

def test_ispunc():
    assert ispunc('!') == True
    assert ispunc('"') == True
    assert ispunc('#') == True
    assert ispunc('$') == True
    assert ispunc('%') == True
    assert ispunc('^') == True
    assert ispunc('!"£$%^&*(){}[]') == True
    assert ispunc('a') == False
    assert ispunc('Z') == False
    assert ispunc('dryjdfj') == False
    assert ispunc('tyukfrhgj') == False
    assert ispunc('4567456') == False
    assert ispunc('AAA23456') == False
    assert ispunc('AA467asdA') == False
    assert ispunc('33ZzAAA') == False