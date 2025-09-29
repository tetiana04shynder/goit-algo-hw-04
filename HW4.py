import turtle

def koch_snowflake(t, length, level):
    """Малює одну сторону сніжинки Коха рекурсивно"""
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_snowflake(t, length, level-1)
        t.left(60)
        koch_snowflake(t, length, level-1)
        t.right(120)
        koch_snowflake(t, length, level-1)
        t.left(60)
        koch_snowflake(t, length, level-1)

def draw_koch_snowflake(length, level):
    """Малює всю сніжинку Коха"""
    screen = turtle.Screen()
    screen.bgcolor("white")
    t = turtle.Turtle()
    t.speed(0)  # максимально швидко
    t.penup()
    t.goto(-length/2, length/3)  # щоб сніжинка була в центрі
    t.pendown()
    
    for _ in range(3):
        koch_snowflake(t, length, level)
        t.right(120)
    
    screen.mainloop()  # залишаємо вікно відкритим

# ====== Основна частина програми ======
try:
    level = int(input("Введіть рівень рекурсії (ціле число >= 0): "))
    if level < 0:
        raise ValueError
except ValueError:
    print("Будь ласка, введіть ціле число >= 0.")
else:
    length = 300  # довжина сторони
    draw_koch_snowflake(length, level)

