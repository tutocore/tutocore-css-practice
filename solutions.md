# Possible solutions

Use `align-items: center` inside the existing narrow-screen media query for exercise 2.

For a responsive grid with larger minimum cards:

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 18rem), 1fr));
  gap: 1rem;
}
```

For keyboard and mouse affordances:

```css
.controls button:hover,
.controls button:focus-visible {
  text-decoration: underline;
}
```

The border-box sizing rule includes padding and border in the specified width. Margin remains outside the border box; gap separates neighboring flex/grid items.
