from File_Module import File as _File_ 
from Graph_Module import Graph as _Graph_
from Plot_Module import Plot as _Plot_
import networkx as nx


class Graph():
    def __init__(self,file_name:str=None):
        self.Graph = _Graph_()
        self.File = _File_()
        self.Plot = _Plot_()
        if file_name:
            self.File.create_file(file_name,set_active=True,ignore=True)
        else : 
            self.File.create_file("main.graph",set_active=True,ignore=True)

    # file operations

    def create_file(self,file_name:str):
        self.File.create_file(file_name,set_active=True,ignore=True)

    def delete_file(self,file_name:str):
        self.File.delete_file(file_name)

    def select_file(self,file_name:str):
        self.File.select_file(file_name)


    def file_list(self): 
        return self.File.show_file_list()

    
    @property
    def active_file(self):
        return self.File.active_file
    @active_file.setter
    def active_file(self,file_name:str):
        return self.select_file(file_name)



    # graph operations 

    def create_graph(self,graph_name):
        data = self.File.load()
        if graph_name not in data:
            data[graph_name] = nx.DiGraph()
            self.File.save(data)
        else :
            pass
        self._graph = graph_name
        return True

    def delete_graph(self,graph_name:str=None):
        data = self.File.load()
        target = graph_name if graph_name is not None else getattr(self, "_graph", None)
        if target is None or target not in data:
            raise KeyError(f"Graph {target} not found")
        del data[target]
        self.File.save(data)
        if getattr(self, "_graph", None) == target:
            del self._graph
        return True

    def select_graph(self,graph_name:str):
        data = self.File.load()
        if self.exists_graph(graph_name,data):
            self._graph = graph_name
        else :
            raise NameError(f"graph {graph_name} not found")

    def exists_graph(self,graph_name:str,data=None):
        data = self.File.load() if data is None else data
        if graph_name in data :
            return True 
        else :
            return False

    def show_graph(self,graph_name:str):
        if self.exists_graph(graph_name):
            graph =self.File.load().get(graph_name)
            return {
                "nodes" : list(graph.nodes),
                "edges" : list(graph.edges)
            }
        else :
            raise NameError(f"graph {graph_name} not found")


    def show_graph_list(self):
        data = self.File.load()
        return list(data.keys())

    def check_graph(self,data,graph_name:str=None,):
        if graph_name is not None:
            if graph_name not in data:
                raise KeyError(f"Graph {graph_name} not found")

            self._graph = graph_name

        if not hasattr(self, "_graph"):
            raise ValueError("No graph selected")

        if self._graph not in data:
            raise KeyError(f"selected graph {self._graph} no longer exists")

        return True



    @property
    def active_graph(self):
        return self._graph
    @active_graph.setter
    def active_graph(self,graph_name):
        data = self.File.load()
        self.check_graph(data,graph_name)






    def loader(self,func:str,args:dict,graph_name:str=None):
        graph , data = self.graph_loader(graph_name)
        funcs = {
            "add" : self.Graph.add_node,
            "del" : self.Graph.del_node,
            "upd" : self.Graph.upd_node,
            "lnk" : self.Graph.link,
            "unk" : self.Graph.unlink,
            "lnk_to" : self.Graph.link_to,
            "unk_to" : self.Graph.unlink_to,
            "lnk_a" : self.Graph.link_all,
            "unk_a" : self.Graph.unlink_all
        }
        if func not in list(funcs.keys()):
            raise KeyError("fucntion dose not exists")
        graph = funcs[func](graph,**args)
        self.File.save(data)
    

    def graph_loader(self,graph_name:str=None):
        data = self.File.load()
        if graph_name : 
            self.check_graph(data,graph_name)
        return  data[self._graph] , data




    # node operations 

    def add_node(self,nodes:list,graph_name:str=None):
        args = {
            "nodes" :nodes
        }
        return self.loader("add",args,graph_name)


    def del_node(self,nodes:list,graph_name:str=None):
        args = {
                    "nodes" :nodes
                }
        return self.loader("del",args,graph_name)
        
    def upd_node(self,node , new_node,graph_name:str=None):
        args = {
                "node" : node,
                "new_node" :  new_node,
        }
        return self.loader("upd",args,graph_name)




    # edge operations 

    def link(self,node_a:list,node_b:list,graph_name:str=None):
        args = {
                "node_a" :node_a,
                "node_b" :node_b,
                }
        return self.loader("lnk",args,graph_name)
                
    def unlink(self,node_a:list,node_b:list,graph_name:str=None):
        args = {
                "node_a" :node_a,
                "node_b" :node_b,
                }
        return self.loader("unk",args,graph_name)


        
    def link_to(self,node_a:list,node_b:list,graph_name:str=None):
        args = {
                "node_a" :node_a,
                "node_b" :node_b,
                }
        return self.loader("lnk_to",args,graph_name)
    
    def unlink_to(self,node_a:list,node_b:list,graph_name:str=None):
        args = {
                "node_a" :node_a,
                "node_b" :node_b,
                }
        return self.loader("unk_to",args,graph_name)


    def link_all(self,node_to,graph_name:str=None):
        args = {
                "node_to" :node_to,
                }
        return  self.loader("lnk_a",args,graph_name)
        
        
    def unlink_all(self,node_to,graph_name:str=None):
        args = {
                "node_to" :node_to,
                }
        return self.loader("unk_a",args,graph_name)

    




    def plot(self,palet:str=None,layout:str=None):
        data = self.File.load()
        graph = data[self._graph]
        self.Plot.plot(graph,palet,layout,self._graph)

    def neighbors(self,node,graph_name:str=None,All:bool=None):
        data  = self.File.load()
        self.check_graph(data,graph_name)
        graph = data[graph_name]
        neighbors = graph.neighbors(graph,node,All)
        return neighbors





    def add_graphs(self,graph_name_A:str,graph_name_B:str,graph_name_C:str=None):
        data = self.File.load()
        if graph_name_A in data and graph_name_B in data :
            graph_A = data[graph_name_A]
            graph_B = data[graph_name_B]
        else :
            raise ValueError("graph dose not exists")
        if graph_name_C is not None :
            if graph_name_C not in data:
                name =   graph_name_C 
            else : 
                raise NameError(f"there is a graph with {graph_name_C} name in this file")
        else :
            name = graph_name_A + '_' + graph_name_B
        new_graph = self.Graph.add(graph_A,graph_B)
        data[name] = new_graph
        return self.File.save(data)








        

        

    






        
    
        


        

  