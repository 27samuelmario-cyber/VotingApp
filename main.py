"""
Start the voting application.
"""

import sys
from PyQt6.QtWidgets import QApplication
from controller import VotingController


def main() -> None:
    """
    Launch the application and show the window.
    """
    app = QApplication(sys.argv)
    window = VotingController()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
