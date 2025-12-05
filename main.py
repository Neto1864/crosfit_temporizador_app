# 1º Importações iniciais e essenciais
# Usarei o 'App' e o 'Label' para criação e para exibir texto respectivamente
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout #<-Para organização de widgets
from kivy.uix.button import Button
from kivy.clock import Clock #<-Para agendar eventos
from kivy.properties import NumericProperty, BooleanProperty # Para criar variaveis "reativa"
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout

import database
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput

# 2º Classe principal de aplicação
# Toda aplicação Kivy é uma classe que herda a funcionalidade da classe 'App'
class TemporizadorApp(App):
   tempo_decorrido = NumericProperty(0)
   timer_ativo = BooleanProperty(False)

   def build(self): #<- Isso torna o widget principal em um layout
      painel_abas = TabbedPanel(do_default_tab=False) # <- Define a Aba do cronometro
      aba_cronometro = TabbedPanelItem(text='Cronômetro')

      layout_cronometro = BoxLayout(orientation='vertical', padding=20, spacing=10) #<- Da forma ao layout da aba cronometro

      self.label_temporizador = Label(
         text='00:00:00',
         font_size='60sp',
         size_hint=(1, 0.7) #<- É uma proporção onde fala que Label ocupara 100% da largura e 70% da altura do espaço disponivel
      )

      layout_cronometro.add_widget(self.label_temporizador)

      #1) Layout horizontal para os botões
      layout_botoes = BoxLayout(orientation='horizontal', size_hint=(1, 0.3))
      #2) Criando os botões
      self.botao_toggle = Button(
         text='Iniciar',
         font_size='30sp'
      )
      #3) Adicionando o evento de 'clique' (on_press)
      self.botao_toggle.bind(on_press=self.toggle_timer)

      botao_reset = Button(
         text='Zerar',
         font_size='30sp'
      )
      botao_reset.bind(on_press=self.reset_timer)
      #4) Adicionando botões ao layout de botões
      layout_botoes.add_widget(self.botao_toggle)
      layout_botoes.add_widget(botao_reset)
      #5) Adicionando o layout de botões ao layout principal
      layout_cronometro.add_widget(layout_botoes)

      # 3º Agendando a atualização
      Clock.schedule_interval(self.update_tempo, 1)

      aba_cronometro.add_widget(layout_cronometro) #<- Fechando a aba cronometro

      painel_abas.add_widget(aba_cronometro) #<- Coloca a aba do cronometro no painel de abas

      aba_metas = TabbedPanelItem(text='Metas') #<- Abrindo a aba de Metas
      aba_metas.add_widget(Label(text='Em breve...'))
      painel_abas.add_widget(aba_metas) #<- Coloca a aba de metas no painel de abas

      aba_exercicios = TabbedPanelItem(text='Exercícios') #<- Abrindo a aba de exercicios
      layout_principal_exercicios = BoxLayout(orientation='vertical', padding=10, spacing=10)
      botao_adicionar = Button(
         text='Adicionar Novo Exercício',
         size_hint_y=None, # Para o botão não esticar verticalmente
         height=50 # Uma altura fixa para o botão
      ) #<- Caixa de criacão do botão para novo exercicio

      botao_adicionar.bind(on_press=self.adicionar_exercicio_popup)
      layout_principal_exercicios.add_widget(botao_adicionar)

      scroll_lista = ScrollView() #<- Visualização de uma pagina de pode ser rolada
      self.lista_widgets_exercicios = GridLayout(cols=1, spacing=5, size_hint_y=None)
      self.lista_widgets_exercicios.bind(minimum_height=self.lista_widgets_exercicios.setter('height'))
      #EXEMPLO
      label_exemplo = Label(text='Sua lista de exercícios aparecerá aqui.', size_hint_y=None, height=40)
      self.lista_widgets_exercicios.add_widget(label_exemplo)

      scroll_lista.add_widget(self.lista_widgets_exercicios)
      layout_principal_exercicios.add_widget(scroll_lista)
      aba_exercicios.add_widget(layout_principal_exercicios)

      painel_abas.add_widget(aba_exercicios) #<- Coloca a aba de exercicios no painel de abas

      aba_exercicios.add_widget(layout_principal_exercicios)
      painel_abas.add_widget(aba_exercicios)

      self.atualizar_lista_de_exercicios_na_tela()

      return painel_abas

