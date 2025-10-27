user = ['dave','jhone','sara']

data = ['dave', 42, True]

emptylist = []

print("dave" in emptylist)

print(user[0])
print(user[-2])

print(user.index('sara'))
print(user[0:2])
print(user[1:])
print(user[-3:-1])

print(len(data))

user.append('elsa')
print(user)

user += ['jason']
print(user)

user.extend(['robert', 'jimmy'])
print(user)

user.insert(0, 'bob')
print(user)

user[2:2] =['eddies', 'alex']
print(user)

user[1:3] =['robert', 'jpj']
print(user)

user.remove('bob')
print(user)

mytuple = (1,2,3,4)
print(type(mytuple))