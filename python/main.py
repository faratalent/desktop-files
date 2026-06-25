import string


my_name = 'Bogdan'
my_hobby = 'running'
time = 8

info = [string.capwords(str(w)) for w in [my_name, my_hobby, time]]

text = f"{info[0]} likes {info[1]} at {info[2]} o'clock"

print(string.capwords(text))

w1 = [1]
w2 = {'b': 10}
w3 = 'fara'
w4 = 10

allw = f"{w1} ok {w2} or {w3} hehe {w4} finish"

print(allw)