import tkinter as tk
from tkinter import *
import random
generated_question=[]
generated_solution=[]
entry_grid=[]
rows=0
columns=0

second_window = None

# Create the main window
window = tk.Tk()
window.title("Futoshiki Puzzle")
window.geometry("700x500")

# Create a label to display the puzzle title
puzzle_label = tk.Label(window, text="Futoshiki Puzzle", font=("Arial", 24))
puzzle_label.place(relx=0.5, rely=0.35, anchor='center')
puzzle_label.config(bg='#AEE2FF', fg="black")

# Function to hide the main window
def hide_main_window():
    global window
    window.withdraw()

# Function to open the second window
def open_second_window():
    global second_window
    hide_main_window()  # Hide the first window
    second_window = tk.Toplevel()  # Create the second window as a Toplevel widget
    second_window.title("Futoshiki Rules and Choose")
    second_window.geometry("700x500")
    second_window.config(bg='#ffb7c5')

    # Create a Rules button
    rules_button = tk.Button(second_window, text="Rules", command=open_third_window, font=("Arial", 20), bg="#ffeffe", fg="black")
    rules_button.place(x=270, y=100)

    # Create a Choose button
    choose_button = tk.Button(second_window, text="Choose", command=open_choose_window, font=("Arial", 20), bg="#ffeffe", fg="black")
    choose_button.place(x=268, y=300)

    # Create a Menu button
    menu_button = tk.Button(second_window, text="Menu", command=open_first_window, font=("Arial", 20), bg="#ffeffe", fg="black")
    menu_button.place(x=600, y=400)

# Function to open the first window (main window)
def open_first_window():
    global second_window
    second_window.withdraw()  # Hide the second window
    window.deiconify()  # Show the first window

# Function to open the third window (puzzle rules window)
def open_third_window():
    global second_window
    second_window.withdraw()  # Hide the second window

    third_window = tk.Toplevel()  # Create the third window as a Toplevel widget
    third_window.title("Futoshiki Puzzle Rules")
    third_window.geometry("700x500")
    third_window.config(bg='#ffb7c5')

    # Create a text widget to display the puzzle rules
    rules_text = """
    Futoshiki is a logic puzzle game played on a square grid.
    The objective is to place numbers from 1 to N on the grid, 
    with each row and column containing unique numbers. 
    Additionally, some cells contain inequality signs (< or >) 
    which must be satisfied.

    Rules:
    1. Each row and column must contain numbers from 1 to N.
    2. Numbers cannot be repeated in any row or column.
    3. The inequality signs (< or >) must be satisfied.
    
    Have fun playing Futoshiki!
    """
    rules_text_widget = tk.Text(third_window, font=("Arial", 14))
    rules_text_widget.insert(tk.END, rules_text)
    rules_text_widget.config(bg='#ffb7c5')
    rules_text_widget.pack()

    # Create a Done button
    done_button = tk.Button(third_window, text="Done", command=lambda: [third_window.destroy(), second_window.deiconify()], font=("Arial", 20), bg="#ffeffe", fg="black")
    done_button.place(x=250, y=400)

    third_window.mainloop()

def open_choose_window():
    global second_window
    second_window.withdraw()

    global fourth_window
    fourth_window= tk.Toplevel()
    fourth_window.title("Futoshiki Puzzle Rules")
    fourth_window.geometry("700x500")
    fourth_window.config(bg='#ffb7c5')

    label2 = tk.Label(fourth_window, text="Futoshiki Puzzle", font=("Arial", 24))
    label2.place(relx=0.5, rely=0.25, anchor='center')
    label2.config(bg='#ffb7c5', fg="black")

    button_frame = tk.Frame(fourth_window)
    button_frame.place(x=220, y=250)
    button_frame.config(bg='#ffb7c5')

    fourbutton = tk.Button(button_frame, text="4x4", font=("Helvetica", 20), command=lambda:on_play(4))
    fourbutton.grid(row=0, column=0, padx=10, pady=10)
    fourbutton.config(bg='#ffeffe')

    fivebutton = tk.Button(button_frame, text="5x5", font=("Helvetica", 20), command=lambda: on_play(5))
    fivebutton.grid(row=0, column=1, padx=10, pady=10)
    fivebutton.config(bg='#ffeffe')

    sixbutton = tk.Button(button_frame, text="6x6", font=("Helvetica", 20), command=lambda: on_play(6))
    sixbutton.grid(row=0, column=2, padx=10, pady=10)
    sixbutton.config(bg='#ffeffe')

    back_button = tk.Button(fourth_window, text="<--", command=lambda: [fourth_window.withdraw(), second_window.deiconify()], font=("Arial", 20), bg='#AEE2FF', fg="black")
    back_button.place(x=600, y=400)

    fourth_window.mainloop()
