class Father:
    def father_skill(self):
        print("Father knows driving")
class Mother:
    def mother_skill(self):
        print("Mother knows Cooking")
class child(Father,Mother):
    def child_skill(self):
        print("Child knows coding")
c = child()
c.father_skill()
c.mother_skill()
c.child_skill()
