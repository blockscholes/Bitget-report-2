"""Regenerate the archived volume chart using the report's plotting code."""

import argparse
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

from plotting_utils import add_watermark, update_timeseries_layout


def volume_chart(raw_vol_df):
    announcement_time = pd.Timestamp("2026-02-28 07:30", tz="UTC")
    trad_close = pd.Timestamp("2026-02-27 22:00", tz="UTC")
    trad_open  = pd.Timestamp("2026-03-01 23:00", tz="UTC")

    # raw_vol_df from your script output
    vol = raw_vol_df[
        (raw_vol_df["venue"] == "futures")
        & (raw_vol_df["product_type"] == "USDT-FUTURES")
        & (raw_vol_df["symbol"].isin(["XAUUSDT", "XAGUSDT"]))
    ].copy()

    # pivot at native 1m frequency (as pulled)
    plot_vol = (
        vol.pivot_table(index="datetime_utc", columns="symbol", values="usdt_volume", aggfunc="sum")
           .sort_index()
    )

    # Use the full 3-day-before / 3-day-after range from the script
    # (don't clip like the price charts — the contrast with normal weekday volume is the point)
    plot_vol = plot_vol.dropna(how="all")

    XAU_VOL_COLOR = "gold"
    XAG_VOL_COLOR = "#FFFFFF"

    fig_vol = go.Figure()

    fig_vol.add_trace(go.Scatter(
        x=plot_vol.index,
        y=plot_vol["XAUUSDT"],
        name="XAUUSDT Perp Volume",
        mode="lines",
        line=dict(color=XAU_VOL_COLOR, width=2.2),
        connectgaps=False,
    ))

    fig_vol.add_trace(go.Scatter(
        x=plot_vol.index,
        y=plot_vol["XAGUSDT"],
        name="XAGUSDT Perp Volume",
        mode="lines",
        line=dict(color=XAG_VOL_COLOR, width=1.8),
        connectgaps=False,
    ))

    fig_vol.add_vline(
        x=announcement_time.timestamp() * 1000,
        line_width=1.5, line_dash="dash", line_color="white",
    )
    fig_vol.add_annotation(
        x=announcement_time,
        y=plot_vol[["XAUUSDT", "XAGUSDT"]].max().max() * 1.02,
        text="Trump announces<br>Iran airstrikes<br>Sat 28 Feb 07:30 UTC",
        showarrow=True,
        arrowhead=2,
        arrowcolor="red",
        font=dict(color="white", size=12),
        bgcolor="rgba(180,0,0,0.55)",
        bordercolor="red",
        borderwidth=1,
        ax=80, ay=-40,
    )

    fig_vol.add_vrect(
        x0=trad_close, x1=trad_open,
        fillcolor="rgba(255,255,255,0.06)",
        line_width=0,
    )
    fig_vol.add_annotation(
        x=trad_close + (trad_open - trad_close) / 1.3,
        y=1.0, yref="paper",
        text="Traditional markets closed",
        showarrow=False,
        font=dict(color="white", size=11),
    )

    update_timeseries_layout(fig_vol)
    fig_vol.update_layout(
        yaxis_title="Bitget Minutely USDT Volume",
        yaxis_tickprefix="$",
        xaxis=dict(
            tickformat="%a %d %b\n%H:%M UTC",
            dtick=6 * 3600 * 1000,
        ),
    )

    add_watermark(fig_vol)
    return fig_vol


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("volume", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = pd.read_csv(args.volume, parse_dates=["datetime_utc"])
    fig = volume_chart(data)
    fig.write_html(args.output, include_plotlyjs=True)


if __name__ == "__main__":
    main()
