import pygame
import random

# pygame initialization
pygame.init()
clock = pygame.time.Clock()

# variables for width and height of window
WINDOW_WIDTH = 665
WINDOW_HEIGHT = 1000
IMAGE_SCALE_X = 130
IMAGE_SCALE_Y = 130

# prepare messages
pygame.font.init()
font = pygame.font.SysFont("Ubuntu Mono Bold", 50)

#help0 = comic30.render("Press ESC to quit", True, (72, 209, 204))
#help1 = comic30.render("Press on the order to start the order", True, (72, 209, 204))
#help2 = comic30.render("Press ENTER to return the order to the customer", True, (72, 209, 204))
#welcome = comic50.render("Welcome to the Cozy Cafe!", True, (72,209,204))
#welcome1 = comic50.render("Prepare the orders correctly to get the most money and win!", True, (72,209,204))

# making an array of food options and customers

backgrounds = ["cafe", "kitchen"]

# images dictionaries
cafe_images = {"cafe": pygame.image.load("images/background_cafe.png")}

customers_image= {"customer1": pygame.image.load("images/customer1.png"),
                "customer2":pygame.image.load("images/customer2.png"),
                "customer3":pygame.image.load("images/customer3.png")                                                }
# data library
data = {"customer_x": -100,
        "customer_y": 470,
        "customer_dx": 5,
        "customer_id": 1,
        "max_customers": 5,
        "mode": "start",
        "score": 0,
        "show_cream": False,
        "show_bubble": False,
        "show_coin": False,
        "customer_state": "entering",
        }
customer_order = []
player_order = []
ingredients = ["mug", "coffee", "cream", "milk", "hazelnut", "mocha", "vanilla", "sugar"]
menu = ["croissant", "donut", "egg_sandwich", "regular_sandwich"]

# background prep

buttons = ["start", "help", "arrow", "arrow1", "arrow2", "arrow3",
 "coffee", "mug", "cream", "milk", "hazelnut", "mocha", "vanilla", "sugar",
 "croissant", "donut", "egg_sandwich", "regular_sandwich"]

digit_images = {
    "0": pygame.image.load("images/0.png"),
    "1": pygame.image.load("images/1.png"),
    "2": pygame.image.load("images/2.png"),
    "3": pygame.image.load("images/3.png"),
    "4": pygame.image.load("images/4.png"),
    "5": pygame.image.load("images/5.png"),
    "6": pygame.image.load("images/6.png"),
    "7": pygame.image.load("images/7.png"),
    "8": pygame.image.load("images/8.png"),
    "9": pygame.image.load("images/9.png"),
}

button_images = {
    "start": pygame.transform.scale(pygame.image.load("images/start_button.png"), (300, 124)),
    "help": pygame.transform.scale(pygame.image.load("images/help_button.png"), (300,118)),
    "arrow": pygame.transform.flip(pygame.transform.scale(pygame.image.load("images/arrow_button.JPEG"), (100, 100)), 1, 0),
    "arrow1": pygame.transform.scale(pygame.image.load("images/arrow_button.JPEG"), (100, 100)),
    "arrow2": pygame.transform.flip(pygame.transform.scale(pygame.image.load("images/arrow_button.JPEG"), (100, 100)), 1,0),
    "arrow3": pygame.transform.rotate(pygame.transform.scale(pygame.image.load("images/arrow_button.JPEG"), (50, 50)), 90),
    "coffee": pygame.image.load("images/machine.png"),
    "mug": pygame.image.load("images/coffee_mug.png"),
    "cream": pygame.image.load("images/cream.png"),
    "milk": pygame.image.load("images/milk.png"),
    "hazelnut": pygame.image.load("images/hazelnut.png"),
    "mocha": pygame.image.load("images/mocha.png"),
    "vanilla": pygame.image.load("images/vanilla.png"),
    "sugar": pygame.image.load("images/sugar.png"),
    "croissant": pygame.image.load("images/croissant.png"),
    "donut": pygame.image.load(random.choice(["images/donut0.png",
                                                  "images/donut1.png",
                                                  "images/donut2.png",
                                                  "images/donut3.png"])),
    "egg_sandwich": pygame.image.load("images/egg_sandwich.png"),
    "regular_sandwich": pygame.image.load("images/regular_sandwich.png")
    }
