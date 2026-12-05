import sys, itertools
sys.setrecursionlimit(10000)

buttons = [ s.strip('[]') for s in open(sys.argv[1],).readline().strip().split(' ') ]

def press(screen, button):
    if len(button) == 1 and '0' < button <= '9':
        if screen == '0': screen = button
        else: screen += button
    elif button[0] == '*':  screen = str(int(screen) * int(button[1:]))
    elif button[0] == '/':  screen = str(int(screen) // int(button[1:]))
    elif "->" in button:    screen = screen.replace(*button.split('->'))
    elif button == "oct":   screen = oct(int(screen))[2:]
    elif button == "bksp":  screen = screen[:-1] if len(screen) > 1 else '0'
    return screen

def find_nums(screen, depth, part):
    res.add(int(screen))
    if part == 1 and depth == 0: return
    for i in range(len(buttons)):
        nscreen = press(screen, buttons[i])
        if          part == 1 and nscreen != screen: find_nums(nscreen, depth - 1, part)
        elif len(nscreen) < 5 and nscreen != screen and int(nscreen) not in res:
            find_nums(nscreen, depth, part)

for param in ((1, '0', 3), (2, '0', 0)):
    res = set()
    find_nums(param[1], param[2], int(param[0]))
    print(f"p{param[0]}:", sum(res))

