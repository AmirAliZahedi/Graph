class ColorPalettes:

    default = (
        "#39FF14", "#FF8C00", "#00E5FF", "#B026FF",
        "#FFFF2E", "#00FF7F", "#FF00FF", "#FF0077",
        "#00FFF7", "#5765fd", "#1DA37B", "#1CB624"
    )

    bold = (
        "#FF3B30", "#FF9500", "#FFCC00", "#34C759",
        "#00C7BE", "#007AFF", "#5856D6", "#AF52DE",
        "#FF2D55", "#1C1C1E"
    )

    pastel = (
        "#FADADD", "#FFE5B4", "#FFF3B0", "#DFF5EA",
        "#E0F2FE", "#E6E6FA", "#F1E4FF", "#E8F5E9",
        "#F5F5F5", "#EDE7F6"
    )

    material = (
        "#F44336", "#E91E63", "#9C27B0", "#673AB7",
        "#3F51B5", "#2196F3", "#03A9F4", "#00BCD4",
        "#009688", "#4CAF50"
    )

    flat = (
        "#1ABC9C", "#16A085", "#2ECC71", "#27AE60",
        "#3498DB", "#2980B9", "#9B59B6", "#8E44AD",
        "#E74C3C", "#C0392B"
    )

    tailwind = (
        "#EF4444", "#F97316", "#FACC15", "#22C55E",
        "#14B8A6", "#06B6D4", "#3B82F6", "#6366F1",
        "#8B5CF6", "#EC4899"
    )

    tableau = (
        "#4E79A7", "#F28E2B", "#E15759", "#76B7B2",
        "#59A14F", "#EDC948", "#B07AA1", "#FF9DA7",
        "#9C755F", "#BAB0AC"
    )

    seaborn = (
        "#4C72B0", "#DD8452", "#55A868", "#C44E52",
        "#8172B3", "#937860", "#DA8BC3", "#8C8C8C",
        "#CCB974", "#64B5CD"
    )

    corporate = (
        "#0F172A", "#1E293B", "#334155", "#475569",
        "#64748B", "#94A3B8", "#CBD5E1", "#E2E8F0",
        "#F1F5F9", "#020617"
    )

    soft_pastel = (
        "#FFB3BA", "#FFDFBA", "#FFFFBA", "#BAFFC9",
        "#BAE1FF", "#D7BAFF", "#FFCCE5", "#E2F0CB",
        "#C7CEEA", "#F1F1F1"
    )

    dark_mode = (
        "#0F0F0F", "#1A1A1A", "#2C2C2C", "#3F3F3F",
        "#525252", "#E11D48", "#22C55E", "#3B82F6",
        "#F59E0B", "#A855F7"
    )

    neon = (
        "#FF005D", "#FF1E1E", "#FF6A00", "#FFD300",
        "#CFFF04", "#39FF14", "#00FF9C", "#00FFE0",
        "#00CFFF", "#0088FF", "#1F00FF", "#6A00FF",
        "#9D00FF", "#CC00FF", "#FF00FF", "#FF00A8",
        "#FF4D00", "#00FF00", "#00FFFF", "#F000FF"
    )

    fluorescent = (
        "#FF073A", "#FF2F92", "#FF00FF", "#FF5F1F",
        "#FF9F00", "#FFF700", "#D4FF00", "#7CFF00",
        "#00FF1A", "#00FF66", "#00FFCC", "#00FFFF",
        "#00D9FF", "#0096FF", "#1E00FF", "#5B00FF",
        "#8F00FF", "#C300FF", "#FF00A6", "#FF004C"
    )

    @classmethod
    def names(cls):
        return [
            name for name in vars(cls)
            if not name.startswith("_")
            and isinstance(getattr(cls, name), tuple)
        ]

    @classmethod
    def get(cls, name):
        try:
            return getattr(cls, name)
        except AttributeError:
            raise ValueError(f"Unknown color palette: {name}") from None

