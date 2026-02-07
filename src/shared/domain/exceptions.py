class DomainException(Exception):
    """Exceção base para erros de domínio."""
    pass


class EntityNotFoundException(DomainException):
    """Exceção lançada quando uma entidade não é encontrada."""
    pass


class InvalidValueObjectException(DomainException):
    """Exceção lançada quando um Value Object é inválido."""
    pass


class BusinessRuleViolationException(DomainException):
    """Exceção lançada quando uma regra de negócio é violada."""
    pass