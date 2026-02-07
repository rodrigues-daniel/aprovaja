from abc import ABC
from datetime import datetime
from typing import Any, Dict
from uuid import UUID, uuid4


class DomainEvent(ABC):
    """Classe base para eventos de domínio."""
    
    def __init__(self):
        self.event_id = uuid4()
        self.occurred_on = datetime.utcnow()
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa o evento para dicionário."""
        return {
            'event_id': str(self.event_id),
            'event_type': self.__class__.__name__,
            'occurred_on': self.occurred_on.isoformat(),
            'data': self._event_data()
        }
    
    def _event_data(self) -> Dict[str, Any]:
        """Retorna os dados específicos do evento."""
        raise NotImplementedError