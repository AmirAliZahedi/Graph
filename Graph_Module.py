import networkx as nx


class Graph():
    def __init__(self):
        pass
    # node management 

    def add_node(self,graph,nodes:list,):
        if len(nodes) == 0 : raise ValueError("node list is empty")
        for node in nodes :
            graph.add_node(node)
        return graph
            
    def del_node(self,graph,nodes:list):
        if len(nodes) == 0 : raise ValueError("node list is empty")
        for node in nodes :
            if graph.has_node(node):
                graph.remove_node(node)
            else :
                raise ValueError("node dose not exists")
        return graph

    def upd_node(self,graph,node,new_node):
        if graph.has_node(node):
            nx.relabel_nodes(
                graph,
                {node : new_node},
                copy= False
            )
            return graph
        else:
            raise ValueError("node dose not exists")

    # edge management

    def link(self,graph,node_a:list,node_b:list,):
        self.val_edges(node_a,node_b)
        graph.add_edges_from(zip(node_a,node_b))
        return graph

    def unlink(self,graph,node_a:list,node_b:list):
        self.val_edges(node_a,node_b)
        graph.remove_edges_from(zip(node_a,node_b))
        return graph



    def val_edges(self,node_a:list,node_b,step:int=None):
        if len(node_a) == 0 or len(node_b) == 0 :
            raise ValueError("node lists can not be empty")
        if step == 1:
            return None
        if len(node_a) != len(node_b) :
            raise ValueError("node lists should be in equal size")



    def link_to(self,graph,node_a:list,node_b:list,):
        self.val_edges(node_a,node_b,step=1)
        graph.add_edges_from(
            (a,b)
            for a in node_a
            for b in node_b
        )
        return graph


    def unlink_to(self,graph,node_a:list,node_b:list):
        self.val_edges(node_a,node_b,step=1)
        graph.remove_edges_from(
            (a,b)
            for a in node_a
            for b in node_b
        )
        return graph
    def link_all(self,graph,node_to):
        if graph.has_node(node_to) :
            for node in graph.nodes :
                if node != node_to :
                    graph.add_edge(node_to,node)
            return graph
        else :
            raise ValueError(f"graph has not {node_to}")


    def unlink_all(self,graph,node_to,):
        if graph.has_node(node_to) :
            graph.remove_edges_from(list(graph.out_edges(node_to)))

            return graph
        else :
            raise ValueError(f"graph has not {node_to}")



    # neighbors and degree 

    def neighbors(self,graph,node,All:bool=None):
        if graph.has_node(node):
            if All == True : 
                return graph.all_neighbors(node)
            return graph.neighbors(node)
        else :
            raise ValueError (f"graph has not {node}")



    def missing_nodes(self,graph,nodes:list,missed:bool=None):
        missing =  [node for node in nodes if not graph.has_node(node)]
        if missed == True :
            return missing
        if missing : 
            raise  ValueError(f"nodes do not exists in graph : {missing}")
        else:
            pass

    def degree(self,graph,nodes:list):
        self.missing_nodes(graph,nodes)
        return dict(graph.degree(nodes))


    # operations

    def add(self,graph_a,graph_b):
        graph_c = nx.compose(graph_a,graph_b)
        return graph_c 


    
    def sub_graph(self,graph,nodes):
        self.missing_nodes(graph,nodes)
        return graph.subgraph(nodes)




    


        



