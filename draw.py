import openpyxl
import numpy as np
from pylab import mpl
import networkx as nx
import matplotlib.pyplot as plt
 
mpl.rcParams['font.sans-serif'] = ['SimHei']
mpl.rcParams['axes.unicode_minus']=False

def auto_wrap(txt):
    if (len(txt) > 3 and txt != 'Keep'):
        return txt[:-2] + '\n' + txt[-2:]
    else:
        return txt
    

def auto_wrap_separate(txt):
    if (len(txt) > 4 and 'Keep' not in txt):
        return txt[:-3] + '\n' + txt[-3:]
    else:
        return txt


def node_size(G):
    return [int(pow(nx.degree(G, node) * 8000, 0.8)) + 3000 for node in G.nodes()]


def node_size_separate(G):
    return [int(pow(nx.degree(G, node) * 5000, 0.8)) + 1500 for node in G.nodes()]


def draw_graph():
    results = []
    rf = openpyxl.load_workbook('result.xlsx')['Sheet1']
    weights = {
        "ocr_key": 3,
        "ocr_subkey": 1,
        "iu_key": 2,
        "iu_subkey": 1,
        "relation": 3,
    }
    for i in range(2, rf.max_row + 1):
        for j in range(1, weights[rf.cell(row = i, column = 10).value] + 1):
            results.append(f'{rf.cell(row = i, column = 1).value},{rf.cell(row = i, column = 2).value}')    
    unique_results, counts = np.unique(results, return_counts = True)
    result_stat = dict(zip(unique_results, counts))
    for key in result_stat:
        result_stat[key] -= 7
    
    plt.figure(figsize = (30, 30))
    G = nx.DiGraph()
    for result in result_stat:
        if result_stat[result] > 0:
            source, target = result.split(',')
            G.add_edge(auto_wrap(source), auto_wrap(target), weight = result_stat[result])
    pos = nx.shell_layout(G)
    
    nx.draw_networkx_nodes(
        G, pos,
        node_size = node_size(G),
        node_color = [nx.degree(G, node) for node in G.nodes()],
        cmap = plt.cm.get_cmap('BuPu', 30),
        vmin = 0,
        vmax = 20,
        edgecolors = 'gray',
        alpha = 0.8,
    )
    
    edge_low = [(s, t) for (s, t, d) in G.edges(data = True) if d['weight'] <= 2]
    edge_mid = [(s, t) for (s, t, d) in G.edges(data = True) if d['weight'] > 2 and d['weight'] <= 5]
    edge_high = [(s, t) for (s, t, d) in G.edges(data = True) if d['weight'] > 5]
    nx.draw_networkx_edges(
        G, pos,
        edgelist = edge_low,
        edge_color = '#DDDDDD',
        width = 1,
        alpha = 0.4,
        arrowsize = 15,
        min_source_margin = 15,
        min_target_margin = 15,
        node_size = node_size(G),
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist = edge_mid,
        edge_color = '#BBBBBB',
        width = 2,
        alpha = 0.5,
        arrowsize = 20,
        min_source_margin = 20,
        min_target_margin = 20,
        node_size = node_size(G),
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist = edge_high,
        edge_color = '#444444',
        width = [int(pow(d['weight'], 0.5)) for (s, t, d) in G.edges(data = True) if d['weight'] > 5],
        alpha = 0.8,
        arrowsize = 20,
        min_source_margin = 20,
        min_target_margin = 20,
        node_size = node_size(G),
    )

    for node in G.nodes():
        nx.draw_networkx_labels(
            G, pos,
            labels = {node: node},
            font_size = int(pow(nx.degree(G, node) * 8, 0.6)) + 25,
            font_color = 'black',
            font_weight = 'bold'
        )
    '''
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels = edge_labels)
    '''
    
    plt.savefig('graph.png')


def draw_graph_separate():
    results = []
    rf = openpyxl.load_workbook('result.xlsx')['Sheet1']
    weights = {
        "ocr_key": 3,
        "ocr_subkey": 1,
        "iu_key": 2,
        "iu_subkey": 1,
        "relation": 3,
    }
    for i in range(2, rf.max_row + 1):
        for j in range(1, weights[rf.cell(row = i, column = 10).value] + 1):
            results.append(f'{rf.cell(row = i, column = 1).value}s,{rf.cell(row = i, column = 2).value}t')    
    unique_results, counts = np.unique(results, return_counts = True)
    result_stat = dict(zip(unique_results, counts))
    for key in result_stat:
        result_stat[key] -= 7
    
    plt.figure(figsize = (25, 37))
    G = nx.DiGraph()
    for result in result_stat:
        if result_stat[result] > 0:
            source, target = result.split(',')
            G.add_edge(auto_wrap_separate(source), auto_wrap_separate(target), weight = result_stat[result])
    
    node_source = [node for node in G.nodes() if node[-1] == 's']
    node_target = [node for node in G.nodes() if node[-1] == 't']
    pos = {}
    for i, node in enumerate(node_source):
        pos[node] = np.array([0, i * 1.65])
    for i, node in enumerate(node_target):
        pos[node] = np.array([1, i])
    
    nx.draw_networkx_nodes(
        G, pos,
        node_size = node_size_separate(G),
        node_color = [nx.degree(G, node) for node in G.nodes()],
        cmap = plt.cm.get_cmap('BuPu', 30),
        vmin = 0,
        vmax = 20,
        edgecolors = 'gray',
        alpha = 0.8,
    )
    
    edge_low = [(s, t) for (s, t, d) in G.edges(data = True) if d['weight'] <= 6]
    edge_mid = [(s, t) for (s, t, d) in G.edges(data = True) if d['weight'] > 6 and d['weight'] <= 12]
    edge_high = [(s, t) for (s, t, d) in G.edges(data = True) if d['weight'] > 12]
    nx.draw_networkx_edges(
        G, pos,
        edgelist = edge_low,
        edge_color = '#DDDDDD',
        width = 1,
        alpha = 0.4,
        arrowsize = 15,
        min_source_margin = 15,
        min_target_margin = 15,
        node_size = node_size_separate(G),
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist = edge_mid,
        edge_color = '#BBBBBB',
        width = 2,
        alpha = 0.5,
        arrowsize = 20,
        min_source_margin = 20,
        min_target_margin = 20,
        node_size = node_size_separate(G),
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist = edge_high,
        edge_color = '#444444',
        width = [int(pow(d['weight'], 0.4)) for (s, t, d) in G.edges(data = True) if d['weight'] > 12],
        alpha = 0.8,
        arrowsize = 20,
        min_source_margin = 20,
        min_target_margin = 20,
        node_size = node_size_separate(G),
    )

    for node in G.nodes():
        nx.draw_networkx_labels(
            G, pos,
            labels = {node: node[:-1]},
            font_size = int(pow(nx.degree(G, node) * 5, 0.6)) + 15,
            font_color = 'black',
            font_weight = 'bold'
        )
    '''
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels = edge_labels)
    '''
    
    plt.savefig('graph_separate.png')


if __name__ == '__main__':
    # draw_graph()
    draw_graph_separate()
