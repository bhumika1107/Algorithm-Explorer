"""Algorithm Explorer - CISC 121 Project"""

import math
import os
import random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import gradio as gr

MAX_NUMBERS = 20

# The user can change the colours used in the charts.
PALETTES = {
    "🌸 Pastel": {"normal": "#a5b4fc", "active": "#f9a8d4", "done": "#86efac", "gone": "#e5e7eb"},
    "🌊 Ocean": {"normal": "#7dd3fc", "active": "#fcd34d", "done": "#5eead4", "gone": "#e2e8f0"},
    "🌅 Sunset": {"normal": "#fdba74", "active": "#f472b6", "done": "#a3e635", "gone": "#f5f5f4"},
    "🍵 Matcha": {"normal": "#b5c99a", "active": "#f6bd60", "done": "#84a59d", "gone": "#eeeeee"},
    "🎨 Classic": {"normal": "#60a5fa", "active": "#fb923c", "done": "#4ade80", "gone": "#d1d5db"},
}
DEFAULT_PALETTE = "🌸 Pastel"
COLOR_TEXT = "#4b5563"

# This keeps the app in light mode so the pastel colours look right.
FORCE_LIGHT_MODE = """
() => {
    const url = new URL(window.location);
    if (url.searchParams.get('__theme') !== 'light') {
        url.searchParams.set('__theme', 'light');
        window.location.href = url.href;
    }
}
"""

CSS = """
#title {text-align: center;}
#title p {color: #6b7280;}
#info, #race-info, #search-info, .intro {padding: 4px 12px;}
#title h1 {
    font-size: 2.6em;
    background: linear-gradient(90deg, #8b5cf6, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
"""


# Turning the numbers typed by the user into a Python list.
def parse_numbers(text):
    numbers = []

    for part in text.split(","):
        part = part.strip()
        if part == "":
            continue
        try:
            numbers.append(int(part))
        except ValueError:
            return None, f"'{part}' is not a number."

    if not numbers:
        return None, "Please enter at least one number."

    return numbers, ""


# Save a copy of the list after each comparison so we can show the steps later.
def save_step(steps, numbers, highlight, message, comparisons, swaps):
    steps.append({
        "array": numbers.copy(),
        "highlight": highlight,
        "message": message,
        "comparisons": comparisons,
        "swaps": swaps,
    })


def bubble_sort_steps(numbers):
    values = numbers.copy()
    steps = []
    comparisons = 0
    swaps = 0

    save_step(steps, values, [], "Starting list", comparisons, swaps)

    for i in range(len(values) - 1):
        for j in range(len(values) - 1 - i):
            comparisons += 1

            if values[j] > values[j + 1]:
                message = f"{values[j]} > {values[j + 1]} → swap"
                values[j], values[j + 1] = values[j + 1], values[j]
                swaps += 1
            else:
                message = f"{values[j]} ≤ {values[j + 1]} → no swap"

            save_step(steps, values, [j, j + 1], message, comparisons, swaps)

    save_step(steps, values, [], "Sorted! ✅", comparisons, swaps)
    return steps


def insertion_sort_steps(numbers):
    values = numbers.copy()
    steps = []
    comparisons = 0
    swaps = 0

    save_step(steps, values, [], "Starting list", comparisons, swaps)

    for i in range(1, len(values)):
        j = i

        while j > 0:
            comparisons += 1

            if values[j - 1] > values[j]:
                message = f"{values[j - 1]} > {values[j]} → swap, move {values[j]} left"
                values[j - 1], values[j] = values[j], values[j - 1]
                swaps += 1
                save_step(steps, values, [j - 1, j], message, comparisons, swaps)
                j -= 1
            else:
                message = f"{values[j - 1]} ≤ {values[j]} → {values[j]} is in place, stop"
                save_step(steps, values, [j - 1, j], message, comparisons, swaps)
                break

    save_step(steps, values, [], "Sorted! ✅", comparisons, swaps)
    return steps


