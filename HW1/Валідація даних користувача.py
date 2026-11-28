# Створіть програму, яка перевіряє дані реєстрації. Користувач 4-ма окремими функціями input() вводить 4 значення: ім'я користувача, електронна адреса, вік та пароль. Наприклад:
#
# username = "student_01"
#
# email = "student@example.com"
#
# age = 20
#
# password = "Python123"
#
# При перевірці даних треба застосовувати наступні правила:
#
# ім'я користувача містить щонайменше 5 символів, не може починатись з числа і не має пробілів;
# електронна адреса обов'язково містить 1 символ @;
# вік може бути тільки з цифр і не менший за 16;
# пароль має щонайменше 8 символів, не може містити пробіли і не може складатись з одного й того ж символа;
# Програма повинна вивести загальний результат валідації (валідні данні чи ні) та окремо пояснити кожну невдалу перевірку (що саме не так саме у цьому
# значенні).
from idlelib.configdialog import is_int

username=input("Enter username:")
email=input("Enter email:")
age=int(input("Enter age:"))
password=input("Enter password:")
flag=True
if len(username)<5:
        print("username must have 5 characters")
        flag=False
if username[0].isdigit():
        print("username can not start with a number")
        flag=False
if username.__contains__(" "):
        print("username can not have spaces")
        flag=False

if email.count("@")!=1  :
        flag=False
        print("email  must have @")
if  not is_int(age)  or age<16:
        print("age can not be less than 16 and must be an integer")
        flag=False
if len(password)<8 or password.__contains__(" ") or len(password) > 0 and password == password[0] * len(password):
        print("password  is incorrect")
        flag=False

if flag:
    print("Valid data")
