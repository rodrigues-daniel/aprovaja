from src.shared.domain.entity import Entity


class AggregateRoot(Entity):
    """Classe base para Aggregate Roots."""
    
    def __init__(self, id=None):
        super().__init__(id)
    
    # Aggregate Roots são o ponto de entrada para modificações
    # e garantem a consistência dos invariantes do domínio