button_positions = {
    "start": (190, 300),
    "help": (190, 450),
    "arrow": (0,900),
    "arrow1": (566, 900),
    "arrow2": (0, 900),
    "arrow3": (470, 790),
    "coffee": (70,385),
    "mug": (280, 250),
    "cream": (380, 190),
    "milk": (450, 205),
    "hazelnut": (430,350 ),
    "mocha": (480, 350),
    "vanilla": (530, 350),
    "sugar": (37, 810),
    "croissant": (10, 800),
    "donut": (350, 780),
    "egg_sandwich": (120, 780),
    "regular_sandwich": (250, 790)
}
button_modes = {
    "start": "start",
    "help": "start",
    "arrow": "help",
    "arrow1": "game_cafe",
    "arrow2":"game_kitchen",
    "arrow3": "game_cafe",
    "coffee": "game_kitchen",
    "mug": "game_kitchen",
    "cream": "game_kitchen",
    "milk": "game_kitchen",
    "hazelnut": "game_kitchen",
    "mocha": "game_kitchen",
    "vanilla": "game_kitchen",
    "sugar": "game_kitchen",
    "croissant": "game_cafe",
    "donut": "game_cafe",
    "egg_sandwich": "game_cafe",
    "regular_sandwich": "game_cafe"
}

order_images = {"coffee": pygame.image.load("images/mug.png"),
    "cream": pygame.image.load("images/cream.png"),
    "milk": pygame.image.load("images/milk.png"),
    "hazelnut": pygame.image.load("images/hazelnut.png"),
    "mocha": pygame.image.load("images/mocha.png"),
    "vanilla": pygame.image.load("images/vanilla.png"),
    "sugar": pygame.image.load("images/sugar.png"),
    "croissant": pygame.image.load("images/croissant.png"),
    "donut": pygame.image.load(random.choice(["images/donut0.png",
                                                  "images/donut1.png",
                                                  "images/donut2.png",
                                                  "images/donut3.png"])),
    "egg_sandwich": pygame.image.load("images/egg_sandwich.png"),
    "regular_sandwich": pygame.image.load("images/regular_sandwich.png")}

# images
help = pygame.transform.scale(pygame.image.load("images/help.JPEG"), (666, 666))
cream = pygame.image.load("images/whip.png")
bubble = pygame.image.load("images/bubble.PNG")
coins = pygame.image.load("images/coins.png")
win = pygame.image.load("images/WIN.png")
over = pygame.image.load("images/OVER.png")
#sounds
sound0 = pygame.mixer.Sound("sounds/select_002.ogg")
sound1 = pygame.mixer.Sound("sounds/click_003.ogg")
sound2 = pygame.mixer.Sound("sounds/confirmation_003.ogg")
# set window title

# game setup
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Cozy Cafe")
pygame.display.update()

def order():
    drinks = "coffee"
    syrups = ["vanilla", "mocha", "hazelnut", None]
    milks = ["milk", "sugar", None]
    creams = ["cream", None]
    foods = ["croissant", "donut", "egg_sandwich", "regular_sandwich", None]
    customer_order.clear()
    player_order.clear()
    customer_order.append("mug")
    customer_order.append(drinks)
    syrup = random.choice(syrups)
    milk = random.choice(milks)
    cream = random.choice(creams)
    food = random.choice(foods)
    if milk is not None:
        customer_order.append(milk)
    if cream is not None:
        customer_order.append(cream)
    if syrup is not None:
        customer_order.append(syrup)
    if food is not None:
        customer_order.append(food)
    print(customer_order)
def get_dimensions(image):
    return image.get_width(), image.get_height()