def binary_search_steps(sorted_list, target):
    values = sorted_list.copy()
    steps = []
    comparisons = 0
    low = 0
    high = len(values) - 1

    save_step(steps, values, [], f"Looking for {target} in the whole list", comparisons, 0)
    steps[-1]["low"] = low
    steps[-1]["high"] = high

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        if values[mid] == target:
            message = f"{values[mid]} == {target} → found at position {mid}! 🎉"
            save_step(steps, values, [mid], message, comparisons, 0)
            steps[-1]["low"] = low
            steps[-1]["high"] = high
            return steps
        elif values[mid] < target:
            message = f"{values[mid]} < {target} → throw away the left half"
            low = mid + 1
        else:
            message = f"{values[mid]} > {target} → throw away the right half"
            high = mid - 1

        save_step(steps, values, [mid], message, comparisons, 0)
        steps[-1]["low"] = low
        steps[-1]["high"] = high

    save_step(steps, values, [], f"{target} is not in the list ❌", comparisons, 0)
    steps[-1]["low"] = low
    steps[-1]["high"] = high
    return steps


def linear_search_steps(numbers, target):
    values = numbers.copy()
    steps = []
    comparisons = 0

    save_step(steps, values, [], f"Looking for {target}, starting from the left", comparisons, 0)
    steps[-1]["low"] = 0
    steps[-1]["high"] = len(values) - 1

    for i in range(len(values)):
        comparisons += 1

        if values[i] == target:
            message = f"{values[i]} == {target} → found at position {i}! 🎉"
            save_step(steps, values, [i], message, comparisons, 0)
            steps[-1]["low"] = i
            steps[-1]["high"] = len(values) - 1
            return steps

        message = f"{values[i]} ≠ {target} → check the next number"
        save_step(steps, values, [i], message, comparisons, 0)
        # Numbers to the left of i have already been checked, so they turn grey.
        steps[-1]["low"] = i
        steps[-1]["high"] = len(values) - 1

    save_step(steps, values, [], f"{target} is not in the list ❌", comparisons, 0)
    steps[-1]["low"] = len(values)
    steps[-1]["high"] = len(values) - 1
    return steps


# Removing chart borders and using softer text colours.
def style_chart(ax):
    for side in ["top", "right", "left"]:
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#e5e7eb")
    ax.tick_params(colors=COLOR_TEXT, length=0)
    ax.title.set_color(COLOR_TEXT)


def draw_step(step, palette=DEFAULT_PALETTE):
    colours = PALETTES[palette]
    values = step["array"]
    finished = step["message"].startswith("Sorted") or "found" in step["message"]
    bar_colours = []

    for i in range(len(values)):
        if finished and (step["message"].startswith("Sorted") or i in step["highlight"]):
            bar_colours.append(colours["done"])
        elif i in step["highlight"]:
            bar_colours.append(colours["active"])
        elif "low" in step and not (step["low"] <= i <= step["high"]):
            bar_colours.append(colours["gone"])
        else:
            bar_colours.append(colours["normal"])

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(range(len(values)), values, color=bar_colours, edgecolor="white", linewidth=2)

    for i, value in enumerate(values):
        ax.text(i, value, str(value), ha="center", va="bottom",
                fontsize=12, fontweight="bold", color=COLOR_TEXT)

    ax.set_xticks(range(len(values)))
    ax.set_yticks([])
    ax.set_ylim(min(0, min(values)), max(values) * 1.15 + 1)

    title = step["message"]
    for emoji in ["✅", "🎉", "❌"]:
        title = title.replace(emoji, "")
    ax.set_title(title, fontsize=14, pad=12)
    style_chart(ax)
    plt.close(fig)
    return fig


