from tkinter import Tk, BOTH, Canvas
import time
import random

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

class Line:
    def __init__(self, p1: Point, p2: Point):
        self.p1, self.p2 = p1, p2

    def draw(self, canvas: Canvas, fill_color: str):
        x1, y1 = self.p1.x, self.p1.y
        x2, y2 = self.p2.x, self.p2.y
        canvas.create_line(
          x1, y1, x2, y2, fill=fill_color, width=2
        )

class Window:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.rw: Tk = Tk()
        self.rw.title = "Hello"
        self.rw.protocol("WM_DELETE_WINDOW", self.close)
        self.canvas = Canvas()
        self.canvas.pack()
        self.is_running = False

    def redraw(self):
        self.rw.update_idletasks()
        self.rw.update()
    
    def wait_for_close(self):
        self.is_running = True
        while self.is_running:
            self.redraw()
    
    def close(self):
        self.is_running = False

    def draw_line(self, line: Line, fill_color: str = "black"):
        line.draw(self.canvas, fill_color)

class Cell:
    def __init__(self, win: Window | None = None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.__win = win
        self.visited = False

    def draw(self, x1=None, y1=None, x2=None, y2=None):
        if x1 != None:
            self.__x1 = x1
        if y1 != None:
            self.__y1 = y1
        if x2 != None:
            self.__x2 = x2
        if y2 != None:
            self.__y2 = y2
        l = min([self.__x1, self.__x2])
        r = max([self.__x1, self.__x2])
        t = min([self.__y1, self.__y2])
        b = max([self.__y1, self.__y2])
        tl = Point(l,t)
        tr = Point(r,t)
        bl = Point(l,b)
        br = Point(r,b)
        if self.__win:
            c = "black" if self.has_left_wall else "#d9d9d9"
            ln = Line(tl,bl)
            self.__win.draw_line(ln, c)
            c = "black" if self.has_top_wall else "#d9d9d9"
            ln = Line(tl,tr)
            self.__win.draw_line(ln, c)
            c = "black" if self.has_right_wall else "#d9d9d9"
            ln = Line(tr,br)
            self.__win.draw_line(ln, c)
            c = "black" if self.has_bottom_wall else "#d9d9d9"
            ln = Line(bl,br)
            self.__win.draw_line(ln, c)

    def draw_move(self, to_cell, undo = False):
        if not undo:
            color = "red"
        else:
            color = "gray"
        
        x1 = (self.__x1 + self.__x2)/2
        y1 = (self.__y1 + self.__y2)/2
        x2 = (to_cell.__x1 + to_cell.__x2)/2
        y2 = (to_cell.__y1 + to_cell.__y2)/2
        p1 = Point(x1,y1)
        p2 = Point(x2,y2)
        ln = Line(p1, p2)
        if self.__win:
            self.__win.draw_line(ln, color)
        
class Maze:
    def __init__(
        self,
        x1,
        y1,
        num_rows,
        num_cols,
        cell_size_x,
        cell_size_y,
        win: Window | None = None,
        seed = None
    ):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        if seed != None:
            random.seed(seed)
        self.__create_cells()
        if self.__num_rows != 0:
            self.__break_entrance_and_exit()
            r_i = random.randrange(0, self.__num_cols)
            r_j = random.randrange(0, self.__num_rows)
            self.__break_walls_r(r_i,r_j)
            self.__reset_cells_visited()

    def __create_cells(self):
        self.__cells = [
            [Cell(self.__win)
             for j in range(self.__num_rows)
            ] for i in range(self.__num_cols)
        ]
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)
 
    def __draw_cell(self, i, j):
        x1 = self.__x1 + i * self.__cell_size_x
        y1 = self.__y1 + j * self.__cell_size_y
        x2 = self.__x1 + (i+1) * self.__cell_size_x
        y2 = self.__y1 + (j+1) * self.__cell_size_y
        self.__cells[i][j].draw(x1, y1, x2, y2)
        self.__animate()

    def __animate(self):
        if self.__win:
            self.__win.redraw()
        time.sleep(0.05)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0,0)
        i, j = self.__num_cols-1, self.__num_rows-1
        self.__cells[i][j].has_bottom_wall = False
        self.__draw_cell(i,j)

    def __break_walls_r(self, i, j):
        try:
            c = self.__cells[i][j]
        except Exception as e:
            print(f'i={i},j={j}')
        c.visited = True
        to_visit = [(i+1,j,'r'),(i-1,j,'l'),(i,j+1,'b'),(i,j-1,'t')]
        for i in [0,1,2,3]:
            tv = to_visit[i]
            if not (0 <= tv[0] < self.__num_cols \
            and 0 <= tv[1] < self.__num_rows):
                to_visit[i] = None
                continue
            #print(tv)
            if self.__cells[tv[0]][tv[1]].visited:
                to_visit[i] = None
        to_visit = [tv for tv in to_visit if tv != None]
        if len(to_visit) == 0:
            c.draw()
            return
        while len(to_visit) > 0:
            i = random.randrange(len(to_visit))
            tv = to_visit[i]
            d = self.__cells[tv[0]][tv[1]]
            if not d.visited:
                if tv[2] == 'l':
                    c.has_left_wall = False
                    d.has_right_wall = False
                elif tv[2] == 'r':
                    c.has_right_wall = False
                    d.has_left_wall = False
                elif tv[2] == 't':
                    c.has_top_wall = False
                    d.has_bottom_wall = False
                elif tv[2] == 'b':
                    c.has_bottom_wall = False
                    d.has_top_wall = False
                self.__break_walls_r(tv[0],tv[1])                
            to_visit.pop(i)
        c.draw()

    def __reset_cells_visited(self):
        for col in self.__cells:
            for c in col:
                c.visited = False

    def solve(self):
        self.__solve_r(0,0)

    def __solve_r(self, i:int, j:int) -> bool:
        
        self.__animate()
        c = self.__cells[i][j]
        c.visited = True
        if i == self.__num_cols-1 and j == self.__num_rows-1:
            return True
        
        to_visit = [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]
        while len(to_visit) > 0:
            tv = to_visit[0]
            #print(f'i={i},j={j}')
            if (0 <= tv[0] < self.__num_cols
                and 0 <= tv[1] < self.__num_rows) \
                and \
                not self.__cells[tv[0]][tv[1]].visited \
                and \
                any([(tv[0] == i+1
                and not c.has_right_wall),
                (tv[0] == i-1
                and not c.has_left_wall),
                (tv[1] == j+1
                and not c.has_bottom_wall),
                (tv[1] == j-1
                and not c.has_top_wall),]):
                    nc = self.__cells[tv[0]][tv[1]]
                    c.draw_move(nc, False)
                    if self.__solve_r(tv[0],tv[1]):
                        return True
                    c.draw_move(nc, True)
            to_visit.pop(0)
        return False
        






def main():
    win = Window(800, 600)
    #p1 = Point(2,3)
    #p2 = Point(102,103)
    #l1 = Line(p1,p2)
    #p3 = Point(2,200)
    #p4 = Point(102,103)
    #l2 = Line(p3,p4)
    #p5 = Point(2,100)
    #p6 = Point(102,103)
    #l3 = Line(p5,p6)
    #win.draw_line(l1, "red")
    #win.draw_line(l2, "red")
    #win.draw_line(l3, "green")
    #c1 = Cell(win)
    #c2 = Cell(win)
    #c3 = Cell(win)
    #c1.draw(260,160,300,200)
    #c2.draw(100,100,200,200)
    #c3.draw(50,150,250,250)
    #c1.draw_move(c2)
    #c1.draw_move(c3)
    #c3.draw_move(c2, True)
    maze = Maze(20,20,7,10,30,30,win)
    maze.solve()
    win.wait_for_close()

if __name__ == "__main__":
    main()