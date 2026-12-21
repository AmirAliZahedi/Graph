import matplotlib.pyplot as plt
import networkx as nx
import random

from Graph_Colors import ColorPalettes


class Plot():
    def __init__(self):
        self.colors = ColorPalettes()

    def plot(self,graph,palet:str=None,layout:str=None,graph_name:str=None):

        colors_dict = {
            "def" : self.colors.default,
            "bold" : self.colors.bold,
            "neon" : self.colors.neon,
            "flur" : self.colors.fluorescent,
            "flat" : self.colors.flat,
            "tail": self.colors.tailwind,
            "tabl" : self.colors.tableau,
            "pastel": self.colors.pastel,
            'seaborn' : self.colors.seaborn,
        }
        layout_dict = {
                "sp" : nx.spring_layout,
                "sc" : nx.spectral_layout,
                "ka" : nx.kamada_kawai_layout,
                "cr" : nx.circular_layout,
                "sh" : nx.shell_layout,
                "sr" : nx.spiral_layout
            }
        name = graph_name if graph_name is not None else "graph" 
        color_palet = colors_dict.get(palet,self.colors.default)

        fig, ax = plt.subplots(figsize=(8, 6))
        fig.patch.set_facecolor("#1f1f1f")
        ax.set_facecolor("#1f1f1f")
        ax.axis("off")

        layout_func = layout_dict.get(layout, nx.kamada_kawai_layout)
        pos = layout_func(graph)
    
        node_colors =[random.choice(color_palet) for _ in graph.nodes()]
        nx.draw_networkx_nodes(
            graph,
            pos,
            node_size=200,
            node_color=node_colors,
            ax=ax
        )
        nx.draw_networkx_edges(
            graph,
            pos,
            ax=ax,
            arrows=True,
            arrowstyle="-|>",
            arrowsize=15,
            edge_color="#FFFFFF"
        )

        for n,(x,y) in pos.items():
            ax.text(
                x,y +0.08,
                n,
                fontsize=10,
                color="white",
                ha ="center",
                va ="center"
            )

        plt.title("graph",color="white")  
        plt.show()
        






    






    










    



            




            

