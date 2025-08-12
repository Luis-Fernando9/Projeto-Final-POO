from abc import ABC, abstractmethod
import uuid
from datetime import date

# -------------------------------------------------
# 1) Interface                                    🡇
# -------------------------------------------------
class Logavel(ABC):
    """Qualquer classe logável DEVE implementar logar_entrada()."""
    @abstractmethod
    def logar_entrada(self):
        pass

# -------------------------------------------------
# 2) Mixins                                       🡇
# -------------------------------------------------
class IdentificavelMixin:
    """Gera um ID único; combine‑o com outras classes."""
    def __init__(self):
       self._id = uuid.uuid4()

    def get_id(self):
        return self._id

class AuditavelMixin:
    """Fornece e registra eventos no console com formato padronizado."""
    def log_evento(self, evento: str):
        print(f"[LOG] {evento}")

# -------------------------------------------------
# 3) Classe base Pessoa                           🡇
# -------------------------------------------------
class Pessoa:
    """Classe base com nome e cpf."""
    def __init__(self, nome: str, cpf: str):
        self.__nome = nome
        self.__cpf = cpf
    @property
    def nome(self):
        return self.__nome
    
    def __str__(self):
     return f'{self.__nome} ({self.__cpf})'
    

# -------------------------------------------------
# 4) Ingresso — classe simples                    🡇
# -------------------------------------------------
class Ingresso:
    "Representa um ingresso com codigo, tipo e preço"
    def __init__(self, codigo: str, tipo: str, preco: float):
        self.codigo = codigo
        self.tipo = tipo  # ex.: 'Pista', 'VIP', 'Backstage'
        self.preco = preco
    def __str__(self):
        return f"[{self.codigo}] {self.tipo} – R$ {self.preco:.2f}"

# -------------------------------------------------
# 5) Cliente                                      🡇
# -------------------------------------------------
class Cliente(Pessoa):
    """Herda de Pessoa e adiciona email e lista de ingressos."""
    def __init__(self, nome: str, cpf: str, email: str):
        super().__init__(nome,cpf)
        self.email = email 
        self.ingressos = []

    def comprar_ingresso(self, ingresso: Ingresso):
        self.ingressos.append(ingresso)

    def listar_ingressos(self):
        for ingresso in self.ingressos:
            print(ingresso)

# -------------------------------------------------
# 6) Funcionario (herança múltipla + mixins)      🡇
# -------------------------------------------------
class Funcionario(Pessoa, IdentificavelMixin, Logavel, AuditavelMixin):
    def __init__(self, nome, cpf, cargo, registro):
        Pessoa.__init__(self, nome, cpf)
        IdentificavelMixin.__init__(self)
        self.cargo = cargo
        self.registro = registro
    def exibir_dados(self):
        print(f"Nome: {self.nome} Cargo: {self.cargo} Registro:{self.registro} ID:{self.get_id()}")

    def logar_entrada(self):
       self.log_evento(f"{self.nome} ID: {self.get_id()}")

# -------------------------------------------------
# 7) Palco (objeto de composição)                 🡇
# -------------------------------------------------
class Palco:
    """Objeto que compõe o Festival,  com nome e capacidade."""
    def __init__(self, nome: str, capacidade: int):
        self.nome = nome 
        self.capacidade = capacidade

    def resumo(self):
        return (f"Palco {self.nome} - capacidade: {self.capacidade} pessoas")

# -------------------------------------------------
# 8) Festival (composição com Palco)              🡇
# -------------------------------------------------

class Festival():
    "Evento musical com palco, clientes, equipe e ingressos"
    def __init__(self, nome, data, local, palco: Palco):
        self.nome = nome
        self.data = data
        self.local = local
        self.palco = palco
        self.clientes = []
        self.equipe = []
        self.ingressos = []
        self.auditores = []  # lista de auditores

    def vender_ingresso(self, cliente: Cliente, ingresso: Ingresso):
        if cliente in self.clientes:
            print(f"{cliente.nome} já possui ingresso")
            return
        
        if len(self.clientes) >= self.palco.capacidade:
            print("Capacidade máxima atingida")
            return
        
        # computar venda
        cliente.comprar_ingresso(ingresso)
        self.clientes.append(cliente)
        self.ingressos.append(ingresso)
        print(f"Ingresso {ingresso.codigo} vendido para {cliente.nome}")

    def adicionar_funcionario(self, funcionario):
        self.equipe.append(funcionario)
        print(f"{funcionario.nome} adicionado à equipe")

    def adicionar_auditor(self, auditor):
        self.auditores.append(auditor)
        print(f"Auditor {auditor.nome} adicionado ao festival")

    def listar_clientes(self):
        for cliente in self.clientes:
            print(cliente)

    def listar_equipes(self):
        for funcionario in self.equipe:
            print(funcionario)

    def listar_ingressos(self):
        for ingresso in self.ingressos:
            print(ingresso)

    def listar_auditores(self):
        for auditor in self.auditores:
            print(auditor)
        

