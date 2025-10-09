---
title: Style_Guide
description: Documentation for Markdown style_guide
last_updated: 2025-08-27
---

# Documentation Style Guide

This document outlines the formatting and style guidelines for all project documentation to ensure consistency and readability.

## General Formatting

### Headers

- Use ATX-style headers with `#`
- Include exactly one blank line before and after headers
- Use sentence case for headers (capitalize first word and proper nouns only)
- Only one header per subsection for example:

```markdown
# Document Title

## Section Header

## Subsection Header
```

Is not okay, but this:
Example:

```markdown
# Document Title

## Section Header

### Subsection Header
```

That is!

### Text Formatting

- Use `**bold**` for emphasis and important terms
- Use `*italics*` for titles of works, foreign words, or occasional emphasis
- Use `code font` for file names, function names, variables, and other code elements
- Use `>` for notes and important callouts

### Lists

- Use `-` for unordered lists
- Use `1.` for ordered lists
- Indent nested lists with 4 spaces
- Include a blank line before and after lists

### Tables

- Left-align all columns
- Use `---` for header separator, but also before and directly after the table
- Keep tables simple; split complex tables into multiple simpler ones
- Include a blank line before and after tables
- Use `|` for vertical alignment
- Ensure all columns are the same size (use `:` to align columns)
- Leave a blank line before and after tables

### Code Blocks

- Use triple backticks with language specification
- Use `code font` for file names, function names, variables, and other code elements
- Leave a blank line before and after code blocks
- Include relevant imports and context
- Keep code samples focused and concise

Example:

```python
def example_function(param):
 """Example function with docstring."""
 return param * 2
```

## Document Structure

### Front Matter

Each document should start with a YAML front matter containing metadata:

```yaml
---
title: Document Title
description: Brief description of the document's purpose
last_updated: YYYY-MM-DD
---
```

### Standard Sections

1. **Title and Introduction**
   - Brief overview of the document's purpose
   - Scope and intended audience

2. **Main Content**
   - Organized with clear section headers
   - Progressive disclosure of information

3. **Examples** (when applicable)
   - Practical examples demonstrating concepts
   - Include both simple and complex cases

4. **Implementation Details** (for technical documents)
   - Code samples
   - Performance considerations
   - Edge cases

5. **References**
   - Links to related documents
   - External resources

## Writing Style

### Voice and Tone

- Use second person ("you") or third person
- Prefer active voice over passive voice
- Be concise but thorough
- Use consistent terminology

### Terminology

- Define technical terms on first use
- Use consistent naming conventions
- Avoid unnecessary jargon

### Code

- Follow the project's code style guide
- Include comments for clarity
- Show error handling when relevant

## File Naming

- Prefer single word file names
- Use lowercase with hyphens (kebab-case)
- Be descriptive but concise
- Group related files with prefixes

Examples:

- `character-creation.md`
- `combat-mechanics.md`
- `api-reference/items-endpoint.md`

## Documentation Types

### Conceptual Documentation

- Explain concepts and architecture
- Use diagrams when helpful
- Focus on the "why"

### Reference Documentation

- Be comprehensive and precise
- Include parameter descriptions
- Document return values and errors

### Tutorials

- Be task-oriented
- Include prerequisites
- Provide clear, step-by-step instructions

## Review and Maintenance

- Keep documentation up-to-date with code changes
- Review documentation during code reviews
- Update the `last_updated` date when making changes

## Tools

- Use [markdownlint](https://github.com/DavidAnson/markdownlint) for consistency
- Use [Mermaid](https://mermaid.js.org/) for diagrams
- Use [Prettier](https://prettier.io/) for code formatting

## Example Document

```markdown
---
title: Character Creation
description: Guide to creating and customizing characters
last_updated: 2023-11-15
---

# Character Creation

This guide explains how to create and customize characters in the game.

## Basic Attributes

Characters have five core attributes:

- **Strength**: Physical power and muscle
- **Dexterity**: Agility and reflexes
- **Stamina**: Endurance and resilience
- **Perception**: Awareness and senses
- **Willpower**: Mental fortitude

## Character Creation Process

1. **Choose a Race**
   - Each race has unique bonuses
   - Affects starting attributes

2. **Distribute Points**
   - You have 25 points to allocate
   - Minimum of 1, maximum of 10 per attribute

## Example Build

```python


# Sample character attributes

character = {
 'strength': 8,
 'dexterity': 6,
 'stamina': 7,
 'perception': 5,
 'willpower': 4
}
```

## Tips

> **Note**: You can reset your attributes during the tutorial.

- Balance your attributes based on playstyle
- Consider your character's background
- Plan for future progression

Overview

Provide a high-level overview of this topic.
