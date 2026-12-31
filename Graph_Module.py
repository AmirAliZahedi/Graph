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

    def neighbors(self,graph,node,)->dict:
        if graph.has_node(node):
            neighbors = list(graph.neighbors(node))
            return neighbors
        else :
            raise ValueError (f"graph has not {node}")




    def degree(self,graph,nodes:list):
        """
        # Degree 
        Function input  :  a list of graph nodes 
        \\
        Function output :  a dictionary of nodes and their degrees
        """
        if all(graph.has_node(node) for node in nodes) :
            return dict(graph.degree(nodes))
        else : 
            raise ValueError("node do not exists")


    # operations

    def add(self,graph_a,graph_b):
        graph_c = nx.compose(graph_a,graph_b)
        return graph_c 
    
    def sub_graph(self,nodes:list,graph):
        if not all(node in graph.nodes for node in nodes):
            raise ValueError("One or more nodes do not exist in the graph.")
        sub_graph  = nx.DiGraph()
        sub_graph.nodes = nodes 
        sub_edges = [] 
        for edge in graph.edges :
            if edge[0] in nodes and edge[1] in nodes :
                sub_edges.append((edge[0],edge[1]))
        sub_graph.add_edges_from(sub_edges)
        return sub_graph
            




    


        



