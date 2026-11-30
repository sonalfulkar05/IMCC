 def grade(self):
        if self.__marks >= 90 and self.__marks <=100:
            print("Grade A")
        elif self.__marks >= 80 and self.__marks <90:
            print("Grade B")
        elif self.__marks >= 70 and self.__marks <80:
            print("Grade C")
        elif self.__marks >= 60 and self.__marks <70:
            print("Grade D")
        else:
            print("Fail!!")