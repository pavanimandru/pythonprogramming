class movie:
    lang="Telugu"
    def __init__(self,director,hero,tp):
        self.director = director
        self.hero=hero
        self.ticket_price=tp
    def collections(self,tickets):
        return self.ticket_price*tickets
    def Dub(self,new_lang):
        self.lang=new_lang
bahubali=movie("SSR","PB",350)
bahubali.collections(1000000000)
bahubali.Dub("Hindi")
bahubali.lang
Spirit=movie("SRv","PB",500)