## FUNCTIONS
def get_clicked(mouse_x, mouse_y):
    for button in buttons:
        image = button_images[button]
        w, h = get_dimensions(image)
        x, y = button_positions[button]
        button_mode = button_modes[button]
        game_mode = data["mode"]
        if x <= mouse_x <= x + w and y <= mouse_y <= y + h and button_mode == game_mode:
            return button

    return None
    # check if the user is pressing the start button, help button

# draw each element of the cafe interior, then loop through in another function
def draw_cafe():
    image = cafe_images["cafe"]
    window.blit(image,(0, 0))
    draw_buttons()
    if data["show_cream"]:
        window.blit(cream, (540, 715))
    if data["show_coin"]:
        window.blit(coins, (0,0))
    if data["show_bubble"]:
        window.blit(bubble, (95,160))
        for i, item in enumerate(customer_order):
            if item != "mug":
                window.blit(order_images[item], ((i * 90) + 20, 220))

def draw_kitchen():
    kitchen = pygame.image.load("images/background_kitchen.png")
    window.blit(kitchen, (0,0))
    draw_buttons()
    if data["show_cream"]:
        window.blit(cream, (285, 765))

def draw_buttons():
    for button in buttons:
        if button_modes[button] == data["mode"]:
            x, y = button_positions[button]
            image = button_images[button]
            window.blit(image, (x,y))

def draw_start():
    draw_buttons()
    #draw buttons and welcome text on screen

def start_game():
    i = (data["customer_id"] % 3) + 1
    image = customers_image["customer" + str(i)]
    moving = data["customer_state"]
    x = data["customer_x"]
    y = data["customer_y"]
    if moving == "entering" or moving == "leaving":
        dx = data["customer_dx"]
        x += dx
        data["customer_x"] += dx
        if 190 < x < 200 and moving == "entering":
            data["customer_state"] = "waiting"
            data["show_bubble"] = True
            order()
    if moving == "leaving" and x > WINDOW_WIDTH:
        data["customer_id"] += 1
        # random
        # data["customer_id"] = random.randint(1, 3)
        image = customers_image["customer" + str(i)]
        reset_customer()
    window.blit(image, (x,y))

def draw_coin_score():
    # draw coins (the word)
    score = str(data["score"])
    for i, digit in enumerate(score):
        image = digit_images[digit]
        window.blit(image, ((i*35)+230, i+1))
    #draw the score that will increment with each successful customer order


def draw_help():
    window.blit(cafe_images["cafe"], (0,0))
    window.blit(help, (0,167))
    draw_buttons()
#draw a help screen to help navigate through the game

