from dash import Dash, dcc, html
import plotly.graph_objects as go

from main import build_market_snapshot

# Initialize the Dash application
app = Dash(__name__)

# Retrieve the market snapshot
snapshot = build_market_snapshot()

# Extract snapshot data
provider = snapshot["provider"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]

instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]

instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]

instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]
app.layout = html.Div([
    html.H1("MarketPulse"),
    html.P("Instrument vs Benchmark market comparison"),
])

if __name__ == "__main__":
    app.run(debug=False)