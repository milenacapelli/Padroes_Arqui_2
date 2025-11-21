from collections import defaultdict
from typing import Callable, Dict, List


class EventBus:
    def __init__(self):
        self._subs: Dict[str, List[Callable]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable):
        self._subs[event].append(handler)

    def publish(self, event: str, **data):
        for handler in self._subs.get(event, []):
            handler(**data)
