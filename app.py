import streamlit as st
import pandas as pd
import numpy as np

from sample_data import generate_sample_coffee_data, get_sample_excel_bytes
from data_processing import (
    clean_transactions,
    get_basket_df,
    get_product_frequency,
    compute_frequent_itemsets,
    compute_association_rules
)
from styles import apply_custom_css, PRIMARY_MAROON, DARK_MAROON, GOLD_ACCENT
from charts import plot_top_products, plot_frequent_itemsets, plot_rules_scatter

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Analisis Apriori Coffee Shop - Rekomendasi Bundling",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Maroon & Cream CSS styling
apply_custom_css()

# ---------------------------------------------------------
# Sidebar Navigation & Parameter Controls
# ---------------------------------------------------------
st.sidebar.markdown("## ☕ Coffee Shop MBA")
st.sidebar.markdown("<p style='font-size: 0.85rem; color: #E6D5C3;'>Market Basket Analysis - Algoritma Apriori</p>", unsafe_allow_html=True)
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Navigasi Halaman:",
    [
        "🏠 Beranda / Overview",
        "📂 Upload & Eksplorasi Data",
        "📊 Analisis Frekuensi Produk",
        "🧩 Frequent Itemsets (Apriori)",
        "💡 Rules & Rekomendasi Bundling",
        "📈 Kesimpulan & Insight Bisnis"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### ⚙️ Parameter Apriori")

min_support = st.sidebar.slider(
    "Minimum Support (min_support)",
    min_value=0.0005,
    max_value=0.05,
    value=0.001,
    step=0.0005,
    format="%.4f",
    help="Ambang batas frekuensi kemunculan minimum itemset dalam seluruh transaksi."
)

min_confidence = st.sidebar.slider(
    "Minimum Confidence (min_confidence)",
    min_value=0.01,
    max_value=1.0,
    value=0.01,
    step=0.01,
    format="%.2f",
    help="Tingkat kepastian bahwa jika item A dibeli, item B juga dibeli."
)

min_lift = st.sidebar.slider(
    "Minimum Lift Filter",
    min_value=0.5,
    max_value=10.0,
    value=1.0,
    step=0.1,
    help="Lift > 1 menunjukkan hubungan positif antar produk."
)

st.sidebar.markdown("---")
st.sidebar.markdown("<div style='text-align: center; color: #E6D5C3; font-size: 0.8rem;'>Project Data Mining &copy; 2026</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Data Loading Management
# ---------------------------------------------------------
st.sidebar.markdown("---")
data_source = st.sidebar.radio("Sumber Data:", ["Gunakan Data Sample", "Upload File Excel (.xlsx)"])

raw_df = None
if data_source == "Upload File Excel (.xlsx)":
    uploaded_file = st.sidebar.file_uploader("Upload Excel File", type=["xlsx"])
    if uploaded_file is not None:
        try:
            raw_df = pd.read_excel(uploaded_file)
            st.sidebar.success("✅ File berhasil diunggah!")
        except Exception as e:
            st.sidebar.error(f"Gagal membaca file: {e}")
    else:
        st.sidebar.info("Silakan unggah file Excel atau pilih 'Gunakan Data Sample'.")
else:
    # Use built-in realistic sample coffee data
    raw_df = generate_sample_coffee_data(n_transactions=500, random_state=42)
    st.sidebar.success("✅ Menampilkan Data Sample Coffee Shop (500 transaksi)")

# If raw_df is available, process it through the pipeline
df_cleaned = None
transactions = []
basket_df = pd.DataFrame()
freq_df = pd.DataFrame()
frequent_itemsets = pd.DataFrame()
rules_df = pd.DataFrame()

if raw_df is not None:
    try:
        df_cleaned, transactions = clean_transactions(raw_df, column_name="product_detail")
        basket_df = get_basket_df(transactions)
        freq_df = get_product_frequency(basket_df)
        
        with st.spinner("Menjalankan Algoritma Apriori..."):
            frequent_itemsets = compute_frequent_itemsets(basket_df, min_support)
            rules_df = compute_association_rules(frequent_itemsets, min_confidence, min_lift)
    except Exception as e:
        st.error(f"Terjadi kesalahan saat memproses data: {e}")

# ---------------------------------------------------------
# 1. BERANDA / OVERVIEW
# ---------------------------------------------------------
if menu == "🏠 Beranda / Overview":
    st.markdown('<div class="header-title">☕ Analisis Pola Pembelian Konsumen Coffee Shop</div>', unsafe_allow_html=True)
    st.markdown('<div class="header-subtitle">Penggunaan Algoritma Apriori (Market Basket Analysis) untuk Rekomendasi Strategi Bundling Menu</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    # Ringkasan Metrik Utama
    col1, col2, col3, col4 = st.columns(4)
    
    total_tx = len(transactions) if transactions else 0
    total_items = len(basket_df.columns) if not basket_df.empty else 0
    total_itemsets = len(frequent_itemsets) if not frequent_itemsets.empty else 0
    total_rules = len(rules_df) if not rules_df.empty else 0
    
    with col1:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-label">Total Transaksi</div>
                <div class="metric-value">{total_tx:,}</div>
                <div class="metric-desc">Baris transaksi diproses</div>
            </div>
        ''', unsafe_allow_html=True)
        
    with col2:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-label">Total Produk Unik</div>
                <div class="metric-value">{total_items}</div>
                <div class="metric-desc">Varian item menu</div>
            </div>
        ''', unsafe_allow_html=True)
        
    with col3:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-label">Frequent Itemsets</div>
                <div class="metric-value">{total_itemsets}</div>
                <div class="metric-desc">Min. Support: {min_support}</div>
            </div>
        ''', unsafe_allow_html=True)
        
    with col4:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-label">Association Rules</div>
                <div class="metric-value">{total_rules}</div>
                <div class="metric-desc">Min. Conf: {min_confidence}</div>
            </div>
        ''', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Explanation Section
    col_left, col_right = st.columns([3, 2])
    
    with col_left:
        st.markdown('''
        <div class="section-box">
            <div class="section-title">📌 Deskripsi Proyek & Tujuan Bisnis</div>
            <p>
            Dalam industri coffee shop yang kompetitif, memahami kebiasaan dan pola pembelian berdampingan 
            (co-occurrence) konsumen adalah kunci utama untuk meningkatkan <b>Average Order Value (AOV)</b>.
            </p>
            <p>
            Aplikasi dashboard ini memanfaatkan <b>Algoritma Apriori</b> untuk menemukan kombinasi menu 
            yang sering dibeli bersamaan oleh pelanggan. Hasil analisis ini dikonversi secara otomatis menjadi 
            <b>Rekomendasi Bundling Menu</b> dan strategi cross-selling yang siap diterapkan.
            </p>
            <br>
            <div class="section-title">🔄 Alur Analisis Data</div>
            <ol style="margin-left: 1.2rem; line-height: 1.8;">
                <li><b>Upload Dataset:</b> Membaca file Excel (.xlsx) berisi daftar produk transaksi (dipisahkan tanda pipe <code>|</code>).</li>
                <li><b>Data Cleaning & Preprocessing:</b> Memecah string menjadi list produk & menghapus spasi berlebih.</li>
                <li><b>One-Hot Encoding:</b> Menstransformasikan transaksi ke bentuk boolean matrix dengan <code>TransactionEncoder</code>.</li>
                <li><b>Frequent Itemsets (Apriori):</b> Mengidentifikasi kombinasi produk yang memenuhi ambang batas <i>Support</i>.</li>
                <li><b>Association Rules:</b> Menghitung nilai <i>Confidence</i> & <i>Lift</i> untuk menemukan keterikatan antar produk.</li>
                <li><b>Rekomendasi Bundling Visual:</b> Mengubah aturan asosiasi menjadi insight bisnis interaktif.</li>
            </ol>
        </div>
        ''', unsafe_allow_html=True)
        
    with col_right:
        st.markdown('''
        <div class="section-box">
            <div class="section-title">💡 Glosarium Metrik Apriori</div>
            
            <p><b>1. Support</b></p>
            <p style="font-size: 0.9rem; color: #6E5D53;">
            Proporsi transaksi yang mengandung kombinasi produk tertentu dibanding total seluruh transaksi.
            <br><code>Support(A) = Transaksi(A) / Total Transaksi</code>
            </p>
            <hr style="border-top: 1px dashed #E6D5C3;">
            
            <p><b>2. Confidence</b></p>
            <p style="font-size: 0.9rem; color: #6E5D53;">
            Tingkat kepastian bahwa konsumen yang membeli item A juga akan membeli item B.
            <br><code>Confidence(A → B) = Support(A ∩ B) / Support(A)</code>
            </p>
            <hr style="border-top: 1px dashed #E6D5C3;">
            
            <p><b>3. Lift Ratio</b></p>
            <p style="font-size: 0.9rem; color: #6E5D53;">
            Kekuatan hubungan asosiasi. Lift > 1 menandakan pembelian produk A meningkatkan peluang pembeli produk B.
            <br><code>Lift(A → B) = Confidence(A → B) / Support(B)</code>
            </p>
        </div>
        ''', unsafe_allow_html=True)

# ---------------------------------------------------------
# 2. UPLOAD & EKSPLORASI DATA
# ---------------------------------------------------------
elif menu == "📂 Upload & Eksplorasi Data":
    st.markdown('<div class="header-title">📂 Upload & Eksplorasi Data Transaksi</div>', unsafe_allow_html=True)
    st.markdown('<div class="header-subtitle">Pratinjau data mentah, pembersihan string transaksi, dan matriks One-Hot Encoding</div>', unsafe_allow_html=True)
    
    # Download sample file option
    col_dl, col_info = st.columns([1, 3])
    with col_dl:
        sample_bytes = get_sample_excel_bytes()
        st.download_button(
            label="📥 Download Template Excel Sample",
            data=sample_bytes,
            file_name="sample_coffee_transactions.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    with col_info:
        st.info("Format dataset: File Excel (.xlsx) dengan kolom **`product_detail`** di mana setiap baris berisi daftar produk dipisahkan tanda pipe `|` (Contoh: `Caffe Latte | Croissant | Muffin`).")

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    if raw_df is not None:
        tab1, tab2, tab3 = st.tabs(["📄 1. Data Mentah (Raw Excel)", "✂️ 2. Hasil Pembersihan Item", "🔢 3. Basket Matrix (One-Hot Encoded)"])
        
        with tab1:
            st.markdown("### Data Mentah dari Excel")
            st.write(f"Total baris data: **{len(raw_df)}** baris")
            st.dataframe(raw_df.head(50), use_container_width=True)
            
        with tab2:
            st.markdown("### Daftar Item Per Transaksi (Setelah Split & Strip)")
            st.write(f"Total transaksi valid: **{len(transactions)}** transaksi")
            
            # Format preview transactions as table
            tx_preview = pd.DataFrame({
                'ID Transaksi': [f"TX-{i+1:04d}" for i in range(min(50, len(transactions)))],
                'Daftar Produk (List)': [", ".join(tx) for tx in transactions[:50]],
                'Jumlah Item': [len(tx) for tx in transactions[:50]]
            })
            st.dataframe(tx_preview, use_container_width=True)
            
            # Summary stats of basket size
            basket_sizes = [len(tx) for tx in transactions]
            col_s1, col_s2, col_s3 = st.columns(3)
            col_s1.metric("Rata-rata Item per Transaksi", f"{np.mean(basket_sizes):.2f} item")
            col_s2.metric("Maksimum Item dalam 1 Transaksi", f"{np.max(basket_sizes)} item")
            col_s3.metric("Minimum Item dalam 1 Transaksi", f"{np.min(basket_sizes)} item")
            
        with tab3:
            st.markdown("### Basket Matrix DataFrame (`TransactionEncoder`)")
            st.write(f"Ukuran Matriks: **{basket_df.shape[0]}** transaksi × **{basket_df.shape[1]}** produk unik")
            st.dataframe(basket_df.head(50), use_container_width=True)
    else:
        st.warning("Silakan unggah dataset Excel terlebih dahulu melalui sidebar di sebelah kiri.")

# ---------------------------------------------------------
# 3. ANALISIS FREKUENSI PRODUK
# ---------------------------------------------------------
elif menu == "📊 Analisis Frekuensi Produk":
    st.markdown('<div class="header-title">📊 Analisis Frekuensi Penjualan Produk</div>', unsafe_allow_html=True)
    st.markdown('<div class="header-subtitle">Melihat produk coffee & pastry terlaris berdasarkan jumlah kemunculan dalam transaksi</div>', unsafe_allow_html=True)
    
    if not freq_df.empty:
        top_n = st.slider("Pilih Top-N Produk Terlaris:", min_value=3, max_value=len(freq_df), value=min(10, len(freq_df)))
        
        col_chart, col_table = st.columns([3, 2])
        
        with col_chart:
            fig_top = plot_top_products(freq_df, top_n=top_n)
            st.plotly_chart(fig_top, use_container_width=True)
            
        with col_table:
            st.markdown(f"### Tabel Frekuensi Top-{top_n} Produk")
            display_freq = freq_df.head(top_n).copy()
            display_freq['Percentage'] = display_freq['Percentage'].map("{:.2f}%".format)
            display_freq.columns = ['Nama Produk', 'Jumlah Transaksi', 'Persentase Total']
            st.dataframe(display_freq, use_container_width=True, hide_index=True)
            
            st.markdown("""
            <div style="background-color: #FFF8F0; padding: 1rem; border-radius: 8px; border-left: 4px solid #C9A24B; margin-top: 1rem;">
                <small><b>💡 Catatan Analisis:</b> Produk dengan frekuensi tinggi menjadi kandidat ideal sebagai <i>Antecedent</i> (produk pemicu) dalam penawaran paket bundling.</small>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("Belum ada data transaksi yang dapat dianalisis.")

# ---------------------------------------------------------
# 4. FREQUENT ITEMSETS (APRIORI)
# ---------------------------------------------------------
elif menu == "🧩 Frequent Itemsets (Apriori)":
    st.markdown('<div class="header-title">🧩 Analisis Frequent Itemsets (Algoritma Apriori)</div>', unsafe_allow_html=True)
    st.markdown('<div class="header-subtitle">Melihat kombinasi itemset produk yang sering muncul secara bersamaan</div>', unsafe_allow_html=True)
    
    with st.expander("ℹ️ Penjelasan Teknis Algoritma Apriori & Minimum Support"):
        st.markdown("""
        **Algoritma Apriori** bekerja secara bertahap (iteratif):
        1. Menghitung support untuk itemset tunggal (k=1).
        2. Mengeliminasi itemset yang memiliki support di bawah `min_support`.
        3. Menggabungkan itemset yang lolos untuk membentuk kombinasi baru (k=2, k=3, dst).
        4. Mengulang proses sampai tidak ada lagi itemset yang memenuhi batas minimum.
        
        *Mengubah nilai **min_support** pada sidebar akan langsung meng-update jumlah itemset yang ditemukan.*
        """)
        
    if not frequent_itemsets.empty:
        # Length Filter
        available_lengths = sorted(frequent_itemsets['length'].unique().tolist())
        selected_lengths = st.multiselect(
            "Filter berdasarkan Jumlah Item dalam Itemset (length):",
            options=available_lengths,
            default=available_lengths
        )
        
        filtered_itemsets = frequent_itemsets[frequent_itemsets['length'].isin(selected_lengths)].copy()
        
        col_a1, col_a2 = st.columns([3, 2])
        
        with col_a1:
            fig_itemsets = plot_frequent_itemsets(filtered_itemsets, top_n=15)
            if fig_itemsets:
                st.plotly_chart(fig_itemsets, use_container_width=True)
            else:
                st.info("Tidak ada itemset yang memenuhi kriteria filter.")
                
        with col_a2:
            st.markdown(f"### Tabel Frequent Itemsets ({len(filtered_itemsets)} ditemukan)")
            
            # Format dataframe for display
            df_display_itemsets = filtered_itemsets.copy()
            df_display_itemsets['Kombinasi Produk'] = df_display_itemsets['itemsets'].apply(lambda x: ", ".join(list(x)))
            df_display_itemsets['Support'] = df_display_itemsets['support'].map("{:.4f}".format)
            df_display_itemsets['Panjang (length)'] = df_display_itemsets['length']
            
            st.dataframe(
                df_display_itemsets[['Kombinasi Produk', 'Support', 'Panjang (length)']],
                use_container_width=True,
                hide_index=True
            )
            
            # CSV Download Button
            csv_itemsets = df_display_itemsets[['Kombinasi Produk', 'Support', 'Panjang (length)']].to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Itemsets (CSV)",
                data=csv_itemsets,
                file_name=f"frequent_itemsets_supp_{min_support}.csv",
                mime="text/csv"
            )
    else:
        st.warning(f"Tidak ada frequent itemsets yang ditemukan dengan min_support = {min_support}. Coba turunkan nilai min_support di sidebar.")

# ---------------------------------------------------------
# 5. ASSOCIATION RULES & REKOMENDASI BUNDLING
# ---------------------------------------------------------
elif menu == "💡 Rules & Rekomendasi Bundling":
    st.markdown('<div class="header-title">💡 Association Rules & Rekomendasi Bundling Menu</div>', unsafe_allow_html=True)
    st.markdown('<div class="header-subtitle">Hasil ekstraksi aturan asosiasi dan kartu rekomendasi visual bundling menu coffee shop</div>', unsafe_allow_html=True)
    
    if not rules_df.empty:
        # Search and Product Filter
        col_f1, col_f2 = st.columns([2, 2])
        
        all_products = sorted(list(basket_df.columns)) if not basket_df.empty else []
        with col_f1:
            selected_product = st.multiselect("🔍 Filter Aturan Berdasarkan Produk Terkait:", options=all_products)
        with col_f2:
            search_query = st.text_input("🔎 Cari Kata Kunci pada Aturan:", placeholder="Contoh: Latte, Croissant...")
            
        filtered_rules = rules_df.copy()
        
        if selected_product:
            filtered_rules = filtered_rules[
                filtered_rules['antecedents'].apply(lambda x: any(p in x for p in selected_product)) |
                filtered_rules['consequents'].apply(lambda x: any(p in x for p in selected_product))
            ]
            
        if search_query:
            filtered_rules = filtered_rules[
                filtered_rules['rule_label'].str.contains(search_query, case=False, na=False)
            ]
            
        st.write(f"Menampilkan **{len(filtered_rules)}** aturan asosiasi dari total **{len(rules_df)}** rules yang ditemukan.")
        
        # Tabs for Visual Cards, Table, Scatter plot
        tab_cards, tab_table, tab_scatter = st.tabs([
            "☕ Kartu Rekomendasi Bundling (Visual)",
            "📋 Tabel Association Rules Lengkap",
            "📈 Scatter Plot (Support vs Confidence)"
        ])
        
        with tab_cards:
            st.markdown("### 🌟 Kartu Rekomendasi Bundling Menu Berbasis Lift Ratio")
            
            if not filtered_rules.empty:
                # Top rules to present as cards
                top_rules = filtered_rules.head(10)
                
                for idx, row in top_rules.iterrows():
                    antecedents_text = row['antecedents_str']
                    consequents_text = row['consequents_str']
                    lift_val = row['lift']
                    conf_val = row['confidence'] * 100
                    supp_val = row['support'] * 100
                    
                    # Callout headline e.g. "☕ Beli Caffe Latte → Peluang beli Croissant naik 3.2x lipat!"
                    headline = f"☕ Jika pelanggan membeli <b>{antecedents_text}</b>, mereka cenderung membeli <b>{consequents_text}</b>"
                    subhead = f"Peluang pembelian bersama meningkat <b>{lift_val:.2f}x lipat</b> dibanding pembelian terpisah!"
                    
                    natural_insight = (
                        f"<b>Insight Otomatis:</b> Pelanggan yang membeli <i>[{antecedents_text}]</i> cenderung "
                        f"juga membeli <i>[{consequents_text}]</i> (Lift: <b>{lift_val:.2f}x</b>, Confidence: <b>{conf_val:.1f}%</b>, Support: <b>{supp_val:.2f}%</b>)."
                    )
                    
                    st.markdown(f'''
                    <div class="recommendation-card">
                        <div class="recommendation-header">
                            <div class="recommendation-title">Rekomendasi Paket #{idx+1}</div>
                            <div class="badge-container">
                                <span class="badge-lift">🚀 Lift: {lift_val:.2f}x</span>
                                <span class="badge-conf">🎯 Confidence: {conf_val:.1f}%</span>
                                <span class="badge-supp">📊 Support: {supp_val:.2f}%</span>
                            </div>
                        </div>
                        <div class="rule-formula">
                            <div style="font-size: 1.05rem; margin-bottom: 0.3rem;">{headline}</div>
                            <div style="font-size: 0.9rem; color: #7B241C;">{subhead}</div>
                        </div>
                        <div class="rule-natural">
                            {natural_insight}
                        </div>
                    </div>
                    ''', unsafe_allow_html=True)
            else:
                st.info("Tidak ada rekomendasi bundling yang cocok dengan kriteria filter.")
                
        with tab_table:
            st.markdown("### Tabel Association Rules Lengkap")
            
            if not filtered_rules.empty:
                display_rules = filtered_rules[[
                    'antecedents_str', 'consequents_str', 'support', 'confidence', 'lift'
                ]].copy()
                
                display_rules.columns = ['Antecedents (Jika Beli)', 'Consequents (Maka Beli)', 'Support', 'Confidence', 'Lift Score']
                display_rules['Support'] = display_rules['Support'].map("{:.4f}".format)
                display_rules['Confidence'] = display_rules['Confidence'].map("{:.2%}".format)
                display_rules['Lift Score'] = display_rules['Lift Score'].map("{:.2f}".format)
                
                st.dataframe(display_rules, use_container_width=True, hide_index=True)
                
                # CSV Download Button
                csv_rules = display_rules.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Association Rules (CSV)",
                    data=csv_rules,
                    file_name="association_rules_coffee_shop.csv",
                    mime="text/csv"
                )
            else:
                st.info("Tabel kosong.")
                
        with tab_scatter:
            st.markdown("### Interactive Scatter Plot Rules")
            fig_scat = plot_rules_scatter(filtered_rules)
            if fig_scat:
                st.plotly_chart(fig_scat, use_container_width=True)
            else:
                st.info("Tidak ada data untuk grafik scatter plot.")
    else:
        st.warning("Tidak ditemukan Association Rules dengan parameter saat ini. Cobalah untuk menurunkan `min_confidence` atau `min_support` di sidebar.")

# ---------------------------------------------------------
# 6. KESIMPULAN & INSIGHT BISNIS
# ---------------------------------------------------------
elif menu == "📈 Kesimpulan & Insight Bisnis":
    st.markdown('<div class="header-title">📈 Kesimpulan & Strategy Business Insight</div>', unsafe_allow_html=True)
    st.markdown('<div class="header-subtitle">Ringkasan rekomendasi otomatis dari hasil analisis data mining untuk manajemen coffee shop</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    if not rules_df.empty:
        top_3_rules = rules_df.head(3)
        
        st.markdown('''
        <div class="section-box">
            <div class="section-title">💡 Ringkasan Rekomendasi Utama (Generated from Data)</div>
        ''', unsafe_allow_html=True)
        
        for idx, row in top_3_rules.iterrows():
            ant = row['antecedents_str']
            con = row['consequents_str']
            lift = row['lift']
            conf = row['confidence'] * 100
            
            st.markdown(f"""
            - **Rekomendasi Paket Bundling #{idx+1}:** Buat menu paket kombo **[{ant}] + [{con}]**. Pelanggan yang membeli **{ant}** memiliki kepastian **{conf:.1f}%** untuk juga membeli **{con}** (Kekuatan asosiasi: **{lift:.2f}x** lipat dibanding normal).
            """)
            
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Strategic Business Pillars
        st.markdown("### 🎯 4 Pilar Strategi Implementasi Bisnis")
        
        col_b1, col_b2 = st.columns(2)
        
        with col_b1:
            st.markdown(f'''
            <div class="section-box">
                <div class="section-title">🥐 1. Pengembangan Menu Bundling (Combo Package)</div>
                <p>
                Gabungkan produk dengan nilai <b>Lift tinggi</b> ke dalam satu nama menu paket menarik 
                (contoh: <i>"Morning Delight Combo: Latte & Croissant"</i>).
                </p>
                <ul>
                    <li>Berikan potongan harga kecil (5% - 10%) untuk pembelian paket kombo dibanding beli satuan.</li>
                    <li>Paket bundling terbukti menaikkan nilai transaksi rata-rata (AOV) hingga 15-25%.</li>
                </ul>
            </div>
            ''', unsafe_allow_html=True)
            
            st.markdown(f'''
            <div class="section-box">
                <div class="section-title">📍 2. Optimasi Layout & Display Menu</div>
                <p>
                Posisikan produk pastry/snack yang menjadi <i>Consequent</i> tepat di dekat kasir atau di dalam glass display utama.
                </p>
                <ul>
                    <li>Pada menu digital/POS, tampilkan pop-up rekomendasi otomatis saat kasir menginput item pemicu.</li>
                    <li>Tempatkan signage/banner kecil di atas meja kasir yang menonjolkan foto pasangan produk terlaris.</li>
                </ul>
            </div>
            ''', unsafe_allow_html=True)
            
        with col_b2:
            st.markdown(f'''
            <div class="section-box">
                <div class="section-title">🗣️ 3. Pelatihan Cross-Selling Kasir (Script Upselling)</div>
                <p>
                Latih barista/kasir untuk melakukan penawaran verbal secara aktif menggunakan kalimat pemicu yang tepat.
                </p>
                <ul>
                    <li><b>Script Kasir:</b> <i>"Apakah ingin menambahkan Croissant hangat hanya dengan tambahan Rp 12.000 untuk melengkapi Caffe Latte Anda?"</i></li>
                    <li>Targetkan penawaran pada jam-jam sibuk (jam sarapan & waktu santai sore).</li>
                </ul>
            </div>
            ''', unsafe_allow_html=True)
            
            st.markdown(f'''
            <div class="section-box">
                <div class="section-title">🏷️ 4. Promo Dinamis & Program Loyalitas</div>
                <p>
                Manfaatkan insight aturan asosiasi untuk menyusun promo berbasis aplikasi / voucher loyalitas.
                </p>
                <ul>
                    <li>Kirimkan stamp promo digital: "Beli 5 Caffe Latte, Dapatkan Gratis 1 Croissant".</li>
                    <li>Jadwalkan promo khusus pada hari dengan penjualan produk pemicu yang cenderung sepi.</li>
                </ul>
            </div>
            ''', unsafe_allow_html=True)
    else:
        st.warning("Belum ada aturan asosiasi yang terbentuk. Silakan atur parameter Apriori pada sidebar.")
