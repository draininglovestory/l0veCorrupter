import wx
from ui import Frame

def main():
    app = wx.App(False)
    frame = Frame()
    frame.Show()

    app.MainLoop()

if __name__ == "__main__":
    main()
