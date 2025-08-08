from gtts import gTTS #impota a biblioteca para converter texto em fala
import pygame #importa a biblioteca para tocar audio 

 # Texto que será convertido em voz
texto = """Olá! Seja bem-vindo à Academia VitalFit. Este é o nosso atendimento automático.
Para falar com a recepção, digite 1.
Para informações sobre planos, horários ou valores, digite 2.
Para agendar uma avaliação física, digite 3.
Se deseja falar diretamente com um de nossos instrutores, digite 4.
Agradecemos o seu contato e esperamos você para transformar sua saúde com a gente. 
VitalFit — seu treino, sua evolução.
"""
# Cria o objeto que converte texto para áudio em português
conversor = gTTS(texto, lang="fr")

# Salva o áudio gerado em um arquivo MP3
conversor.save("fala.mp3")

# Inicializa o mixer de áudio do pygame
pygame.mixer.init()

# Carrega o arquivo de áudio salvo
pygame.mixer_music.load("fala.mp3")

# Começa a tocar o áudio
pygame.mixer_music.play()

# Mantém o programa rodando até o áudio terminar
while pygame.mixer_music.get_busy():
    pass