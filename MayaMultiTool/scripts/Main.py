
import importlib
import os 
import sys

a_path = os.path.abspath(__file__)
a_folder_path = os.path.dirname(a_path)
sys.path.append(a_folder_path)

import Ui
importlib.reload(Ui)


def main():

    global widget
    
    try:
        widget.close()
    except:
        pass

    widget = Ui.ProgramUI()
    widget.show()

main()        

