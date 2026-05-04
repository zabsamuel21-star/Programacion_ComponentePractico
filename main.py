from abc import ABC, abstractmethod

# --- CAPA DE ABSTRACCIÓN ---

class Entity(ABC):
    """Clase abstracta base para identificar cualquier objeto en el sistema."""
    def __init__(self, entity_id, name):
        self.entity_id = entity_id
        self.name = name

class Service(ABC):
    """Define la estructura que deben seguir todos los servicios de Software FJ."""
    def __init__(self, service_name, base_price):
        self.service_name = service_name
        self.base_price = base_price

    @abstractmethod
    def calculate_cost(self, duration):
        """Obliga a las clases hijas a implementar su propio cálculo de costos."""
        pass

if __name__ == "__main__":
    print("Sistema Software FJ: Estructura base inicializada.")