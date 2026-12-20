import networkx as nx
import pickle
import pathlib
from Graph_Colors import ColorPalettes
import matplotlib.pyplot as plt
import random




class Graph_manager:
    def __init__(self,path_name:str):
        self.base = pathlib.Path(__file__).resolve().parent
        self.path = self.base / path_name

        self.create_file()


    def create_file(self,file_name:str=None):
        if file_name is not None :
            self.path = self.base / file_name 

        if self.path.exists() and  self.path.is_dir() :
            self.path = self.path / "graph.pkl"

        self.path.parent.mkdir(parents=True ,exist_ok=True)

        if not self.path.exists():
            with open(self.path, "wb") as f:
                pickle.dump({}, f)
                return True

            
    def change_file(self,file_name:str):
        temp_path = self.base / file_name if file_name is not None else self.path
        if temp_path.exists():
            self.path = temp_path
            return True 
        else :
            raise FileNotFoundError(f"file {file_name} not found")

        
    def delete_file(self,file_name:str=None):
        temp_path = self.base / file_name if file_name is not None else self.path
        if temp_path.exists() :
            self.path = temp_path
            self.path.unlink()
            return True
        else: 
            raise FileNotFoundError(f"file : {file_name} not found")


    def show_file_list(self):
        return [
            str(f.relative_to(self.base))
            for f in self.base.rglob("*")
            if f.is_file() and f.suffix == ".pkl"
        ]


    def load(self,file_name:str=None):
        temp_path = self.base / file_name if file_name is not None else self.path
        if not temp_path.exists() : 
            raise FileNotFoundError(f"file : {file_name} not found")
        else :
            self.path = temp_path
            with open(self.path,"rb") as f: 
                return pickle.load(f)
            

    def save(self,data,file_name:str=None,):
        temp_path = self.base / file_name if file_name is not None else self.path
        if not temp_path.exists() : 
            raise FileNotFoundError(f"file : {file_name} not found")
        else :  
            self.path = temp_path
            with open(self.path,"wb") as f :
                pickle.dump(data,f)
                return True


    def create_graph(self,graph_name:str=None):
        data = self.load()
        if graph_name not in data:
            data[graph_name] = nx.DiGraph()
            self.save(data)
        self.graph = graph_name
        return True


    def exsit_graph(self,graph_name:str,data=None):
        data = self.load() if data is None else data
        if graph_name in data :
            return True 
        else :
            return False

        
    def delete_graph(self, graph_name: str = None):
        data = self.load()
        target = graph_name if graph_name is not None else getattr(self, "graph", None)
        if target is None or target not in data:
            raise KeyError(f"Graph {target} not found")
        del data[target]
        self.save(data)
        if getattr(self, "graph", None) == target:
            del self.graph
        return True


    def select_graph(self,graph_name:str):
        data = self.load()
        if self.exsit_graph(graph_name,data):
            self.graph = graph_name
        else :
            raise NameError(f"graph {graph_name} not found")


    def show_graph(self,graph_name:str):
        if self.exsit_graph(graph_name):
            graph =self.load().get(graph_name)
            return {
                "nodes" : list(graph.nodes),
                "edges" : list(graph.edges)
            }
        else :
            raise NameError(f"graph {graph_name} not found")


    def show_graph_list(self):
        return list(self.load().keys())


    def check_graph(self,data,graph_name:str=None,):
        if graph_name is not None:
            if graph_name not in data:
                raise KeyError(f"Graph {graph_name} not found")

            self.graph = graph_name

        if not hasattr(self, "graph"):
            raise ValueError("No graph selected")

        if self.graph not in data:
            raise KeyError(f"Selected graph {self.graph} no longer exists")

        return True

        

    def add_node(self,nodes:list,graph_name:str=None):
        assert len(nodes)>0  , "nodes can not be empty"
        data = self.load()
        self.check_graph(data,graph_name)
        nodes = list(filter(lambda node : isinstance(node,str),nodes))
        graph = data[self.graph]
        for node in nodes :
            graph.add_node(node)
        data[self.graph] = graph 
        self.save(data)


    def del_node(self,nodes:list,graph_name:str=None):
        assert len(nodes)>0  , "nodes can not be empty"
        data = self.load()
        self.check_graph(data,graph_name)
        nodes = list(filter(lambda node : isinstance(node,str),nodes))
        graph = data[self.graph]
        for node in nodes :
            if graph.has_node(node):
                    graph.remove_node(node)
        data[self.graph] = graph 
        self.save(data)

 
    def edit_node(self,old_node:str,new_node:str,graph_name:str=None):
        data = self.load()
        self.check_graph(data,graph_name)
        graph =data[self.graph]
        if not graph.has_node(old_node) :
            raise KeyError(f"node {old_node} not found")
        elif graph.has_node(new_node):
            raise KeyError(f"new node : {new_node} already exist")
        else :
            nx.relabel_nodes(
                graph,
                {old_node : new_node},
                copy= False
            )
        self.save(data)



    def validate_edges(self,node_a:list,node_b:list):
         
            if len(node_a) == 0  or len(node_b)==0:
                raise ValueError("Node lists can not be empty")
            if len(node_a) != len(node_b):
                raise ValueError("Lists should be in same size")
            if not all(isinstance(node,str) for node in node_a + node_b):
                raise TypeError("All nodes should be string")


    def link(self,node_a:list,node_b:list,graph_name:str=None):
        self.validate_edges(node_a,node_b)
        data = self.load()
        self.check_graph(data,graph_name)
        graph = data[self.graph]
        graph.add_edges_from(zip(node_a,node_b))
        self.save(data)

    def unlink(self,node_a:list, node_b:list,graph_name:str=None):
        self.validate_edges(node_a,node_b)
        data = self.load()
        self.check_graph(data,graph_name)
        graph = data[self.graph]
        graph.remove_edges_from(zip(node_a,node_b))
        self.save(data)

    def plot(self,graph_name:str=None,palet:str=None,layout:str=None):
        data = self.load()

        self.check_graph(data,graph_name)
        colors = ColorPalettes()

        graph = data.get(self.graph)

        colors_dict = {
            "def" : colors.default,
            "bold" : colors.bold,
            "pastel": colors.pastel,
            "flat": colors.flat,
            "tailwind": colors.tailwind,
            "tableau" : colors.tableau,
            'seaborn' : colors.seaborn,
            "neon" : colors.neon_palette,
            "flu" : colors.fluorescent
        }
        color_palet = colors_dict.get(palet,colors.default)

        fig, ax = plt.subplots(figsize=(8, 6))
        fig.patch.set_facecolor("#1f1f1f")
        ax.set_facecolor("#1f1f1f")
        ax.axis("off")
        layout_dict = {
            "sp" : nx.spring_layout,
            "sc" : nx.spectral_layout,
            "ka" : nx.kamada_kawai_layout,
            "cr" : nx.circular_layout,
            "sh" : nx.shell_layout,
        }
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

        plt.title(self.graph,color="white")  
        plt.show()
        






    






    










    



            




            
