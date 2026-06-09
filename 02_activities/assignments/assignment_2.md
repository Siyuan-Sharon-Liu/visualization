# Data Visualization

## Assignment 2: Good and Bad Data Visualization

### Requirements:

- Data visualizations are important tools for communication and convincing; we need to be able to evaluate the ways that data are presented in visual form to be critical consumers of information 
- To test your evaluation skills, locate two public data visualizations online, one good and one bad  
    - You can find data visualizations at https://public.tableau.com/app/discover or https://datavizproject.com/, or anywhere else you like! 
- For each visualization (good and bad), explain why you classified it the way you did, and how it could be improved.
- Word count should not exceed (as a maximum) 500 words for each visualization (i.e. 300 words for your good example and 500 for your bad example)

---

## Good Visualization: Gapminder "Health vs. Wealth of Nations" (Bubble Chart)

**Source:** Gapminder Foundation. (2023). *Gapminder Tools — Bubble Chart*. https://www.gapminder.org/tools/#$chart-type=bubbles

**Why is it good?**

```
This visualization is effective for three reasons.

First, it encodes four variables simultaneously using appropriate visual channels:
income per person (x-axis), life expectancy (y-axis), population (bubble size), and
world region (color). Position encodings are the most perceptually accurate channel
for quantitative data, consistent with Cleveland & McGill's (1984) hierarchy of
graphical perception.

Second, it maintains a high data-ink ratio with no unnecessary decoration or chartjunk,
in line with Tufte's (2001) principle of maximizing data-ink.

Third, the animated timeline communicates 200+ years of global development as a
narrative without cluttering the static view. Cairo (2019) argues that effective
visualizations guide the viewer through a story — the play function achieves this
without adding visual complexity.
```

**How could it be improved?**

```
1. The default color palette uses red-green contrast, which is inaccessible to
   red-green color-blind viewers (~8% of males). A perceptually uniform qualitative
   palette (e.g., ColorBrewer) would improve equity and accessibility.

2. Human perception of bubble area is less accurate than position (Cleveland & McGill,
   1984). A persistent tooltip or supplementary data table would reduce ambiguity for
   viewers making precise population comparisons.
```

---

## Bad Visualization: Nested Bubble Chart (DataVizProject)

**Source:** DataVizProject. (n.d.). *Example visualization*. https://datavizproject.com/wp-content/uploads/examples/gSCDQ.gif

**Why is it bad?**

```
This visualization is ineffective for three reasons.

First, it is overly complex. The chart presents too many elements simultaneously,
creating high cognitive load. Tufte (2001) warns against visualizations where the
design obscures rather than reveals the data; the density of overlapping elements here
makes it difficult to extract any clear takeaway.

Second, the hierarchical nesting relationships are unclear. Viewers cannot easily
determine which elements are parent categories and which are subcategories. Cairo (2019)
emphasizes that effective hierarchical visualizations must make structure legible at a
glance; this one requires sustained effort with no guarantee of correct interpretation.

Third, the visual aesthetic actively hinders comprehension. The color scheme and layout
do not follow Gestalt principles (proximity, similarity), making the chart difficult to
parse and unlikely to engage a general audience.
```

**How could it be improved?**

```
1. Replace the nested structure with a treemap or a simple indented tree diagram.
   Both alternatives make hierarchical levels explicit through spatial containment or
   indentation, reducing the interpretive burden (Cairo, 2019).

2. Reduce the number of simultaneously visible categories. Applying progressive
   disclosure — showing top-level categories first with drill-down on demand — would
   lower cognitive load while preserving access to detail (Tufte, 2001).
```

---

### Why am I doing this assignment?:

- This assignment ensures active participation in the course, and assesses the learning outcomes
* Apply general design principles to create accessible and equitable data visualizations
* Use data visualization to tell a story

### Rubric:

| Component               | Scoring   | Requirement                                                 |
|-------------------------|-----------|-------------------------------------------------------------|
| Data viz classification and justification | Complete/Incomplete | - Data viz are clearly classified as good or bad<br />- At least three reasons for each classification are provided<br />- Reasoning is supported by course content or scholarly sources |
| Suggested improvements  | Complete/Incomplete | - At least two suggestions for improvement<br />- Suggestions are supported by course content or scholarly sources |

## Submission Information

🚨 **Please review our [Assignment Submission Guide](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md)** 🚨 for detailed instructions on how to format, branch, and submit your work. Following these guidelines is crucial for your submissions to be evaluated correctly.

### Submission Parameters:
* Submission Due Date: `23:59 -  2026-06-09`
* The branch name for your repo should be: `assignment-2`
* What to submit for this assignment:
    * This markdown file (assignment_2.md) should be populated and should be the only change in your pull request.
* What the pull request link should look like for this assignment: `https://github.com/<your_github_username>/visualization/pull/<pr_id>`
    * Open a private window in your browser. Copy and paste the link to your pull request into the address bar. Make sure you can see your pull request properly. This helps the technical facilitator and learning support staff review your submission easily.

Checklist:
- [ ] Create a branch called `assignment-2`.
- [ ] Ensure that the repository is public.
- [ ] Review [the PR description guidelines](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md#guidelines-for-pull-request-descriptions) and adhere to them.
- [ ] Verify that the link is accessible in a private browser window.

If you encounter any difficulties or have questions, please don't hesitate to reach out to our team via our Slack. Our Technical Facilitators and Learning Support staff are here to help you navigate any challenges.
