"""Undo and redo. It has a bug (step 7)."""

from actions import Action


class History:
    def __init__(self) -> None:
        self._done: list[Action] = []
        self._undone: list[Action] = []

    def run(self, action: Action) -> None:
        action.do()
        self._done.append(action)

    def undo(self) -> None:
        if self._done:
            action = self._done.pop()
            action.undo()
            self._undone.append(action)

    def redo(self) -> None:
        if self._undone:
            action = self._undone.pop()
            action.do()
            self._done.append(action)
