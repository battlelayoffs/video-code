"""The final history: a new action ends the old future."""

from collections import deque

from actions import Action


class History:
    def __init__(self, most: int = 100) -> None:
        self._done: deque[Action] = deque(maxlen=most)
        self._undone: list[Action] = []

    def run(self, action: Action) -> None:
        action.do()  # if this fails, nothing below happens
        self._done.append(action)
        self._undone.clear()

    def undo(self) -> bool:
        if not self._done:
            return False
        self._done[-1].undo()  # first undo it, then forget it
        self._undone.append(self._done.pop())
        return True

    def redo(self) -> bool:
        if not self._undone:
            return False
        self._undone[-1].do()
        self._done.append(self._undone.pop())
        return True