# Function to generate the Futoshiki puzzle
def generate_futoshiki_puzzle(puzzle_size):
    l1 = list(range(1, puzzle_size + 1))
    (rows,columns)=(puzzle_size*2-1,puzzle_size*2-1)
    Puzzle=[]

    for i in range(rows):
        new_row=[]
        for j in range(columns):
            if i%2==0 and j%2==0:
                new_row.append(0)
            elif i%2==0 or j%2==0:
                new_row.append('*')
            else:
                new_row.append(' ')
        Puzzle.append(new_row)

    probability=0.1
    lis=random.sample(l1,len(l1))

    for i in range(0,rows,2):
        for j in range(0,columns,2):
            for num in lis:
                if num not in Puzzle[i] and num not in [row[j] for row in Puzzle]:
                    Puzzle[i][j]=num
                    break

    for i in range(rows):
        for j in range(columns):
            if Puzzle[i][j]=="*":
                if i%2!=0 and j%2==0:
                    if Puzzle[i-1][j]>Puzzle[i+1][j]:
                        Puzzle[i][j]='v'
                    else:
                        Puzzle[i][j]='^'
                else:
                    if Puzzle[i][j-1]>Puzzle[i][j+1]:
                        Puzzle[i][j]='>'
                    else:
                        Puzzle[i][j]='<'

    probability=0.2
    question=[[" " for i in range(columns)] for j in range(rows)]
    solution=[[" " for i in range(columns)] for j in range(rows)]
    for i in range(rows):
        for j in range(columns):
            if random.random()<probability:
                question[i][j]=Puzzle[i][j]
                solution[i][j]=Puzzle[i][j]
            elif i%2==0 and j%2==0:
                question[i][j]="_"
                solution[i][j]=Puzzle[i][j]
            else:
                question[i][j]=" "
                solution[i][j]=Puzzle[i][j]

    return (question,solution)




# Function to show the puzzle solution
def show_solution():
    global generated_solution
    for i in range(len(entry_grid)):
        for j in range(len(entry_grid[i])):
            if entry_grid[i][j] is not None:
                entry_grid[i][j].delete(0,END)  # REMOVE WHAT USER HAS WRITTEN
                entry_grid[i][j].insert(0,str(generated_solution[i][j]))
def CLEAR_puzzle(puzzle_size):
    global generated_question
    for i in range(len(entry_grid)):
        for j in range(len(entry_grid[i])):
            if entry_grid[i][j] is not None:
                entry_grid[i][j].delete(0, END)
                if generated_question[i][j] == "" or generated_question[i][j] == "_":
                    entry_grid[i][j].insert(0, "")
                else:
                    entry_grid[i][j].insert(0, str(generated_question[i][j]))

def callback(entry):
    for i in range(len(generated_solution)):
        for j in range(len(generated_solution[i])):
            if entry==generated_solution[i][j]:
                entry.config(bg='green')
            else:
                entry.config(bg='red')

def on_play(puzzle_size):
    global fourth_window
    fourth_window.withdraw()
    fifth_window = tk.Toplevel()
    fifth_window.title("Futoshiki Puzzle")
    fifth_window.geometry("700x500")
    fifth_window.config(bg='#AEE2FF') 

    global generated_question, generated_solution
    generated_question, generated_solution = generate_futoshiki_puzzle(puzzle_size)

    global entry_grid
    entry_grid = []
    for i in range(len(generated_question)):
        row_entries = []
        for j in range(len(generated_question[i])):
            if generated_question[i][j] == "_":
                entry = Entry(fifth_window, font=("Helvetica", 16), width=2, borderwidth=3, relief="sunken", justify='center')
                entry.grid(row=i + 2, column=j)
                row_entries.append(entry)
                callback(entry)
            elif generated_question[i][j] == "*":
                label = Label(fifth_window, text=generated_question[i][j], font=("Helvetica", 16), width=3, height=2)
                label.grid(row=i + 2, column=j)
            else:
                label = Label(fifth_window, text=generated_question[i][j], font=("Helvetica", 16), width=3, height=2)
                label.grid(row=i + 2, column=j)
                label.config(bg='#AEE2FF')
                row_entries.append(None)
        entry_grid.append(row_entries)

    # Create the "Show Solution" button
        solution_button = Button(fifth_window, text="Show Solution", font=("Helvetica", 14), command=show_solution)
        solution_button.grid(row=puzzle_size // 2, column=puzzle_size + 18)

        reset_button = Button(fifth_window, text="CLEAR", font=("Helvetica", 14), command=lambda: CLEAR_puzzle(puzzle_size))
        reset_button.grid(row=puzzle_size, column=puzzle_size + 10)

    #back_button = tk.Button(fifth_window, text="BACK", command=open_choose_window,font=("Arial", 20), bg='#AEE2FF', fg="black")
    back_button = tk.Button(fifth_window, text="BACK", command=lambda: [fifth_window.withdraw(),fourth_window.deiconify()], font=("Arial", 20), bg='#AEE2FF', fg="black")
    back_button.place(x=600, y=400)



# Create the "Play" button in the main window
play_button = tk.Button(window, text="Play", command=open_second_window, font=("Arial", 22), bg='#AEE2FF', fg="black")
play_button.place(x=295, y=295)

# Run the main event loop
window.mainloop()