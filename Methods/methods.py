class profile:
    def __init__(self, username):
        self.followers = 0
        self.username = username
    def follow(self):
        print("some one followed you")
        self.followers+=1
    def update_username(self,num):
        self.username = num
p1=profile("_mshr_ak_")
p1.follow()
print(p1.followers)
p1.update_username("cutie_pie_pavani_229")
print(p1.username)