# Drawing two algorithms side by side so they can be compared.
def draw_race(labels, first_name, first_values, second_name, second_values, title,
              palette=DEFAULT_PALETTE):
    colours = PALETTES[palette]
    fig, ax = plt.subplots(figsize=(8, 4))
    positions = list(range(len(labels)))

    ax.bar([p - 0.2 for p in positions], first_values, width=0.38,
           label=first_name, color=colours["normal"])
    ax.bar([p + 0.2 for p in positions], second_values, width=0.38,
           label=second_name, color=colours["active"])

    for p in positions:
        ax.text(p - 0.2, first_values[p], str(first_values[p]), ha="center",
                va="bottom", fontsize=12, fontweight="bold", color=COLOR_TEXT)
        ax.text(p + 0.2, second_values[p], str(second_values[p]), ha="center",
                va="bottom", fontsize=12, fontweight="bold", color=COLOR_TEXT)

    ax.set_xticks(positions)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max(first_values + second_values) * 1.4 + 1)
    ax.set_yticks([])
    ax.legend(frameon=False, loc="upper center", ncol=2)
    ax.set_title(title, fontsize=14, pad=12)
    style_chart(ax)
    plt.close(fig)
    return fig


# These functions are connected to the buttons and slider below.
def random_list():
    return ", ".join(str(random.randint(1, 50)) for _ in range(8))


def random_search_list():
    # 20 different numbers in order, so Binary Search can be used on them.
    return ", ".join(str(n) for n in sorted(random.sample(range(1, 100), 20)))


def info_text(steps, position):
    step = steps[position]
    return (f"**{step['message']}**  \n"
            f"Comparisons: **{step['comparisons']}** | Swaps: **{step['swaps']}**")


def counter_text(steps, position):
    return f"<h2 style='text-align:center'>Step {position} / {len(steps) - 1}</h2>"


def error_out(message):
    return [], None, gr.update(maximum=1, value=0), f"⚠️ {message}", ""


def run(text, algorithm, target, palette):
    numbers, error = parse_numbers(text)

    if numbers is None:
        return error_out(error)
    if len(numbers) > MAX_NUMBERS:
        return error_out(f"Please use {MAX_NUMBERS} numbers or fewer.")

    if algorithm == "Bubble Sort":
        steps = bubble_sort_steps(numbers)
    elif algorithm == "Insertion Sort":
        steps = insertion_sort_steps(numbers)
    else:
        if target is None:
            return error_out("Enter a number to search for.")
        if algorithm == "Linear Search":
            steps = linear_search_steps(numbers, int(target))
        else:
            steps = binary_search_steps(sorted(numbers), int(target))

    return (steps, draw_step(steps[0], palette),
            gr.update(maximum=len(steps) - 1, value=0),
            info_text(steps, 0), counter_text(steps, 0))


def show_step(steps, position, palette):
    if not steps:
        return None, "Click **Run** first.", ""

    position = int(position)
    return (draw_step(steps[position], palette),
            info_text(steps, position), counter_text(steps, position))


def go_next(steps, position):
    if not steps:
        return 0
    return min(int(position) + 1, len(steps) - 1)


def go_prev(steps, position):
    return max(int(position) - 1, 0)


def recolor_race(text, palette, current_info):
    # Only redraw the race chart if the user has already run a race.
    if not current_info or current_info.startswith("⚠️"):
        return None, current_info
    return race(text, palette)


def recolor_search_race(text, target, palette, current_info):
    if not current_info or current_info.startswith("⚠️"):
        return None, current_info
    return search_race(text, target, palette)


