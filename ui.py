import wx
import corrupter
import converter
from pathlib import Path
import os
import traceback
import threading

class Frame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="l0veCorrupter", size=(500,900))
        self.SetMinSize((500,900)) 
        icon = wx.Icon(converter.get_path("assets/icon.png"))
        self.SetIcon(icon)
        self.firsttime = True
        self.type = ""
        self.export_formats = []
        self.file_path = ""
        self.output_name = ""
        self.output_path = ""
        self.blocks = 0
        self.bytes = 0
        self.skip = 0
        self.panel = wx.Panel(self)
        create(self)
    
    def add_line(self,sizer,spacer):
        line = wx.StaticLine(self.panel, style=wx.LI_HORIZONTAL)
        sizer.AddSpacer(spacer)
        sizer.Add(line, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, border=10)
        return line

    def check_file_type(self,event):
        choice = event.GetEventObject()
        type = choice.GetStringSelection()
        match type:
            case "Image":
                self.type = "Image"
                self.export_formats = ["png","jpg","bmp"]
            case "Video":
                self.type = "Video"
                self.export_formats = ["mp4","avi"]
            case "Audio":
                self.type = "Audio"
                self.export_formats = ["mp3","wav","ogg"]
        self.export_choice.Set(self.export_formats)

    def open_file(self,event):
        if self.type == "":
            self.file_error()
        else:
            wild = ";".join(f"*.{ext}" for ext in self.export_formats)
            with wx.FileDialog(
                self,"Select a file",
                wildcard=f"Files ({wild})|{wild}",
                style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
            ) as fd:
                if fd.ShowModal() == wx.ID_OK:
                    self.file_path = fd.GetPath()
                    self.file_label.SetLabel(self.file_path)

    def select_folder(self,event):
        with wx.DirDialog(
            self,"Select a folder", 
            style=wx.DD_DEFAULT_STYLE | wx.DD_DIR_MUST_EXIST
        ) as dd:
            if dd.ShowModal() == wx.ID_OK:
                self.output_path = dd.GetPath()
                self.path_label.SetLabel(self.output_path)

    def file_error(self):
        wx.MessageBox("Select a file type!","Error",wx.OK | wx.ICON_ERROR)

    def blocks_change(self,event):
            self.blocks = self.blocks_spin.GetValue()

    def bytes_change(self,event):
            self.bytes = self.bytes_spin.GetValue()

    def skip_change(self,event):
            self.skip = self.skip_spin.GetValue()

    def start_corruption(self,event):
        self.corrupt_button.Disable()
        thread = threading.Thread(target=self.corruption, daemon=True)
        thread.start()

    def corruption(self):
        if self.firsttime:
            wx.MessageBox(
                "Please wait for the message box before closing the window",
                "Warning",
                wx.OK | wx.ICON_WARNING
            )
            self.firsttime = False
        export_ext = self.export_choice.GetStringSelection()
        if self.type != "" and export_ext != "" and self.file_path != "" and self.output_path != "":
            buttons = [self.mode1,self.mode2]
            buttons_labels = ["random point bytes",
                            "random blocks"]
            
            for rb in buttons:
                if rb.GetValue():
                    mode = buttons_labels.index(rb.GetLabel())
                    break
            try:
                if self.type == "Image":
                    if mode == 0:
                        temp_path1 = converter.convert_to_jpg(self.file_path)
                    else:
                        temp_path1 = converter.convert_to_bmp(self.file_path)
                    t = Path(temp_path1)
                    if self.name_textbox.GetValue() == "":
                        self.output_name = self.output_path+"/"+"l0ved_"+str(t.name)
                    else:
                        self.output_name = self.output_path+"/"+self.name_textbox.GetValue()+str(t.suffix)

                    temp_path2 = corrupter.start_corruption(temp_path1,
                                                        self.output_name,
                                                        self.skip,
                                                        mode,
                                                        count = self.bytes,
                                                        blocks = self.blocks)
                    match export_ext:
                        case "png":
                            export_file = converter.convert_to_png(temp_path2)
                            os.remove(temp_path1)
                            os.remove(temp_path2)
                        case "jpg":
                            export_file = converter.convert_to_jpg(temp_path2)
                            os.remove(temp_path1)
                            os.remove(temp_path2)
                        case "bmp":
                            export_file = converter.convert_to_bmp(temp_path2)
                    wx.MessageBox(
                        "Success!",
                        "<3",
                        wx.OK | wx.ICON_INFORMATION
                    )   

                elif self.type == "Video":
                    temp_path1 = converter.convert_to_avi(self.file_path)
                    t = Path(temp_path1)
                    if self.name_textbox.GetValue() == "":
                        self.output_name = self.output_path+"/"+"l0ved_"+str(t.name)
                    else:
                        self.output_name = self.output_path+"/"+self.name_textbox.GetValue()+str(t.suffix)

                    temp_path2 = corrupter.start_corruption(temp_path1,
                                                        self.output_name,
                                                        self.skip,
                                                        mode,
                                                        count = self.bytes,
                                                        blocks = self.blocks)
                    match export_ext:
                        case "mp4":
                            export_file = converter.convert_to_mp4(temp_path2)
                            os.remove(temp_path1)
                            os.remove(temp_path2)
                        case "avi":
                            export_file = converter.convert_to_avi(temp_path2)
                    wx.MessageBox(
                        "Success!",
                        "<3",
                        wx.OK | wx.ICON_INFORMATION
                    )   

                elif self.type == "Audio":
                    temp_path1 = converter.convert_to_wav(self.file_path)
                    t = Path(temp_path1)
                    if self.name_textbox.GetValue() == "":
                        self.output_name = self.output_path+"/"+"l0ved_"+str(t.name)
                    else:
                        self.output_name = self.output_path+"/"+self.name_textbox.GetValue()+str(t.suffix)

                    temp_path2 = corrupter.start_corruption(temp_path1,
                                                        self.output_name,
                                                        self.skip,
                                                        mode,
                                                        count = self.bytes,
                                                        blocks = self.blocks)
                    match export_ext:
                        case "wav":
                            export_file = converter.convert_to_wav(temp_path2)
                        case "mp3":
                            export_file = converter.convert_to_mp3(temp_path2)
                            os.remove(temp_path1)
                            os.remove(temp_path2) 
                        case "ogg":
                            export_file = converter.convert_to_ogg(temp_path2)
                            os.remove(temp_path1)
                            os.remove(temp_path2)


                    wx.MessageBox(
                        "Success!",
                        "<3",
                        wx.OK | wx.ICON_INFORMATION
                    )    

            except Exception as e:
                os.remove(temp_path1)
                os.remove(temp_path2)
                details = traceback.format_exc()
                wx.MessageBox(
                    f"Error! {e}\n{details}",
                    "Error",
                    wx.OK | wx.ICON_ERROR
                )    
        else:
            wx.MessageBox(
                "Please select the parameters",
                "Error",
                wx.OK | wx.ICON_ERROR
            )
        self.corrupt_button.Enable()

