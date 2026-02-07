from abc import ABC
from datetime import datetime
from typing import List
from uuid import UUID, uuid4

from src.shared.domain.domain_event import DomainEvent


class Entity(ABC):
    """Classe base para todas as entidades do domínio."""
    
    def __init__(self, id: UUID | None = None):
        self._id = id or uuid4()
        self._created_at = datetime.utcnow()
        self._updated_at = datetime.utcnow()
        self._domain_events: List[DomainEvent] = []
    
    @property
    def id(self) -> UUID:
        return self._id
    
    @property
    def created_at(self) -> datetime:
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        return self._updated_at
    
    def add_domain_event(self, event: DomainEvent) -> None:
        """Adiciona um evento de domínio."""
        self._domain_events.append(event)
    
    def clear_domain_events(self) -> None:
        """Limpa os eventos de domínio."""
        self._domain_events.clear()
    
    def get_domain_events(self) -> List[DomainEvent]:
        """Retorna todos os eventos de domínio."""
        return self._domain_events.copy()
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Entity):
            return False
        return self._id == other._id
    
    def __hash__(self) -> int:
        return hash(self._id)