def race(text, palette=DEFAULT_PALETTE):
    numbers, error = parse_numbers(text)

    if numbers is None:
        return None, f"⚠️ {error}"
    if len(numbers) > MAX_NUMBERS:
        return None, f"⚠️ Please use {MAX_NUMBERS} numbers or fewer."

    # The last step contains the final comparison and swap totals.
    bubble = bubble_sort_steps(numbers)[-1]
    insertion = insertion_sort_steps(numbers)[-1]

    if insertion["comparisons"] < bubble["comparisons"]:
        result = (f"🏆 **Insertion Sort wins** with {insertion['comparisons']} comparisons vs "
                  f"{bubble['comparisons']}. It stops early once a number is in place; "
                  "Bubble Sort keeps checking.")
    elif bubble["comparisons"] < insertion["comparisons"]:
        result = (f"🏆 **Bubble Sort wins** with {bubble['comparisons']} comparisons vs "
                  f"{insertion['comparisons']}.")
    else:
        result = (f"🤝 **It's a tie**: {bubble['comparisons']} comparisons each. "
                  "Neither sort could skip any comparisons, which is what happens in "
                  "the worst case, like a reversed list.")

    result += (f"  \n🔁 Both made **{bubble['swaps']} swaps**. Each swap fixes one "
               "out-of-order pair, so both sorts make the same number of swaps.")
    figure = draw_race(["Comparisons", "Swaps"],
                       "Bubble Sort", [bubble["comparisons"], bubble["swaps"]],
                       "Insertion Sort", [insertion["comparisons"], insertion["swaps"]],
                       "Bubble Sort vs Insertion Sort", palette)
    return figure, result


def search_race(text, target, palette=DEFAULT_PALETTE):
    numbers, error = parse_numbers(text)

    if numbers is None:
        return None, f"⚠️ {error}"
    if len(numbers) > MAX_NUMBERS:
        return None, f"⚠️ Please use {MAX_NUMBERS} numbers or fewer."
    if target is None:
        return None, "⚠️ Enter a number to search for."

    # Both searches use the same sorted list, so the race is fair.
    numbers = sorted(numbers)
    target = int(target)
    linear = linear_search_steps(numbers, target)[-1]
    binary = binary_search_steps(numbers, target)[-1]

    if binary["comparisons"] < linear["comparisons"]:
        result = (f"🏆 **Binary Search wins** with {binary['comparisons']} comparisons vs "
                  f"{linear['comparisons']}. It throws away half the list every step, "
                  "while Linear Search checks one number at a time.")
    elif linear["comparisons"] < binary["comparisons"]:
        result = (f"🏆 **Linear Search wins** with {linear['comparisons']} comparisons vs "
                  f"{binary['comparisons']}. The target was near the start, so checking "
                  "from the left found it quickly.")
    else:
        result = f"🤝 **It's a tie**: {linear['comparisons']} comparisons each."

    if "found" not in binary["message"]:
        result += f"  \n❌ {target} is not in the list, so both searches had to give up."

    # The most checks Binary Search can ever need is floor(log2(n)) + 1.
    worst_binary = math.floor(math.log2(len(numbers))) + 1
    result += (f"  \n📏 For {len(numbers)} numbers, Linear Search can need up to "
               f"**{len(numbers)}** checks, but Binary Search never needs more than "
               f"**{worst_binary}**.")

    figure = draw_race(["Comparisons"],
                       "Linear Search", [linear["comparisons"]],
                       "Binary Search", [binary["comparisons"]],
                       "Linear Search vs Binary Search", palette)
    return figure, result


