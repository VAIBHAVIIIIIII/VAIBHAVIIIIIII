<p align="center"><img width="100%" src="assets/sketchbook/hello.svg" alt="Vaibhavi Powar · CS at IIT Delhi — wait, i can build that. Famous last words."/><a href="#debug"><img src="assets/bug.svg" width="100%" alt="Catch the bug — choose a fix below"/></a></p>

<a name="debug"></a>

```python
paper = ["Q1", "Q2", "Q3"]
for i in range(len(paper) + 1):
    print(paper[i])
```

**Which patch prints all three questions exactly once?** Click a line to run it.

<details><summary><code>A　 range(1, len(paper) + 1)</code></summary>

<img width="100%" src="assets/escape.svg" alt="It got away. Starting at 1 skips Q1 and index 3 still fails."/>

You skipped the first question. My students might appreciate that.

</details>
<details><summary><code>B　 range(len(paper))</code></summary>

<img width="100%" src="assets/caught.svg" alt="Caught it! Indices 0, 1 and 2 print Q1, Q2 and Q3."/>

**One less bug in the world.** Python stops just before the upper bound.

<details><summary>Unlock the one-line version</summary>

```python
print(*paper, sep="\n")
```

</details>
</details>

<p align="center"><a href="#projects">01–06　projects ↓</a>　 ·　 <a href="#skyline">commit skyline ↓</a>　 ·　 <a href="https://vaibhavi-portfolio-rosy.vercel.app/">portfolio ↗</a></p>

<a name="projects"></a>

<p><a href="https://github.com/VAIBHAVIIIIIII/Qrafted"><img width="100%" src="assets/sketchbook/qrafted.svg" alt="Can we skip repeated questions? Qrafted — exam paper generator"/></a><a href="https://github.com/VAIBHAVIIIIIII/Out-of-Core-Query-engine"><img width="100%" src="assets/sketchbook/query.svg" alt="What fits in 64 MB? Query Engine — a team project in Rust"/></a><a href="https://github.com/VAIBHAVIIIIIII/OpportunityDesk"><img width="100%" src="assets/sketchbook/desk.svg" alt="Where should I apply? Opportunity Desk — internship discovery"/></a><a href="https://github.com/VAIBHAVIIIIIII/churn-prediction"><img width="100%" alt="Churn prediction — who might leave?" src="https://raw.githubusercontent.com/VAIBHAVIIIIIII/churn-prediction/main/sketch.svg"/></a><a href="https://github.com/VAIBHAVIIIIIII/excel-update"><img width="100%" alt="The Match Batch — same item, different spelling?" src="https://raw.githubusercontent.com/VAIBHAVIIIIIII/excel-update/main/sketch.svg"/></a><a href="https://github.com/VAIBHAVIIIIIII/jolly-plant"><img width="100%" alt="JollyRx — who can see the supplier?" src="https://raw.githubusercontent.com/VAIBHAVIIIIIII/jolly-plant/main/sketch.svg"/></a></p>

<a name="skyline"></a>

<img src="assets/skyline.svg" width="100%" alt="Four weeks of commits across the six featured projects. One building per UTC day."/>

<sub>One building per day across these six repos, including team commits. [See how it’s drawn](https://github.com/VAIBHAVIIIIIII/VAIBHAVIIIIIII/blob/main/scripts/skyline.py) · [Refresh history](https://github.com/VAIBHAVIIIIIII/VAIBHAVIIIIIII/actions/workflows/skyline.yml)</sub>

<details>
<summary><code>// a few implementation notes</code></summary>

I’m Vaibhavi, a dual-degree CS student at IIT Delhi. I like designing the part you click and building the part that makes the click work.

- **[Qrafted](https://github.com/VAIBHAVIIIIIII/Qrafted)** · A teacher picks an exam pattern. The generator balances topics and difficulty while checking for repeats.
- **[Query Engine](https://github.com/VAIBHAVIIIIIII/Out-of-Core-Query-engine)** · Our COL362 team built a Rust engine for tables larger than memory. We checked results row by row against SQLite and counted disk operations.
- **[Opportunity Desk](https://github.com/VAIBHAVIIIIIII/OpportunityDesk)** · I wanted a place to turn company research into a project pitch. The demo uses sample data and saves edits in your browser.

Also in the margins — [catalogue automation](https://github.com/VAIBHAVIIIIIII/excel-update), [churn prediction](https://github.com/VAIBHAVIIIIIII/churn-prediction) and [Jolly Plant](https://github.com/VAIBHAVIIIIIII/jolly-plant).

</details>

<details>
<summary><code>// one more thing</code></summary>

```diff
- just a quick weekend project
+ just one more weekend
```

</details>

<a href="https://vaibhavi-portfolio-rosy.vercel.app/"><img width="100%" src="assets/sketchbook/plug.svg" alt="Portfolio — still figuring this bit out"/></a>
