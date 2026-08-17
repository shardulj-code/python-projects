import random
n=random.randint(1,100)
c=0
print("Guess a number 1-100")
while 1:
	g=int(input())
	c+=1
	if g==n:
		print("Correct",c,"attempts")
		break
	elif g<n:
		print("Higher")
	else:
		print("Lower")
