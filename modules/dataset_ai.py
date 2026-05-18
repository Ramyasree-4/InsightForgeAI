import streamlit as st
from utils.ai_engine import engine
from utils.database import get_connection
from utils.data_utils import load_dataset

try:
    import pandas as pd
except ImportError:
    pd = None


def _format_fallback_stats(dataset):
    rows = dataset.get("rows", [])
    columns = dataset.get("columns", [])
    missing = {
        col: sum(1 for row in rows if row.get(col) in [None, "", "nan"])
        for col in columns
    }
    return {
        "rows": len(rows),
        "columns": len(columns),
        "missing_values": missing,
    }


def _dataset_sample_text(dataset, sample_count=3):
    rows = dataset.get("rows", [])
    columns = dataset.get("columns", [])
    sample_rows = rows[:sample_count]
    lines = []
    for row in sample_rows:
        row_data = {col: row.get(col) for col in columns}
        lines.append(str(row_data))
    return "\n".join(lines)


def render_dataset_ai():
    st.markdown("<h1 class='gradient-text'>Dataset Intelligence</h1>", unsafe_allow_html=True)
    st.write("Upload CSV or Excel files for automatic analysis and AI insights.")

    uploaded_file = st.file_uploader("Upload Dataset", type=["csv", "xlsx"])

    if uploaded_file is not None:
        try:
            if uploaded_file.name.lower().endswith(".csv"):
                if pd is not None:
                    df = pd.read_csv(uploaded_file)
                    st.session_state["dataset"] = df
                else:
                    rows, columns = load_dataset(uploaded_file)
                    st.session_state["dataset"] = {"rows": rows, "columns": columns}
            else:
                if pd is not None:
                    df = pd.read_excel(uploaded_file)
                    st.session_state["dataset"] = df
                else:
                    rows, columns = load_dataset(uploaded_file)
                    st.session_state["dataset"] = {"rows": rows, "columns": columns}

            st.session_state["dataset_name"] = uploaded_file.name
            st.success("Dataset loaded successfully!")
        except Exception as e:
            st.error(f"Error loading file: {e}")

    if "dataset" in st.session_state:
        dataset = st.session_state["dataset"]
        st.markdown("<div class='glass-card'><h3>Data Preview</h3></div>", unsafe_allow_html=True)
        if pd is not None and hasattr(dataset, "head"):
            st.dataframe(dataset.head(10), use_container_width=True)
        else:
            preview_rows = dataset.get("rows", [])[:10]
            st.dataframe(preview_rows, use_container_width=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<div class='glass-card'><h3>Summary Statistics</h3></div>", unsafe_allow_html=True)
            if pd is not None and hasattr(dataset, "describe"):
                st.write(dataset.describe())
            else:
                st.write(_format_fallback_stats(dataset))

        with col2:
            st.markdown("<div class='glass-card'><h3>Missing Values</h3></div>", unsafe_allow_html=True)
            if pd is not None and hasattr(dataset, "isnull"):
                st.write(dataset.isnull().sum())
            else:
                st.write(_format_fallback_stats(dataset)["missing_values"])

        st.markdown("<div class='glass-card'><h3>Generate AI Insights</h3></div>", unsafe_allow_html=True)
        if st.button("Analyze Data"):
            with st.spinner("Generating insights..."):
                if pd is not None and hasattr(dataset, "columns"):
                    data_info = (
                        f"Columns: {list(dataset.columns)}\n"
                        f"Shape: {dataset.shape}\n"
                        f"Missing Values: {dataset.isnull().sum().to_dict()}\n"
                        f"Sample:\n{dataset.head(3).to_string()}"
                    )
                else:
                    columns = dataset.get("columns", [])
                    rows = dataset.get("rows", [])
                    missing = _format_fallback_stats(dataset)["missing_values"]
                    sample_text = _dataset_sample_text(dataset)
                    data_info = (
                        f"Columns: {columns}\n"
                        f"Shape: ({len(rows)}, {len(columns)})\n"
                        f"Missing Values: {missing}\n"
                        f"Sample:\n{sample_text}"
                    )
                prompt = f"Analyze this dataset and provide 3 key business insights and 1 recommendation.\n\nDataset Info:\n{data_info}"

                insights = engine.generate_gemini(prompt)
                st.markdown(insights)

                conn = get_connection()
                try:
                    cursor = conn.cursor()
                    cursor.execute(
                        "INSERT INTO analytics_history (user_id, dataset_name, summary) VALUES (?, ?, ?)",
                        (st.session_state["user_id"], st.session_state["dataset_name"], insights),
                    )
                    conn.commit()
                finally:
                    conn.close()
