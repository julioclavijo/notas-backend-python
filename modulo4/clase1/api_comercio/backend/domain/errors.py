class ErrorNegocio(Exception):
    pass

class NoEncontrado(ErrorNegocio):
    pass

class Conflicto(ErrorNegocio):
    pass