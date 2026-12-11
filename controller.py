"""
Connecting the GUI to the voting logic.
"""

from PyQt6.QtWidgets import QMainWindow
from votingappGUI import Ui_VOTINGAPP
from voting_logic import VotingModel


class VotingController(QMainWindow, Ui_VOTINGAPP):
    """
    Handles user interaction, field validations, and status feedback.
    """

    def __init__(self) -> None:
        """
        Runs the GUI, hide warning labels, and link submit button.
        """
        super().__init__()
        self.setupUi(self)

        self.model = VotingModel()

        # Hide warning labels on initial launch
        self.label_invalid_initials.hide()
        self.label_invalidID.hide()
        self.label_message.hide()

        # Clear focus so no text field starts highlighted
        self.setFocus()

        self.pushButton_submit.clicked.connect(self.handle_submit)

    def get_selected_candidate(self) -> str:
        """
        Return the name of the selected candidate radio button.
        """
        if self.radioButton_michael.isChecked():
            return "Michael Jackson"
        elif self.radioButton_elvis.isChecked():
            return "Elvis"
        elif self.radioButton_stevie.isChecked():
            return "Stevie Wonder"
        elif self.radioButton_beyonce.isChecked():
            return "Beyoncé"
        elif self.radioButton_adele.isChecked():
            return "Adele"
        return ""

    def clear_inputs(self) -> None:
        """
        Clear text inputs and uncheck candidate radio buttons.
        """
        self.lineEdit_initials.clear()
        self.lineEdit_ID.clear()

        self.buttonGroup_candidates.setExclusive(False)
        self.radioButton_michael.setChecked(False)
        self.radioButton_elvis.setChecked(False)
        self.radioButton_stevie.setChecked(False)
        self.radioButton_beyonce.setChecked(False)
        self.radioButton_adele.setChecked(False)
        self.buttonGroup_candidates.setExclusive(True)

    def handle_submit(self) -> None:
        """
        Validate input fields, handle submission, and display messages.
        """
        # Hide any previous status messages
        self.label_invalid_initials.hide()
        self.label_invalidID.hide()
        self.label_message.hide()

        initials: str = self.lineEdit_initials.text().strip()
        voter_id: str = self.lineEdit_ID.text().strip()

        has_error: bool = False

        # Validate initials: letters only and exactly 2 characters
        if not (initials.isalpha() and len(initials) == 2):
            self.label_invalid_initials.show()
            has_error = True

        # Validate ID: digits 0-9 only and exactly 4 characters
        if not (voter_id.isdigit() and len(voter_id) == 4):
            self.label_invalidID.show()
            has_error = True

        # Stop submission if initials or ID are missing or invalid
        if has_error:
            return

        # Ensure a candidate is selected
        candidate: str = self.get_selected_candidate()
        if candidate == "":
            self.label_message.setText("Select a candidate")
            self.label_message.setStyleSheet("color: red;")
            self.label_message.show()
            return

        # Check if voter has already voted
        if self.model.has_voted(initials, voter_id):
            self.label_message.setText("Already Voted")
            self.label_message.setStyleSheet("color: red;")
            self.label_message.show()
            return

        # Record vote to votes.txt
        saved: bool = self.model.record_vote(initials, voter_id, candidate)
        if saved:
            self.label_message.setText("Vote Submitted")
            self.label_message.setStyleSheet("color: green;")
            self.label_message.show()
            self.clear_inputs()
        else:
            self.label_message.setText("Error saving vote")
            self.label_message.setStyleSheet("color: red;")
            self.label_message.show()
