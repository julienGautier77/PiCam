
from PyQt6.QtWidgets import QApplication
import qdarkstyle
import sys
from princeton import ROPPER
if __name__ == "__main__":       
    
    appli = QApplication(sys.argv)
    appli.setStyleSheet(qdarkstyle.load_stylesheet(qt_api='pyqt6'))
    e = ROPPER(cam='quadro',motRSAI=False,spectro=False,crossSection=False)
    e.show()
    appli.exec_()       
