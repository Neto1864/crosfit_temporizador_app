# 1º Importações iniciais e essenciais
# Usarei o 'App' e o 'Label' para criação e para exibir texto respectivamente
from kivy.app import App
from kivy.uix.label import Label

# 2º Classeprincipal de aplicação
# Toda aplicação Kivy é uma classe que herda a funcionalidade da classe 'App'
class TemporizadorApp(App):

   # 3º Método build()
   # Método obrigatório que constrói e retorna o widget (elemento visual) principal da sua aplicação
   def build(self):
      # Criamdo e mostrando um texto na tela.
      return Label(text='Iniciando nosso temporizador...')

# 4º Ponto de entrada da aplicação
if __name__== '__main__':
   TemporizadorApp().run()
