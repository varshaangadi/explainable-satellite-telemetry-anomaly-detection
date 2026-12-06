from pathlib import Path

import matplotlib.pyplot as plt


def plot_telemetry_fragment(
    samples,
    segment,
    title,
    output_path,
):
    fragment = samples[samples["segment"] == segment].copy()

    fragment = fragment.sort_values("timestamp")

    if fragment.empty:
        raise ValueError(f"No raw samples found for segment {segment}")

    channel = fragment["channel"].iloc[0]

    plt.figure(figsize=(8, 4))

    plt.plot(
        range(len(fragment)),
        fragment["value"],
    )

    plt.xlabel("Ordered Sample")
    plt.ylabel("Telemetry Value")

    plt.title(f"{title}\n" f"Segment {segment} - {channel}")

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def create_error_analysis_plots(
    samples,
    fp_segments,
    fn_segments,
    output_dir,
):
    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    for segment in fp_segments:
        plot_telemetry_fragment(
            samples,
            segment,
            "Isolation Forest False Positive",
            output_dir / f"isolation_fp_segment_{segment}.png",
        )

    for segment in fn_segments:
        plot_telemetry_fragment(
            samples,
            segment,
            "Isolation Forest False Negative",
            output_dir / f"isolation_fn_segment_{segment}.png",
        )


def plot_model_comparison(
    analysis_table,
    output_path,
):
    counts = (
        analysis_table["comparison_outcome"]
        .value_counts()
        .reindex(
            [
                "Both correct",
                "Statistical correct",
                "Isolation Forest correct",
                "Both wrong",
            ],
            fill_value=0,
        )
    )

    plt.figure(figsize=(8, 5))

    plt.bar(
        counts.index,
        counts.values,
    )

    plt.ylabel("Number of Test Fragments")
    plt.xlabel("Prediction Outcome")

    plt.title("Statistical Baseline vs Isolation Forest")

    plt.xticks(rotation=20)

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()
