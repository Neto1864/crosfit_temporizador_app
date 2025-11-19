# 1º Importações iniciais e essenciais
# Usarei o 'App' e o 'Label' para criação e para exibir texto respectivamente
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout #<-Para organização de widgets
from kivy.clock import Clock #<-Para agendar eventos
from kivy.properties import NumericProperty # Para criar variaveis "reativa"

# 2º Classeprincipal de aplicação
# Toda aplicação Kivy é uma classe que herda a funcionalidade da classe 'App'
class TemporizadorApp(App):
   tempo_decorrido = NumericProperty (0)

   def build(self): #<- Isso torna o widget principal em um layout
      layout = BoxLayout(orientation='vertical')

      self.label_temporizador = Label(
         text='00:00:00',
         font_size='60sp'
      )

      layout.add_widget(self.label_temporizador)

      # 3º Agendando a atualização
      Clock.schedule_interval(self.update_tempo, 1)

      return layout

   # 4º Parte da atualização
   def update_tempo(self, dt): #<- 'dt' == 'delt time'; tempo que passou desde a ultima chamada
      self.tempo_decorrido += 1
      self.label_temporizador.text = self.formatar_tempo(self.tempo_decorrido)
   def formatar_tempo(self, segundos):
      horas = int(segundos // 3600)
      minutos = int((segundos % 3600) // 60)
      segundos = int(segundos % 60)

      # Garantindo que as horas, minutos e sugundos tenha somente dois digitos
      return f"{horas:02}:{minutos:02}:{segundos:02}"
if __name__== '__main__':
   TemporizadorApp().run()
