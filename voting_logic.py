"""
Voting logic module for saving and checking votes in a text file.
"""

import os


class VotingModel:
    """
    Handles reading from and writing to votes.txt.
    """

    def __init__(self, filename: str = "votes.txt") -> None:
        """
        Set up the file and write header columns (ID, Initials, Candidate) if it does not exist.
        """
        self.__filename: str = filename

        if not os.path.exists(self.__filename):
            try:
                with open(self.__filename, "w", encoding="utf-8") as file:
                    file.write("ID,Initials,Candidate\n")
            except OSError:
                print("Error creating file.")

    def has_voted(self, initials: str, voter_id: str) -> bool:
        """
        Check if a voter ID or initials pair already exists in the file.

        Prevents duplicate voting if either ID or Initials is on record.
        """
        if not os.path.exists(self.__filename):
            return False

        try:
            with open(self.__filename, "r", encoding="utf-8") as file:
                lines = file.readlines()

            target_id: str = voter_id.strip()
            target_initials: str = initials.strip().upper()

            # Skip the first header row (ID, Initials, Candidate)
            for line in lines[1:]:
                parts = line.strip().split(",")
                if len(parts) >= 2:
                    stored_id: str = parts[0].strip()
                    stored_initials: str = parts[1].strip().upper()

                    if stored_id == target_id or stored_initials == target_initials:
                        return True
            return False
        except OSError:
            print("Error reading file.")
            return False

    def record_vote(self, initials: str, voter_id: str, candidate: str) -> bool:
        """
        Save a vote entry formatted in ID, Initials, Candidate column order.
        """
        try:
            with open(self.__filename, "a", encoding="utf-8") as file:
                file.write(f"{voter_id.strip()},{initials.strip().upper()},{candidate}\n")
            return True
        except OSError:
            print("Error saving vote.")
            return False