# -------------------------------------------------
# 9) EmpresaEventos                               🡇
# -------------------------------------------------
class EmpresaEventos:
    """Representa a empresa que organiza festivais."""
    def __init__(self, nome: str):
        self._nome = nome
        if len(nome) >= 3:
            self.festivais = []

    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome_set(self, novo_nome: str):
        if len(novo_nome) >= 3:
            self._nome = novo_nome
        
    def adicionar_festival(self, festival):
        self.festivais.append(festival)

    def buscar_festival(self, nome: str):
        for f in self.festivais:
            if f.nome.lower() == nome.lower():
                return f"{f.nome}"
            
    def listar_festivais(self):
        for festival in self.festivais:
            print(f"- {festival.nome} em {festival.data} no {festival.local}")


# -------------------------------------------------
# 10) Auditor (Identificável + Logável)           🡇
# -------------------------------------------------
class Auditor(IdentificavelMixin, Logavel):
    "Verifica conformidade e registra logs"
    def __init__(self, nome : str):
        super().__init__()
        self.nome = nome

    def logar_entrada(self):
        print(f"[LOG] Auditor {self.nome} (ID: {self._id} entrou no sistema)")

    def auditar_festival(self, festival):
        print(f"Auditoria do festival: {festival.nome}")
        print(f"Auditor responsável: {self.nome} (ID: {self._id})")  # nome e ID do auditor

        n_clientes = len(festival.clientes)
        capacidade = festival.palco.capacidade
        n_funcionarios = len(festival.equipe)
        n_auditores = len(festival.auditores)

        print(f"• Capacidade do palco: {capacidade}")
        print(f"• Clientes registrados: {n_clientes}")
        print(f"• Funcionários na equipe: {n_funcionarios}")
        print(f"• Auditores registrados: {n_auditores}")

        conforme_capacidade = n_clientes <= capacidade
        conforme_equipe = n_funcionarios >= 1
        conforme_auditor = n_auditores >= 1

        if conforme_capacidade and conforme_equipe and conforme_auditor:
            print("Festival em conformidade.")
        else:
            print("Festival não conforme")

    def __str__(self):
        return f"Auditor {self.nome} (ID: {self.get_id()})"

# -------------------------------------------------
# 11) Bloco de teste                              🡇
# -------------------------------------------------
if __name__ == "__main__":
    empresa = EmpresaEventos("Lollapalooza")

    palco1 = Palco("Principal", 3)
    palco2 = Palco("Secundario", 2)

    festival1 = Festival("Rock", date(2025, 7, 31), "Sao Paulo", palco1)
    festival2 = Festival("Funk", date(2025, 8, 2), "Rio de Janeiro", palco2)

    empresa.adicionar_festival(festival1)
    empresa.adicionar_festival(festival2)

    # Listar festivais
    print("Lista de Festivais:")
    empresa.listar_festivais()

    # Criar clientes
    cliente1 = Cliente("Luis", "127.406.799-00", "luis@email.com")
    cliente2 = Cliente("Luan", "383.714.381-99", "luan@email.com")
    cliente3 = Cliente("Sergio", "188.402.386-44", "sergio@email.com")
    cliente4 = Cliente("Lucas", "675.386.719-88", "lucas@email.com")  # excede capacidade

    # Criar ingressos
    ingresso1 = Ingresso("A1", "Pista", 50.00)
    ingresso2 = Ingresso("A2", "VIP", 100.00)
    ingresso3 = Ingresso("A3", "Backstage", 150.00)
    ingresso4 = Ingresso("A4", "Pista", 50.00)

    # Vender ingressos para fest1 (capacidade = 3)
    print("Venda de Ingressos (Festival Rock):")
    festival1.vender_ingresso(cliente1, ingresso1)
    festival1.vender_ingresso(cliente2, ingresso2)
    festival1.vender_ingresso(cliente3, ingresso3)
    festival1.vender_ingresso(cliente4, ingresso4)  # deve falhar

    # Tentar vender ingresso duplicado
    festival1.vender_ingresso(cliente1, ingresso1)  # deve falhar

    # Criar funcionários
    funcionario1 = Funcionario("Pedro", "173.431.221-88", "Segurança", "R01")
    funcionario2 = Funcionario("Pietro", "271.902.635-22", "Som", "R02")

    # Adicionar funcionários ao festival
    print("Adicionando Equipe:")
    festival1.adicionar_funcionario(funcionario1)
    festival1.adicionar_funcionario(funcionario2)

    # Listar equipe e clientes
    print("Equipe do Festival:")
    festival1.listar_equipes()

    print("Clientes do Festival:")
    festival1.listar_clientes()

    print("Ingressos Vendidos:")
    festival1.listar_ingressos()

    # Criar auditor
    auditor = Auditor("Luky")

    print("Entrada do Auditor:")
    auditor.logar_entrada()

    # Associar auditor ao festival antes de auditar
    festival1.adicionar_auditor(auditor)

    auditor.auditar_festival(festival1)