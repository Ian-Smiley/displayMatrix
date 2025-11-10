from os.path import isfile

class Graph:
    def __init__(self, adj):
        self.adj = adj
        self.num_nodes = 0
        self.num_edges = 0

        # Count nodes, then edges
        for row in self.adj:
            self.num_nodes += 1
            for val in row:
                if val > 0:
                    self.num_edges += 1

    def __repr__(self):
        matrix_str = "\n".join(" ".join(str(val) for val in row) for row in self.adj)
        return f"Adjacency Matrix:\n{matrix_str}\n\nNumber of nodes: {self.num_nodes}\nNumber of edges: {self.num_edges}"

def build_graph_from_file(filename):
    # Read from file
    # Make new matrix to use from file 
    with open(filename, "r") as tom:  # Use the filename parameter
        new_mat = []
        for line in tom:
            line = line.strip()
            if line:  
                u = ord(line[0]) - 65  # Code to convert an uppercase letter 
                v = ord(line[1]) - 65  # at the start of a line of text into an index
                new_mat.append((u, v)) # Appends to the new matrix

    num_nodes = max(max(u, v) for u, v in new_mat) + 1  # Finds highest node index of all edge pairs for total nodes
    adj = [[0] * num_nodes for i in range(num_nodes)]  # Makes a matrix of 0's
    for u, v in new_mat:  # Iterates through each pair of nodes
        adj[u][v] = 1  # Adds a one to location if there is an edge
    return Graph(adj)


def explore(graph, nodes_index, visited):
    # Mark the current node as visited
    visited[nodes_index] = True

    # Iterate through each node to see if it is a neighbor
    for neighbor_index in range(graph.num_nodes):
        # Check if there is an edge and the neighbor hasn't been visited
        if graph.adj[nodes_index][neighbor_index] != 0: # Check if neighbor_index is connected to node_index
            if visited[neighbor_index] == False:
                print(f"{nodes_index} explores {neighbor_index}")
                explore(graph, neighbor_index, visited)


def main():
    graph_location = input("What is the location of your graph? ").strip()

    if not isfile(graph_location):
        print("Not a valid location")
        return
    
    my_test_graph = build_graph_from_file(graph_location)
    print(my_test_graph)


    visited = [False for i in range(my_test_graph.num_nodes)]

    starting_node_string = input("Which node do you want to start at: ").strip()
    #Check if input is not made of only digits
    if not starting_node_string.isdigit():
        print("Cannot start here")
        return
    
    #Convert to integer
    # Makes sure impossible input can't happen
    node_one = int(starting_node_string)
    if node_one < 0: 
        if node_one >= my_test_graph.num_nodes:
            print(f"Input should be between 0 and {my_test_graph.num_nodes - 1}.")
        return
    
    explore(my_test_graph, node_one, visited)

    # Create a list of node indices for all nodes that have been visited
    connected_nodes = [str(i) for i in range(len(visited)) if visited[i]]
    print(f"From your input: {node_one} you can visit these nodes {', '.join(connected_nodes)}")




# Run the program
if __name__ == "__main__":
    main()
