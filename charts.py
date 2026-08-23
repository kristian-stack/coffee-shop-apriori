import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

PRIMARY_MAROON = "#7B241C"
DARK_MAROON = "#4A1518"
GOLD_ACCENT = "#C9A24B"
LIGHT_CREAM = "#FAF3E7"
CARD_CREAM = "#FFF8F0"

def plot_top_products(freq_df, top_n=10):
    """
    Creates an interactive Plotly bar chart displaying the Top-N bestseller products.
    """
    top_df = freq_df.head(top_n).sort_values(by='Frequency', ascending=True)
    
    fig = px.bar(
        top_df,
        x='Frequency',
        y='Product',
        orientation='h',
        text='Frequency',
        color='Frequency',
        color_continuous_scale=[[0, "#C9A24B"], [0.5, "#9E2A2B"], [1.0, "#4A1518"]],
        labels={'Frequency': 'Jumlah Transaksi', 'Product': 'Nama Produk'}
    )
    
    fig.update_traces(
        texttemplate='%{text}',
        textposition='outside',
        marker_line_color=DARK_MAROON,
        marker_line_width=1,
        hovertemplate='<b>%{y}</b><br>Frekuensi: %{x} transaksi<br>Persentase: %{customdata:.2f}%<extra></extra>',
        customdata=top_df['Percentage']
    )
    
    fig.update_layout(
        title=dict(
            text=f"☕ Top {top_n} Produk Terlaris",
            font=dict(size=18, color=DARK_MAROON, family="Poppins")
        ),
        paper_bgcolor=CARD_CREAM,
        plot_bgcolor=CARD_CREAM,
        margin=dict(l=20, r=40, t=50, b=20),
        xaxis=dict(showgrid=True, gridcolor="#E6D5C3", title="Frekuensi Kemunculan"),
        yaxis=dict(title=""),
        coloraxis_showscale=False,
        font=dict(family="Poppins")
    )
    return fig

def plot_frequent_itemsets(itemsets_df, top_n=15):
    """
    Plots the top frequent itemsets found by Apriori algorithm.
    """
    if itemsets_df.empty:
        return None
        
    df_plot = itemsets_df.head(top_n).copy()
    df_plot['itemsets_label'] = df_plot['itemsets'].apply(lambda x: " + ".join(list(x)))
    df_plot = df_plot.sort_values(by='support', ascending=True)
    
    fig = px.bar(
        df_plot,
        x='support',
        y='itemsets_label',
        orientation='h',
        color='length',
        color_continuous_scale=[[0, "#D4AC0D"], [1.0, "#7B241C"]],
        labels={'support': 'Nilai Support', 'itemsets_label': 'Itemset', 'length': 'Jumlah Item'}
    )
    
    fig.update_traces(
        hovertemplate='<b>%{y}</b><br>Support: %{x:.4f}<br>Panjang Itemset: %{marker.color}<extra></extra>',
        marker_line_color=DARK_MAROON,
        marker_line_width=1
    )
    
    fig.update_layout(
        title=dict(
            text=f"📊 Top {top_n} Frequent Itemsets (Apriori)",
            font=dict(size=18, color=DARK_MAROON, family="Poppins")
        ),
        paper_bgcolor=CARD_CREAM,
        plot_bgcolor=CARD_CREAM,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis=dict(showgrid=True, gridcolor="#E6D5C3", title="Support (Frekuensi Relatif)"),
        yaxis=dict(title=""),
        font=dict(family="Poppins")
    )
    return fig

def plot_rules_scatter(rules_df):
    """
    Creates an interactive scatter plot of Support vs Confidence colored by Lift.
    """
    if rules_df.empty:
        return None
        
    fig = px.scatter(
        rules_df,
        x='support',
        y='confidence',
        size='lift',
        color='lift',
        hover_name='rule_label',
        color_continuous_scale=[[0, "#E8D8C8"], [0.5, "#C9A24B"], [1.0, "#7B241C"]],
        labels={
            'support': 'Support',
            'confidence': 'Confidence',
            'lift': 'Lift Score'
        },
        size_max=28
    )
    
    fig.update_traces(
        marker=dict(line=dict(width=1, color=DARK_MAROON)),
        hovertemplate='<b>Aturan:</b> %{hovertext}<br>' +
                      '<b>Support:</b> %{x:.4f}<br>' +
                      '<b>Confidence:</b> %{y:.2%}<br>' +
                      '<b>Lift Score:</b> %{marker.color:.2f}x<extra></extra>'
    )
    
    fig.update_layout(
        title=dict(
            text="🔍 Scatter Plot: Support vs Confidence (Warna & Ukuran berdasarkan Lift)",
            font=dict(size=18, color=DARK_MAROON, family="Poppins")
        ),
        paper_bgcolor=CARD_CREAM,
        plot_bgcolor=CARD_CREAM,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis=dict(showgrid=True, gridcolor="#E6D5C3", title="Support"),
        yaxis=dict(showgrid=True, gridcolor="#E6D5C3", title="Confidence", tickformat=".0%"),
        font=dict(family="Poppins")
    )
    return fig
