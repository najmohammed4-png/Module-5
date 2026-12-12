class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Status:", self.status)

    def __del__(self):
        print("Demo object is being destroyed.")


obj = Demo()
del obj
