import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Define components for the architecture diagram
layers = {
    "Client (Mobile/Web App)": ["React Native / Flutter"],
    "API & Backend": ["FastAPI / Node.js"],
    "Streaming & Messaging": ["Kafka / Pulsar"],
    "Processing": ["Spark Streaming", "Airflow", "Lambda Functions"],
    "Storage": ["PostgreSQL / BigQuery", "S3 / GCS"],
    "Analytics & Modeling": ["dbt", "MLflow", "TensorFlow"],
    "Monitoring & Alerts": ["Prometheus", "Grafana", "CloudWatch"],
    "Visualization & Dashboards": ["Superset", "Metabase", "Looker"]
}

fig, ax = plt.subplots(figsize=(14, 10))
y = 8

colors = plt.cm.viridis(range(0, 256, int(256 / len(layers))))
legend_handles = []

for i, (layer, components) in enumerate(layers.items()):
    color = colors[i]
    ax.text(0.5, y, layer, fontsize=12, fontweight='bold',
            ha='center', bbox=dict(facecolor=color, alpha=0.6))
    for comp in components:
        y -= 0.4
        ax.text(0.5, y, comp, fontsize=11, ha='center', bbox=dict(facecolor='white', edgecolor=color, boxstyle='round,pad=0.3'))
    y -= 0.6

ax.set_xlim(0, 1)
ax.set_ylim(0, 9)
ax.axis('off')
plt.title("Architecture of App", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()