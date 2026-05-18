import plotly.express as px


def _normalize_records(data):
    if hasattr(data, "to_dict"):
        try:
            return data.to_dict("records")
        except Exception:
            pass

    if isinstance(data, dict):
        rows = data.get("rows", [])
        if isinstance(rows, list):
            return rows

    if isinstance(data, list):
        if not data:
            return []
        if isinstance(data[0], dict):
            return data

    raise TypeError("Unsupported data format for chart generation. Use a DataFrame or a list of dictionaries.")


def apply_custom_theme(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E5E7EB", family="Inter"),
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)")
    )
    return fig


def create_bar_chart(data, x_col, y_col, title):
    records = _normalize_records(data)
    fig = px.bar(records, x=x_col, y=y_col, title=title, color_discrete_sequence=["#3B82F6"])
    return apply_custom_theme(fig)


def create_line_chart(data, x_col, y_col, title):
    records = _normalize_records(data)
    fig = px.line(records, x=x_col, y=y_col, title=title, color_discrete_sequence=["#8B5CF6"])
    return apply_custom_theme(fig)


def create_pie_chart(data, names_col, values_col, title):
    records = _normalize_records(data)
    fig = px.pie(records, names=names_col, values=values_col, title=title, color_discrete_sequence=px.colors.sequential.Tealgrn)
    return apply_custom_theme(fig)