def create(self):
    sizer = wx.BoxSizer(wx.VERTICAL)

    image = wx.Bitmap(wx.Image(converter.get_path("assets/l0ve.png")).Scale(390, 201))
    
    type_text = wx.StaticText(self.panel, label = "Select a file type")
    type_choice = wx.Choice(
        self.panel, choices=["Image","Video","Audio"]
    )
    type_choice.Bind(wx.EVT_CHOICE,self.check_file_type )
    
    export_text = wx.StaticText(self.panel, label = "Select a export file type")
    self.export_choice = wx.Choice(
        self.panel, choices=self.export_formats
    )

    open_file_button = wx.Button(self.panel, label = "Select a file")
    open_file_button.Bind(wx.EVT_BUTTON,self.open_file)

    self.file_label = wx.StaticText(self.panel, label = self.file_path)

    self.mode1 = wx.RadioButton(
        self.panel, 
        label = "random point bytes",
        style = wx.RB_GROUP
        )
    self.mode2 = wx.RadioButton(
        self.panel, 
        label = "random blocks"
        )

    self.bytes_spin = wx.SpinCtrl(self.panel,min=0,max=99999,initial=50)
    self.bytes_spin.SetIncrement(50)
    self.blocks_spin = wx.SpinCtrl(self.panel,min=0,max=2000,initial=10)
    self.blocks_spin.SetIncrement(50)
    self.skip_spin = wx.SpinCtrl(self.panel,min=0,max=10000,initial=0)
    self.bytes_spin.Bind(wx.EVT_SPINCTRL,self.bytes_change)
    self.blocks_spin.Bind(wx.EVT_SPINCTRL,self.blocks_change)
    self.skip_spin.Bind(wx.EVT_SPINCTRL,self.skip_change)

    bytes_text = wx.StaticText(self.panel, label="Bytes")
    blocks_text = wx.StaticText(self.panel, label = "Blocks (block mode only)")
    skip_text = wx.StaticText(self.panel, label = "End offset (bytes mode only)")

    self.name_textbox = wx.TextCtrl(self.panel)
    self.name_textbox.SetHint('Leave empty to prefix the file name with "l0ved"')

    filename_text = wx.StaticText(self.panel, label = "File name")

    folder_button = wx.Button(self.panel, label = "Select a save folder")
    folder_button.Bind(wx.EVT_BUTTON,self.select_folder)

    self.path_label = wx.StaticText(self.panel, label = self.output_path)

    self.corrupt_button = wx.Button(self.panel, label = "Corrupt file")
    self.corrupt_button.Bind(wx.EVT_BUTTON,self.start_corruption)

    warning_text = wx.StaticText(self.panel, label="WARNING: Use at your own risk!")
    
    #--------------
    
    sizer.Add(
        wx.StaticBitmap(self.panel,bitmap=image),
        0, wx.ALIGN_CENTER_HORIZONTAL | wx.ALL, 5
    )
    
    self.add_line(sizer,5)
    
    sizer.Add(
        type_text, 0, wx.EXPAND | wx.ALL, 5
    )
    
    sizer.Add(
        type_choice, 0, wx.EXPAND | wx.ALL, 5
    )

    sizer.Add(
        open_file_button, 0, wx.EXPAND | wx.ALL, 5
    )
    
    sizer.Add(
        self.file_label, 0, wx.EXPAND | wx.ALL, 5
    )

    sizer.Add(
        warning_text, 0, wx.EXPAND | wx.ALL, 5
    )
    self.add_line(sizer,0)

    sizer.Add(
        self.mode1, 0, wx.EXPAND | wx.ALL, 5
    )
    sizer.Add(
        self.mode2, 0, wx.EXPAND | wx.ALL, 5
    )
    sizer.AddSpacer(5)
    sizer.Add(
        bytes_text, 0, wx.EXPAND | wx.ALL, 5
    )   
    sizer.Add(
        self.bytes_spin, 0, wx.EXPAND | wx.ALL, 5
    )
    sizer.Add(
        blocks_text, 0, wx.EXPAND | wx.ALL, 5
    )   
    sizer.Add(
        self.blocks_spin, 0, wx.EXPAND | wx.ALL, 5
    )
    sizer.Add(
        skip_text, 0, wx.EXPAND | wx.ALL, 5
    )   
    sizer.Add(
        self.skip_spin, 0, wx.EXPAND | wx.ALL, 5
    )    

    self.add_line(sizer,10)
    sizer.AddSpacer(10)
    
    sizer.Add(
        export_text, 0, wx.EXPAND | wx.ALL, 5
    )
    
    sizer.Add(
        self.export_choice, 0, wx.EXPAND | wx.ALL, 5
    )

    sizer.Add(
        filename_text, 0, wx.EXPAND | wx.ALL, 5
    )
    sizer.Add(
        self.name_textbox, 0, wx.EXPAND | wx.ALL, 5
    )

    sizer.Add(
        folder_button, 0, wx.EXPAND | wx.ALL, 5
    )
    sizer.Add(
        self.path_label, 0, wx.EXPAND | wx.ALL, 5
    )   

    sizer.Add(
        self.corrupt_button, 0, wx.EXPAND | wx.ALL, 5
    )
    #--------------

    align_sizer = wx.BoxSizer(wx.VERTICAL)
    align_sizer.Add(sizer,0,wx.ALIGN_CENTER_HORIZONTAL,0)
    self.panel.SetSizer(align_sizer)
    self.Centre()


    