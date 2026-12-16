# Algorithm-Explorer
Interactive simulator for sorting and searching algorithms.   
CISC-121 | Queen's University

## 🎬 Demo Video

https://github.com/user-attachments/assets/daf10bde-b3fb-4845-9366-9ffb0aab6c63

🎙️ **Narrated version:** [Watch with my voiceover on YouTube](https://youtu.be/NA0_6mZk4UU).     
*Note: macOS screen recording saved this video with a variable frame rate, which caused the audio to drift out of sync after uploading. I tried re-encoding it but couldn't fully fix it, so I made the captioned version above as the main demo.*

## Live Application

[Launch the Application](https://algorithm-explorer-3980.onrender.com)

*Hosted on Render's free plan, so the first visit may take 30–60 seconds to load.*

## Project Description

Algorithm Explorer is an interactive Python application that visualizes sorting and searching algorithms step by step. It uses bar charts and simple explanations to show how algorithms compare, swap, and search through numbers.

The goal is to make algorithms easier to understand by showing what happens at each step rather than just displaying the final result.

## Screenshots

**Step-by-Step Explorer**

<img width="791" height="666" alt="image" src="https://github.com/user-attachments/assets/229e7f80-f114-4bb5-9c76-cc8b3485639b" />


**Sorting Race**

<img width="802" height="601" alt="image" src="https://github.com/user-attachments/assets/6b93ad7b-4d22-4ae6-8d1b-0aedadc56158" />


**Search Race**

<img width="797" height="609" alt="image" src="https://github.com/user-attachments/assets/6aade68a-2542-47b2-97c7-3b99b322bca4" />


## Features

- **Four algorithms:** Bubble Sort, Insertion Sort, Linear Search and Binary Search.
- **Step-by-step visualization:** See comparisons, swaps and search progress.
- **Step controls:** Use Previous, Next and the slider to navigate.
- **Live counters:** Track comparisons and swaps.
- **Custom input:** Enter your own numbers or generate a random list.
- **Sorting Race:** Compare Bubble Sort and Insertion Sort.
- **Search Race:** Compare Linear Search and Binary Search.
- **Five colour palettes:** Pastel, Ocean, Sunset, Matcha and Classic.
- **Input validation:** Handles invalid input and lists that are too long.

## Technologies Used

- Python 3
- Gradio
- Matplotlib
- Render

## Installation and Running

### 1. Clone the repository

```
git clone https://github.com/bhumika1107/Algorithm-Explorer.git
cd Algorithm-Explorer
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
python app.py
```

Open http://localhost:7860 in your browser.

### 4. Run the tests

```
python test_app.py
```

## Project Structure

| File | Purpose |
|---|---|
| `app.py` | Main application and algorithms |
| `test_app.py` | Automated tests |
| `requirements.txt` | Required libraries |

## How It Works 
Each algorithm saves a snapshot after every step. A snapshot stores the current list, highlighted positions, an explanation and the comparison/swap counts.

The Gradio interface displays these snapshots using the Previous and Next buttons or the slider. Matplotlib is used to draw the charts and highlight the numbers being compared.

## Testing

The application was tested using automated tests and by manually exploring the interface.

The automated tests cover:

- Correct algorithm results.
- Valid and invalid inputs.
- Empty lists, duplicates and negative numbers.
- Best and worst cases.
- Search results and race mode outputs.

I also tested the buttons, sliders, colour palettes and deployment to check that the application worked as expected.

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Sort `5, 2, 9, 1` | `1, 2, 5, 9` | Successful | Pass |
| Enter `5, cat` | Warning message | Successful | Pass |
| Empty input | Warning message | Successful | Pass |
| Binary Search for a missing number | "Not in the list" | Successful | Pass |
| Sorting Race on a sorted list | Insertion 7, Bubble 28 comparisons | Successful | Pass |
| Search Race, target near the end | Binary Search wins | Successful | Pass |
| "Sorted ✅" chart title | Displays correctly | Emoji showed as a box | Fixed |
| Step explanation text | Fully visible | First character was cut off | Fixed |
| Tie message on a reversed list | Explains the worst case | Told the user to try a reversed list | Fixed |
| Running on Render | App loads online | No open port detected | Fixed |

## Lessons Learned

- How to build an interactive interface using Gradio.
- How Gradio callbacks connect buttons to Python functions.
- How to store algorithm steps using snapshots and `gr.State`.
- How to visualize data using Matplotlib.
- How to handle invalid input and test different cases.
- How to deploy a Python application using Render.
- Manual testing found bugs that the automated tests did not, like the cut-off text and the wrong tie message.

## Opportunities

- Add Merge Sort and Quick Sort.
- Add automatic playback with adjustable speed.
- Display pseudocode alongside the visualizations.
- Add a quiz mode where users predict the next step.

## Wins

I am most proud of the race modes. While building the Sorting Race, I found that Bubble Sort and Insertion Sort always make the same number of swaps, and only the comparisons are different. That helped me understand why Insertion Sort is faster on nearly sorted lists. I am also happy that I got the app working, tested and deployed online, since my Python was not very strong when I started.

## About the Developer

Bhumika Kataria | Queen's University Computing 

## Acknowledgements

- Gradio and Matplotlib documentation.
- CISC-121 lecture materials by Dr. Rahatara Ferdousi.
- I used Claude (Anthropic) for help with coding ideas, understanding Gradio features, debugging, and checking that the interactive features worked as intended. The code was reviewed and tested throughout development.
