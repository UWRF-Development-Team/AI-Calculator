from tkinter.ttk import Label, Button

class EquationHistory:
    def __init__(self, frame, amount):
        self.frame = frame
        self.queue = []

        for i in range(amount):
            self.queue.append(EquationElement(frame, i))

    def enqueue(self, equation_string):
        last_equation = equation_string
        for element in self.queue:
            temp = element.equation["text"]
            element.update(last_equation)
            last_equation = temp

    def extend(self):
        self.queue.append(EquationElement(self.frame, len(self.queue)-1))

class EquationElement:
    def __init__(self, frame, num):
        font = ("TkDefaultFont", 20, "bold") if num == 0 else ("TkDefaultFont", 20)

        self.answer = Label(frame, text="", font=font)
        self.equals = Label(frame, text="=", font=("TkDefaultFont", 15))
        self.equation = Label(frame, text="", font=font)
        self.copy_answer = Button(frame, text="Copy",
            command=lambda: copy(frame, self.answer["text"]))
        self.copy_equation = Button(frame, text="Copy",
            command=lambda: copy(frame, self.equation["text"]))

        self.answer.grid(column=3, row=num, sticky="W")
        self.equals.grid(column=2, row=num)
        self.equation.grid(column=1, row=num, sticky="E")
        self.copy_answer.grid(column=4, row=num, sticky="E")
        self.copy_equation.grid(column=0, row=num, sticky="W")


    def update(self, equation_string):
        self.equation["text"] = equation_string
        if equation_string == "": self.answer["text"] = ""
        try:
            self.answer["text"] = f"{eval(equation_string):.3f}".removesuffix(".000")  # Eval is technically bad
        except SyntaxError:
            self.answer["text"] = "?"
        except ZeroDivisionError:
            self.answer["text"] = "DIV0"

def copy(frame, text):
    frame.clipboard_clear()
    frame.clipboard_append(text)