#    ---  CRIANDO O POPUP DE CADASTRO  ---
   def adicionar_exercicio_popup(self, instance):
      content = BoxLayout(orientation='vertical', padding=10, spacing=10)
      self.input_nome = TextInput(hint_text='Nome do Exercício', multiline=False)
      self.input_musculo = TextInput(hint_text='Músculo/Parte Corpo', multiline=False)
      self.input_observacoes = TextInput(hint_text='Obsevações (Opicional)', multiline=True)

      content.add_widget(self.input_nome)
      content.add_widget(self.input_musculo)
      content.add_widget(self.input_observacoes)

      # --- Botões do Popup---
      botoes_popup_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
      botao_salvar = Button(text='Salvar')
      botao_salvar.bind(on_press=self.salvar_novo_exercicio_do_popup)

      botao_cancelar = Button(text='Cancelar')
      botao_cancelar.bind(on_press=lambda x: self.popup_cadastro.dismiss())

      botoes_popup_layout.add_widget(botao_salvar)
      botoes_popup_layout.add_widget(botao_cancelar)
      content.add_widget(botoes_popup_layout)

      # --- Abertura do Popup ---
      self.popup_cadastro = Popup(
         title='Cadastrar Novo Exercício',
         content=content,
         size_hint=(0.9, 0.7) # O popup ocupara 90% da largura e 70% da altura da tela
      )
      self.popup_cadastro.open()

   def salvar_novo_exercicio_do_popup(self, instance):
      nome = self.input_nome.text
      musculo = self.input_musculo.text
      observacoes = self.input_observacoes.text

      if not nome or not musculo: #<- Verifica se os campos obrigatórios estão vazios
         print("ERRO: Nome e Músculo são campos obriagtórios.")
         return

      database.adicionar_exercicio(nome, musculo, observacoes)

      self.popup_cadastro.dismiss() #<- Fecha a janela de cadastro (popup)

      self.atualizar_lista_de_exercicios_na_tela()
      print(f"Exercício '{nome}' salvo com sucesso!")

   def atualizar_lista_de_exercicios_na_tela(self):
      self.lista_widgets_exercicios.clear_widgets()
      todos_os_exercicios = database.obter_todos_exercicios()
      for exercicio in todos_os_exercicios:
         label_exercicio = Label(
         text=f"{exercicio.nome} ({exercicio.musculo})",
         size_hint_y=None,
         height=40
      )

         self.lista_widgets_exercicios.add_widget(label_exercicio)

   # 4º Parte da atualização com a condição de esta ativo
   def update_tempo(self, dt): #<- 'dt' == 'delt time'; tempo que passou desde a ultima chamada
      if self.timer_ativo:
         self.tempo_decorrido += 1
         self.label_temporizador.text = self.formatar_tempo(self.tempo_decorrido)

   def toggle_timer(self, instance): #<- Método para Iniciar/Pausar
      self.timer_ativo = not self.timer_ativo
      if self.timer_ativo:
         self.botao_toggle.text = 'Pausar'
      else:
         self.botao_toggle.text = 'Iniciar'

   def reset_timer(self, instance): #<- Método para Zerar a contagem
      self.timer_ativo = False
      self.botao_toggle.text = 'Iniciar'
      self.tempo_decorrido = 0
      self.label_temporizador.text = self.formatar_tempo(self.tempo_decorrido)

   def formatar_tempo(self, segundos):
      horas = int(segundos // 3600)
      minutos = int((segundos % 3600) // 60)
      segundos = int(segundos % 60)

      # Garantindo que as horas, minutos e sugundos tenha somente dois digitos
      return f"{horas:02}:{minutos:02}:{segundos:02}"

if __name__== '__main__':
   TemporizadorApp().run()

