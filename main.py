# 1º Importações iniciais e essenciais
# Usarei o 'App' e o 'Label' para criação e para exibir texto respectivamente
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout #<-Para organização de widgets
from kivy.uix.button import Button
from kivy.clock import Clock #<-Para agendar eventos
from kivy.properties import NumericProperty, BooleanProperty # Para criar variaveis "reativa"
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem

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
      aba_exercicios.add_widget(Label(text='Em breve...'))
      painel_abas.add_widget(aba_exercicios) #<- Coloca a aba de exercicios no painel de abas

      return painel_abas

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

