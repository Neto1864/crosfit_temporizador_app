import json
import os

class Exercicio:
   def __init__(self, id_exercicio, nome, musculo, observacoes=""): #<- Esse comando guarda os dados dentro do objeto
      self.id_exercicio = id_exercicio
      self.nome = nome
      self.musculo = musculo
      self.observacoes = observacoes

   def to_dict(self): #<- Converte o objeto (nesse caso "Exercicio") em um dicionario Python
      return {
         "id_exercicio": self.id_exercicio,
         "nome": self.nome,
         "musculo": self.musculo,
         "observacoes": self.observacoes
      }

   @staticmethod
   def from_dict(data): #<- Converte o dicionario Python (nesse caso "Exercicio") em um objeto
      return Exercicio(data["id_exercicio"], data["nome"], data["musculo"], data.get("observacoes", ""))

#    ---  CONFIGURAÇÃO DE ARMAZENAMENTO  ---
DB_FILE = "exercicios_db.json"
_exercicios = []
_next_id = 1

#    ---  FUNÇÕES INTERNAS DE CARREGAR/SALVAR NO ARQUIVO  ---
def _carregar_exercicios_do_arquivo():
   """Esta função lê o arquivo JSON e carrega os exercícios para a memória."""
   # A palavra 'global' é necessario para que possamos modificar as variaveis
   global _exercicios, _next_id

   if os.path.exists(DB_FILE):
      with open(DB_FILE, 'r', encoding='utf-8') as f:
         dados_json = json.load(f)
         _exercicios = [Exercicio.from_dict(item) for item in dados_json]
         if _exercicios:
            _next_id = max(ex.id_exercicio for ex in _exercicios) + 1

   else:
      _exercicios = []
      _next_id = 1

#    ---  INICIALIZAÇÃO  ---
_carregar_exercicios_do_arquivo() #<- Garante que os dados sejam carregados no início do app

#    ---  SALVAR ALTERAÇÕES ---
def _salvar_exercicios_no_arquivo():
   with open(DB_FILE, 'w', encoding='utf-8') as f:
      lista_para_salvar = [ex.to_dict() for ex in _exercicios]
      json.dump(lista_para_salvar, f, indent=4, ensure_ascii=False)

#    --- FUNÇÕES CRUD PARA EXERCICIOS ---
# CRUD = Creat(Criar), Read(Ler), Update(Atualizar), Delete(Deletar)
def adicionar_exercicio(nome, musculo, observacoes=""):
   global _next_id
   novo_exercicio = Exercicio(_next_id, nome, musculo, observacoes)
   _exercicios.append(novo_exercicio)
   _next_id += 1
   _salvar_exercicios_no_arquivo()

   return novo_exercicio

def obter_todos_exercicios():
   return list(_exercicios)

def obter_exercicio_por_id(id_exercicio):
   for ex in _exercicios:
      if ex.id_exercicio == id_exercicio:
         return ex
   return None

#    ---  ATUALIZAR UM EXERCICIO ---
def atualizar_exercicio(id_exercicio, nome, musculo, observacoes=""):
   exercicio = obter_exercicio_por_id(id_exercicio)
   if exercicio:
      exercicio.nome = nome
      exercicio.musculo = musculo
      exercicio.observacoes = observacoes

      _salvar_exercicios_no_arquivo()
      return True
   return False

#    ---  DELETAR UM EXERCICIO ---
def deletar_exercicio(id_exercicio):
   global _exercicios #<- 'global' modifica a lista '_exercicios' diretamente
   original_len = len(_exercicios) #<- para guardar o tamanho original da lista p/ verificar se um item foi removido
   _exercicios = [ex for ex in _exercicios if ex.id_exercicio != id_exercicio]
   if len(_exercicios) < original_len:  #<- Verifica se a lista diminuiu, indicando que o exercício foi removido
      _salvar_exercicios_no_arquivo()
      return True
   return False

#    --- PLACEHOLDER PARA METAS ---
def adicionar_meta(descricao):
   print(f"DEBUG: Meta '{descricao}' adicionada (apenas exemplo)")

def obter_todas_metas():
   print("DEBUG: Obtendo todas as metas (apenas exemplo).")
   return ["META Exemplo 1", "META Exemplo 2"]
