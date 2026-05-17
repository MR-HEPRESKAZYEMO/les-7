'''F1 = ["Max Verstappen", 'Lewis Hamilton', 'Lando Norris']

F1_iter = iter(F1)

print(next(F1_iter))
print(next(F1_iter))
print(next(F1_iter))

class F1speed:
    def __iter__(self):
        self.a = 0
        return self
    def __next__(self):
        self.a+=1
        return self.a

f =F1speed()

f.__iter__()

for i in range(200):
    print(next(f))
'''

'''def Ps4_downloading(number):
    i = 0
    while True:
        yield number ** i
        i += 1

r = Ps4_downloading(2)

print(next(r))
print(next(r))
print(next(r))
print(next(r))'''