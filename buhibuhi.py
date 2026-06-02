import pyxel


class App:
    def __init__(self):
        self.moji = "わ”た”ち”か”わ”い”い”💙💛💚💖ブヒィーｗｗ"
        pyxel.init(120, 120)
        pyxel.run(self.update, self.draw)

    def update(self):
        self.moji += "わ”た”ち”か”わ”い”い”💙💛💚💜💖ブヒィーｗｗ"
        print(self.moji)

    def draw(self):
        pass


App()
