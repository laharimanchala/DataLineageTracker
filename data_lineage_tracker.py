import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os

# Create folder if it doesn't exist
output_folder = r"C:\Users\Lahari\OneDrive\Desktop\DataLineageTracker"
os.makedirs(output_folder, exist_ok=True)

# Define sample data sources
source_data = pd.DataFrame({
    'Source': ['Customer_Data', 'Sales_Data', 'Product_Info', 'Region_Data', 'Merged_Report'],
    'Type': ['CSV', 'CSV', 'DB Table', 'Excel', 'CSV'],
    'Owner': ['Team A', 'Team B', 'DB Admin', 'Analyst', 'ETL Team']
})

# Define sample transformations (data movement paths)
transformations = pd.DataFrame({
    'From': ['Customer_Data', 'Sales_Data', 'Product_Info', 'Region_Data', 'Merged_Report', 'Cleaned_Data', 'Aggregated_Report'],
    'To':   ['Cleaned_Data', 'Sales_Summary', 'Aggregated_Report', 'Merged_Report', 'Aggregated_Report', 'Aggregated_Report', 'Dashboard_View'],
    'Logic': ['Cleaning', 'Summarization', 'Join', 'Merge', 'Aggregation', 'Aggregation', 'Visualization']
})

# Save both datasets (optional)
source_csv = os.path.join(output_folder, "sources.csv")
transform_csv = os.path.join(output_folder, "transformations.csv")

source_data.to_csv(source_csv, index=False)
transformations.to_csv(transform_csv, index=False)

print(f"Sources Loaded: {source_data.shape}")
print(f"Transformations Loaded: {transformations.shape}")

# Create Lineage Graph
G = nx.DiGraph()

for _, row in transformations.iterrows():
    G.add_edge(row['From'], row['To'], logic=row['Logic'])

print(f"Total Lineage Paths: {len(G.edges())}")

# Plot Graph
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=2500, font_size=9, font_weight='bold', arrowsize=20)
edge_labels = nx.get_edge_attributes(G, 'logic')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
plt.title("Automated Data Lineage Tracker", fontsize=14)
plt.show()

# Summary Report
summary = pd.DataFrame({
    "Total Sources": [len(source_data)],
    "Total Targets": [len(set(transformations['To']))],
    "Total Relations": [len(G.edges())]
})

print("\nLineage Summary Report:\n")
print(summary)
print("\n✅ Script executed successfully! All modules completed.")
