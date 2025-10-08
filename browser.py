from url import URL
import tkinter

WIDTH, HEIGHT = 800, 600 # canvas dimensions including addressbar/scrollbar
ADDRESSBAR_HEIGHT = 35
SCROLLBAR_WIDTH = 25
SCROLL_STEP = 50
HSTEP, VSTEP = 10, 18

# viewport dimensions
X_MIN, X_MAX = 0, WIDTH - SCROLLBAR_WIDTH
Y_MIN, Y_MAX = ADDRESSBAR_HEIGHT, HEIGHT
VH = Y_MAX - Y_MIN
VW = X_MAX - X_MIN

def lex(body):
    text = ""
    in_tag = False
    for c in body:
        if c == "<":
            in_tag = True
        elif c == ">":
            in_tag = False
        elif not in_tag:
            text += c
    return text

def layout(text):
    display_list = []
    cursor_x, cursor_y = X_MIN + HSTEP, Y_MIN + VSTEP

    for c in text:
        # if c == "\n":
        #     cursor_y += VSTEP
        #     cursor_x = HSTEP
        #     continue
        
        display_list.append((cursor_x, cursor_y, c))
        cursor_x += HSTEP
        if cursor_x >= X_MAX - HSTEP:
            cursor_y += VSTEP
            cursor_x = X_MIN + HSTEP
    
    return (display_list, cursor_y + VSTEP)

class Browser:
    def __init__(self):
        self.window = tkinter.Tk()
        self.canvas = tkinter.Canvas(
            self.window, 
            width=(WIDTH),
            height=(HEIGHT)
        )
        self.canvas.pack()
        self.scroll = 0
        self.page_height = 0
        self.window.bind("<Down>", self.scrolldown)
        self.window.bind("<Up>", self.scrollup)
    
    def draw(self):
        # address bar
        self.canvas.delete("all")
        self.canvas.create_rectangle(5, 5, X_MAX - 5, ADDRESSBAR_HEIGHT - 5, fill='white')
        self.canvas.create_text(X_MIN + 10, 10, text=self.address_text, anchor='nw')

        if self.page_height > VH:
            # container
            self.canvas.create_rectangle(X_MAX, Y_MIN, WIDTH - 5, Y_MAX - 5, fill='gray50')
            
            # scroll bar
            scroll_percent = self.scroll / (self.page_height - Y_MAX)
            viewport_percent = VH / self.page_height
            scrollbar_height = (VH - 5) * viewport_percent
            scrollbar_y = (Y_MAX - 5 - scrollbar_height) * scroll_percent
            self.canvas.create_rectangle(X_MAX, Y_MIN + scrollbar_y, WIDTH - 5, scrollbar_y + scrollbar_height, fill='gray75')

        # content
        for x, y, c in self.display_list:
            if y < self.scroll + ADDRESSBAR_HEIGHT: continue
            if y > self.scroll + Y_MAX: continue
            self.canvas.create_text(x,y - self.scroll, text=c)
        
    
    def load(self, url):
        self.address_text = url
        body = url.request()
        text = lex(body)
        self.display_list, self.page_height = layout(text)
        self.draw()
    
    def scrolldown(self, e):
        self.scroll += SCROLL_STEP
        self.scroll = min(self.scroll, self.page_height - Y_MAX)
        self.draw()

    def scrollup(self, e):
        self.scroll -= SCROLL_STEP
        self.scroll = max(self.scroll, 0)
        self.draw()


if __name__ == "__main__":
    import sys
    Browser().load(URL(sys.argv[1]))
    tkinter.mainloop()

# TODO: https://browser.engineering/http.html#exercises