def check(outcome):
    print(outcome)
    if outcome == "start":
        data["mode"] = "game_cafe"
        data["show_coin"] = True
        draw_cafe()
        button_modes["help"] = "game_cafe"
        button_positions["help"] = (50,890)
        if data["customer_state"] == "waiting":
            data["show_bubble"] = True
        sound1.play()
    elif outcome == "help":
        data["mode"] = "help"
        sound1.play()
    elif outcome == "arrow":
        if button_modes["help"] == "game_cafe":
            data["mode"] = "game_cafe"
        if button_modes["help"] == "start":
            data["mode"] = "start"
        sound1.play()
    elif outcome == "mug":
        button_positions["mug"] = (274, 800)
        sound0.play()
    elif outcome == "coffee":
        button_images["mug"] = pygame.image.load("images/mug.png")
        sound0.play()
    elif outcome == "hazelnut":
        if button_positions["hazelnut"] == (430,350):
            button_positions["hazelnut"] = (400, 750)
            sound1.play()
        elif button_positions["hazelnut"] == (400, 750):
            button_positions["hazelnut"] = (430,350)
            sound1.play()
    elif outcome == "vanilla":
        if button_positions["vanilla"] == (530, 350):
            button_positions["vanilla"] = (500, 750)
            sound1.play()
        elif button_positions["vanilla"] == (500, 750):
            button_positions["vanilla"] = (530, 350)
            sound1.play()
    elif outcome == "mocha":
        if button_positions["mocha"] == (480, 350):
            button_positions["mocha"] = (450, 750)
            sound1.play()
        elif button_positions["mocha"] == (450, 750):
            button_positions["mocha"] = (480, 350)
            sound1.play()
    elif outcome == "sugar":
        sound1.play()
    elif outcome == "cream":
        data["show_cream"] = True
        sound0.play()
    elif outcome == "milk":
        sound0.play()
    elif outcome == "arrow":
        sound1.play()
    elif outcome == "arrow1" or outcome == "arrow2":
        if data["mode"] == "game_cafe":
            data["mode"] = "game_kitchen"
            if button_positions["mug"] == (530, 752):
                button_modes["mug"] = "game_kitchen"
                button_positions["mug"] = (274,800)
        elif data["mode"] == "game_kitchen":
            data["mode"] = "game_cafe"
            if button_positions["mug"] == (274, 800):
                button_modes["mug"] = "game_cafe"
                button_positions["mug"] = (530,752)
        sound1.play()
    if outcome in ingredients:
        if outcome not in player_order:
            player_order.append(outcome)
        print(player_order)
    if outcome == "arrow3":
        print(player_order)
        print(customer_order)
        if player_order == customer_order:
            reset()
            data["score"] += 10
        else:
            for item in player_order:
                if item in customer_order:
                    data["score"] += 1
            reset()
        data["show_bubble"] = False
        data["show_cream"] = False
        data["customer_state"] = "leaving"
        sound2.play()
    elif outcome in menu:
        button_positions[outcome] = (500, 780)
        player_order.append(outcome)
        sound0.play()
def reset_customer():
    data["customer_x"] = -100
    data["customer_y"] = 470
    data["customer_dx"] = 5
    data["customer_state"] = "entering"

def reset():
    button_images["mug"] = pygame.image.load("images/coffee_mug.png")
    button_positions["mug"] = (280, 250)
    button_modes["mug"] = "game_kitchen"
    button_positions["croissant"] = (10, 800)
    button_positions["donut"] = (350, 780)
    button_positions["egg_sandwich"] = (120, 780)
    button_positions["regular_sandwich"] = (250, 790)

def draw_win():
    data["character_dx"] = 0
    data["show_bubble"] = False
    window.blit(win, (75, 400))

def draw_gameover():
    data["character_dx"] = 0
    data["show_bubble"] = False
    window.blit(over, (75,300))
    #draw a game over screen if the score is lower than a certain point
    #or when customer satisfaction is low
def redraw():
    if data["customer_id"] > data["max_customers"]:
        if data["score"] >= 40:
            data["mode"] = "win"
            draw_win()
        else:
            data["mode"] = "game_over"
            draw_gameover()
    if data["mode"] == "start":
        draw_cafe()
        draw_start()
    elif data["mode"] == "game_cafe":
        draw_cafe()
        start_game()
        draw_coin_score()
    elif data["mode"] == "game_kitchen":
        draw_kitchen()
        #foods()
    elif data["mode"] == "help":
        draw_help()

    pygame.display.update()

def run_app():
    app_is_running = True
    while app_is_running:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    app_is_running = False
                elif event.key == pygame.K_h:
                    draw_help()
            elif event.type == pygame.QUIT:
                app_is_running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                (mouse_x, mouse_y) = pygame.mouse.get_pos()
                outcome = get_clicked(mouse_x, mouse_y)
                check(outcome)

        redraw()
        clock.tick(40)
    pygame.quit()

run_app()


#import rich
#rich.print("[green] This text is green [/green]")
#in terminal, type "python3 cafe.py"
#rich.print(":fire:")

# imagemagick
#
# convert -resize widthxheight old_file new_file
# you can leave either width or height out
# convert -resize widthx coffee_machine.png coffee_machine.png
# convert -resize xheight coffee_machine.png coffee_machine.png

# ls shows you what's in your current directory
# cd lets you change directories, for example: cd images