# Building the app interface.
with gr.Blocks(title="Algorithm Explorer") as demo:
    gr.Markdown(
        "# 🔍 Algorithm Explorer\nWatch sorting and searching algorithms work, one step at a time.",
        elem_id="title",
    )
    palette = gr.Dropdown(list(PALETTES.keys()), value=DEFAULT_PALETTE,
                          label="🎨 Colour palette")

    with gr.Tab("Step-by-Step Explorer"):
        steps_state = gr.State([])

        with gr.Row():
            numbers_box = gr.Textbox(label="Numbers (comma-separated)",
                                     value="5, 2, 9, 1, 7, 3")
            random_btn = gr.Button("🎲 Random list")

        with gr.Row():
            algo = gr.Dropdown(["Bubble Sort", "Insertion Sort", "Linear Search", "Binary Search"],
                               value="Bubble Sort", label="Algorithm")
            target = gr.Number(label="Target (searches only)", value=7, precision=0)

        run_btn = gr.Button("▶ Run", variant="primary")
        plot = gr.Plot(label="Visualization")
        info = gr.Markdown("Click **Run** to start.", elem_id="info")
        slider = gr.Slider(0, 1, step=1, value=0, label="Step")

        with gr.Row():
            prev_btn = gr.Button("⬅ Previous")
            counter = gr.Markdown("")
            next_btn = gr.Button("Next ➡")

        random_btn.click(random_list, outputs=numbers_box)
        run_btn.click(run, inputs=[numbers_box, algo, target, palette],
                      outputs=[steps_state, plot, slider, info, counter])
        slider.change(show_step, inputs=[steps_state, slider, palette],
                      outputs=[plot, info, counter])
        next_btn.click(go_next, inputs=[steps_state, slider], outputs=slider)
        prev_btn.click(go_prev, inputs=[steps_state, slider], outputs=slider)

    with gr.Tab("🏁 Sorting Race"):
        gr.Markdown("Run **Bubble Sort** and **Insertion Sort** on the same list. Who does less work?",
                    elem_classes="intro")
        race_box = gr.Textbox(label="Numbers (comma-separated)",
                              value="5, 2, 9, 1, 7, 3")

        with gr.Row():
            race_random = gr.Button("🎲 Random")
            sorted_btn = gr.Button("📈 Already sorted (best case)")
            reversed_btn = gr.Button("📉 Reversed (worst case)")

        race_btn = gr.Button("🏁 Race!", variant="primary")
        race_plot = gr.Plot(label="Results")
        race_info = gr.Markdown("", elem_id="race-info")

        race_random.click(random_list, outputs=race_box)
        sorted_btn.click(lambda: "1, 2, 3, 4, 5, 6, 7, 8", outputs=race_box)
        reversed_btn.click(lambda: "8, 7, 6, 5, 4, 3, 2, 1", outputs=race_box)
        race_btn.click(race, inputs=[race_box, palette], outputs=[race_plot, race_info])

    with gr.Tab("🔎 Search Race"):
        gr.Markdown("Search the same list with **Linear Search** and **Binary Search**. "
                    "Who finds the number with fewer checks?", elem_classes="intro")

        with gr.Row():
            search_box = gr.Textbox(label="Numbers (comma-separated)",
                                    value="3, 8, 12, 19, 24, 31, 37, 42, 50, 56, 63, 71, 78, 85, 92")
            search_target = gr.Number(label="Target", value=85, precision=0)

        search_random = gr.Button("🎲 Random 20 numbers")
        search_btn = gr.Button("🔎 Race!", variant="primary")
        search_plot = gr.Plot(label="Results")
        search_info = gr.Markdown("", elem_id="search-info")

        search_random.click(random_search_list, outputs=search_box)
        search_btn.click(search_race, inputs=[search_box, search_target, palette],
                         outputs=[search_plot, search_info])

    # Changing the palette also updates the charts already on the screen.
    palette.change(show_step, inputs=[steps_state, slider, palette],
                   outputs=[plot, info, counter])
    palette.change(recolor_race, inputs=[race_box, palette, race_info],
                   outputs=[race_plot, race_info])
    palette.change(recolor_search_race, inputs=[search_box, search_target, palette, search_info],
                   outputs=[search_plot, search_info])


# This lets test_app.py import the functions without launching the app.
if __name__ == "__main__":
    pastel_theme = gr.themes.Soft(
        primary_hue="pink",
        secondary_hue="violet",
        neutral_hue="slate",
        font=gr.themes.GoogleFont("Poppins"),
    ).set(
        body_background_fill="linear-gradient(135deg, #fdf2f8 0%, #f5f3ff 50%, #ecfeff 100%)",
        block_background_fill="#ffffff",
        block_radius="16px",
        button_primary_background_fill="linear-gradient(90deg, #c4b5fd, #f9a8d4)",
        button_primary_text_color="#ffffff",
    )
    demo.launch(
        theme=pastel_theme,
        css=CSS,
        js=FORCE_LIGHT_MODE,
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
    )
