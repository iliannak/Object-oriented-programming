class Mobile():
    shape = "rectangle"
    screen = True
    camera = True
    colour = "black"

    def call(self):
        print("ring-ring") 
    
    def pictures(self):
        print("*click*")
    
    def display(self):
        print(Mobile.shape,Mobile.screen,Mobile.camera,Mobile.colour)

apple = Mobile()
samsung = Mobile()
google = Mobile()

print("The shape of the mobile phone is:",apple.shape)
print("The colour of the mobile phone is:",google.colour)

samsung.call()
google.display()