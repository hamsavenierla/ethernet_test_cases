from abc import ABC, abstractmethod

class EthernetBase(ABC):
    @abstractmethod
    def detect_device(self):
        pass

    @abstractmethod
    def check_link_status(self):
        pass

    @abstractmethod
    def test_connectivity(self):
        pass
