import streamlit as st
import utils.chart_utils as chart_utils


def _get_columns(dataset):
    if isinstance(dataset, dict):
        return dataset.get("columns", [])
    if hasattr(dataset, "columns"):
        return list(dataset.columns)
    return []


def render_visualization():
    st.markdown("<h1 class='gradient-text'>Visualization Center</h1>", unsafe_allow_html=True)
    st.write("Create beautiful, interactive charts from your datasets.")

    if "dataset" not in st.session_state:
        st.warning("Please upload a dataset in the 'Dataset Intelligence' module first.")
        return

    dataset = st.session_state["dataset"]
    st.markdown(f"**Current Dataset:** {st.session_state.get('dataset_name', 'Unknown')}")

    columns = _get_columns(dataset)
    if not columns:
        st.error("Uploaded dataset has no columns available for visualization.")
        return

    col1, col2 = st.columns([1, 3])

    with col1:
        st.markdown("<div class='glass-card'><h4>Chart Settings</h4></div>", unsafe_allow_html=True)
        chart_type = st.selectbox("Chart Type", ["Bar Chart", "Line Chart", "Pie Chart"])

        x_col = st.selectbox("X-Axis (or Categories)", columns)
        y_col = st.selectbox("Y-Axis (or Values)", columns)

        chart_title = st.text_input("Chart Title", f"{chart_type} of {y_col} by {x_col}")

    with col2:
        st.markdown("<div class='glass-card'><h4>Preview</h4></div>", unsafe_allow_html=True)
        try:
            if chart_type == "Bar Chart":
                fig = chart_utils.create_bar_chart(dataset, x_col, y_col, chart_title)
            elif chart_type == "Line Chart":
                fig = chart_utils.create_line_chart(dataset, x_col, y_col, chart_title)
            else:
                fig = chart_utils.create_pie_chart(dataset, x_col, y_col, chart_title)

            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Could not generate chart: {e}. Please check if the selected columns are compatible with the chart type.")
