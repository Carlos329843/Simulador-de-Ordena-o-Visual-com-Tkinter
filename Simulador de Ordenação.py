import tkinter as tk
from tkinter import ttk
import random
import time

class SortingVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Ordenação Visual")
        self.root.geometry("800x600")
        
        # Estrutura de dados para armazenar os números
        self.data = []
        self.data_size = 20
        
        # Configurações visuais
        self.canvas_width = 700
        self.canvas_height = 400
        self.bar_width = 30
        self.spacing = 5
        
        # Variáveis de controle da animação
        self.sorting = False
        self.speed = 100  # ms entre passos
        
        # Cores
        self.normal_color = "skyblue"
        self.comparing_color = "red"
        self.sorted_color = "green"
        
        self.setup_ui()
        self.generate_data()
    
    def setup_ui(self):
        # Frame de controle
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(fill=tk.X)
        
        # Botão para gerar novos dados
        ttk.Button(control_frame, text="Gerar Novos Dados", 
                  command=self.generate_data).pack(side=tk.LEFT, padx=5)
        
        # Botão para iniciar ordenação
        self.start_button = ttk.Button(control_frame, text="Iniciar Ordenação", 
                                      command=self.start_sorting)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        # Botão para pausar/continuar
        self.pause_button = ttk.Button(control_frame, text="Pausar", 
                                      command=self.toggle_pause, state=tk.DISABLED)
        self.pause_button.pack(side=tk.LEFT, padx=5)
        
        # Controle de velocidade
        ttk.Label(control_frame, text="Velocidade:").pack(side=tk.LEFT, padx=5)
        self.speed_scale = ttk.Scale(control_frame, from_=10, to=500, 
                                    orient=tk.HORIZONTAL, command=self.update_speed)
        self.speed_scale.set(self.speed)
        self.speed_scale.pack(side=tk.LEFT, padx=5)
        
        # Canvas para desenhar as barras
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, 
                               height=self.canvas_height, bg="white")
        self.canvas.pack(pady=10)
        
        # Frame de informações
        info_frame = ttk.Frame(self.root, padding="10")
        info_frame.pack(fill=tk.X)
        
        self.info_label = ttk.Label(info_frame, text="Pronto para ordenar")
        self.info_label.pack()
    
    def generate_data(self):
        # Gerar lista aleatória de números inteiros
        self.data = [random.randint(10, 350) for _ in range(self.data_size)]
        self.draw_data()
        self.info_label.config(text="Novos dados gerados. Pronto para ordenar.")
    
    def draw_data(self, color_array=None):
        # Limpar canvas
        self.canvas.delete("all")
        
        # Calcular dimensões
        max_value = max(self.data) if self.data else 1
        x_start = (self.canvas_width - (self.bar_width + self.spacing) * len(self.data)) / 2
        
        # Desenhar cada barra
        for i, value in enumerate(self.data):
            x0 = x_start + i * (self.bar_width + self.spacing)
            y0 = self.canvas_height - (value / max_value) * (self.canvas_height - 20)
            x1 = x0 + self.bar_width
            y1 = self.canvas_height
            
            # Determinar cor da barra
            if color_array and i in color_array:
                color = color_array[i]
            else:
                color = self.normal_color
                
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black")
            
            # Adicionar valor numérico
            self.canvas.create_text(x0 + self.bar_width/2, y0 - 10, 
                                   text=str(value), font=("Arial", 8))
        
        self.root.update()
    
    def update_speed(self, value):
        self.speed = int(float(value))
    
    def start_sorting(self):
        if not self.sorting:
            self.sorting = True
            self.start_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.NORMAL)
            self.bubble_sort()
    
    def toggle_pause(self):
        self.sorting = not self.sorting
        if self.sorting:
            self.pause_button.config(text="Pausar")
            self.bubble_sort()
        else:
            self.pause_button.config(text="Continuar")
    
    def bubble_sort(self):
        # Implementação do Bubble Sort com visualização passo a passo
        n = len(self.data)
        
        # Usar atributos para manter o estado entre chamadas
        if not hasattr(self, 'i'):
            self.i = 0
            self.j = 0
        
        # Algoritmo Bubble Sort
        if self.i < n - 1:
            if self.j < n - self.i - 1:
                # Destacar elementos sendo comparados
                self.draw_data({self.j: self.comparing_color, 
                               self.j + 1: self.comparing_color})
                self.info_label.config(text=f"Comparando {self.data[self.j]} e {self.data[self.j + 1]}")
                
                # Comparar elementos adjacentes
                if self.data[self.j] > self.data[self.j + 1]:
                    # Trocar elementos
                    self.data[self.j], self.data[self.j + 1] = self.data[self.j + 1], self.data[self.j]
                    self.draw_data({self.j: self.comparing_color, 
                                   self.j + 1: self.comparing_color})
                    self.info_label.config(text=f"Trocando {self.data[self.j + 1]} e {self.data[self.j]}")
                
                self.j += 1
                
                # Agendar próxima iteração
                if self.sorting:
                    self.root.after(self.speed, self.bubble_sort)
            else:
                # Um passe completo foi concluído
                self.draw_data({n - self.i - 1: self.sorted_color})
                self.j = 0
                self.i += 1
                
                if self.sorting:
                    self.root.after(self.speed, self.bubble_sort)
        else:
            # Ordenação concluída
            self.draw_data({i: self.sorted_color for i in range(n)})
            self.info_label.config(text="Ordenação concluída!")
            self.sorting = False
            self.start_button.config(state=tk.NORMAL)
            self.pause_button.config(state=tk.DISABLED)
            
            # Resetar variáveis de estado
            del self.i
            del self.j
            
if __name__ == "__main__":
    root = tk.Tk()
    app = SortingVisualizer(root)
    root.mainloop()