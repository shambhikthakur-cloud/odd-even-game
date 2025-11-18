''' odd even game'''
import random
a=input('Enter your Name: ')
print('WELCOME TO ODD EVEN GAME {}'.format(a))
print('Enter 1 to choose odd or 2 to choose even')
n=int(input('Enter your choice'))
n1=int(input('Enter a number between 1 and 6'))
n2=random.randint(1,6)
print('Computer chose {}'.format(n2))
print('total= ',n1+n2)

if (n==1):# I chose odd#
    print('You have chosen odd')
    if ((n1+n2)%2!=0):#I chose odd I won the toss#
        print('You have won the toss')
        print(''' Do you choose to Bat or Ball''' )
        n4=int(input('Enter 1 to choose Bat or 2 to choose ball: '))
        if (n4==1):#I choose odd and i won the toss chose to bat#
            print('You have chosen to bat')
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()
                l+=1# my batting is over#
            print('Computer is now batting and you have to bowl')#my bowling is started
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()#My bowling is over
            if (Sum>Sumi):
                print("You have Won the game")
            else:
                print("Computer has won the game")# The game is over
        elif(n4==2):#I chose odd i have won the toss and chose to ball
            print('You have chosen to bowl')
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()#My bowling is over
            print('You are now batting and computer is bowling')# My batting is started
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()
                l+=1# Game over 
            if (Sum>Sumi):
                print("You have Won the game")
            else:
                print("Computer has won the game")#Game Over
    elif((n1+n2)%2==0):#computer has won the toss cause i failed
        print("Computer has won the toss")
        n4=random.randint(1,2)
        if (n4==1): #computer chose to bat
            print('computer has chosen to bat')
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer choose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()
                l+=1#computer won the toss cause i failed he chose to bat and his batting is over
            print('You are now batting and computer is bowling')# My batting is started and computer is bowling
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()
                l+=1# Game over 
            if (Sum>Sumi):
                print("You have Won the game")
            elif (Sum<Sumi):
                print("Computer has won the game")#Game Over
        elif(n4==2): #Computer won the toss cause i failed and now he chooses to bowl
            print('Computer is now bowling and you have to bat')
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()#Computer's bowling is over
            print('You are now bowling and computer is batting')# My bowling is started
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()
                l+=1# Game over 
            if (Sum>Sumi):
                print("You have Won the game")
            elif (Sum<Sumi):
                print("Computer has won the game")
    else:
        print()
if (n==2): # i have chosen even 
      if ((n1+n2)%2==0):#I chose odd I won the toss#
        print('You have won the toss')
        print(''' Do you choose to Bat or Ball''' )
        n4=int(input('Enter 1 to choose Bat or 2 to choose ball'))
        if (n4==1):#I chos odd and i won the toss chose to bat#
            print('You have chosen to bat')
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()
                l+=1# my batting is over#
            print('Computer is now batting and you have to bowl')#my bowling is started
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()#My bowling is over
            if (Sum>Sumi):
                print("You have Won the game")
            elif (Sum<Sumi):
                print("Computer has won the game")# The game is over
        elif(n4==2):#I chose even i have won the toss and chose to ball
            print('Computer is now batting and you have to bowl')
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()#My bowling is over
            print('You are now batting and computer is bowling')# My batting is started
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()
                l+=1# Game over 
            if (Sum>Sumi):
                print("You have Won the game")
            elif (Sum<Sumi):
                print("Computer has won the game")#Game Over
      elif((n1+n2)%2!=0):#computer has won the toss cause i failed
        print("Computer has won the toss")
        n4=random.randint(1,2)
        if (n4==1): #computer chose to bat
            print('computer has chosen to bat')
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()
                l+=1#computer won the toss cause i failed he chose to bat and his batting is over
            print('You are now batting and computer is bowling')# My batting is started and computer is bowling
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sum)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()
                l+=1# Game over 
            if (Sum>Sumi):
                print("You have Won the game")
            elif (Sum<Sumi):
                print("Computer has won the game")#Game Over
        elif(n4==2): #Computer won the toss cause i failed and now he chooses to bowl
            print('Computer is now bowling and you have to bat')
            l=0
            w=100000000000
            Sum=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sum+=i
                    print('Total runs ',Sumi)
                elif (i==c):
                    print('You are OUT')
                    break
                else:
                    print()#Computer's bowling is over
            print('You are now bowling and computer is batting')# My bowling is started
            l=0
            w=100000000000
            Sumi=0
            while l<w:
                i=int(input("Enter a number between 1 and 6: "))
                c=random.randint(1,6)
                print('You chose ',i)
                print('Computer chose ',c)
                if (i!=c):
                    Sumi+=c
                    print('Total runs ',Sum)
                elif (i==c):
                    print('Computer is OUT')
                    break
                else:
                    print()
                l+=1# Game over 
            if (Sum>Sumi):
                print("You have Won the game")
            elif (Sum<Sumi):
                print("Computer has won the game")
      else:
        print()  

