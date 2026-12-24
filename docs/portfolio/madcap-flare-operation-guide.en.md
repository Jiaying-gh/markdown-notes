# Getting Started with MadCap Flare
This document is an internal reference guide I wrote for my team.  
The following is an excerpt from the guide.

## Document Background
- Some documents need to be delivered using MadCap Flare. Only a few team members know how to use the tool, and their experience has been limited to verbal sharing, making the team heavily dependent on individuals.
- The official MadCap Flare documentation is extensive and detailed, making it difficult for newcomers to get up to speed quickly. When urgent requests arise, delivery delays may occur.

## Purpose of the Document
- Help colleagues who are unfamiliar with the software get up to speed quickly and improve documentation maintenance efficiency by focusing on actual workflows.
- Capture individual experience and turn it into a team knowledge base.

## Document Structure
The guide contains 8 chapters. See the table below for details.

![Table of contents of the MadCap Flare guide](../images/madcap-flare-guide.png)  
 
| Chapter Name | Description | 
| :--------------------------------------: | :--------------------------------------: |
| Basic Concepts | Introduces MadCap Flare and its basic concepts to help readers build a foundational understanding of the software quickly. |
| Workflow | Introduces the workflow for using MadCap Flare project files in day-to-day work to help readers put it into practice quickly. |
| Editing Text | Introduces common text-editing steps. |
| Editing Images | Introduces common image-editing steps. |
| Editing Tables | Introduces common table-editing steps. |
| Publishing | Explains how to export files. |
| FAQs | Summarizes common questions and how to resolve them. |
| XML Format for Common Styles | Summarizes the elements that correspond to each formatting style in the XML Editor. |



## Basic Concepts

MadCap Flare is a **single-source authoring** tool for technical writing. Its core principle is to split documentation into independent modules, manage an entire manual by maintaining individual modules, maximize content reuse, and produce output in multiple formats as needed.

The following concepts are central to our day-to-day work:

Topic
: An independent content unit in a document that contains information about a particular object or subject. Each Topic can be maintained and referenced independently.

Target
: The final output deliverable, composed of multiple Topics arranged according to the table of contents structure.

TOC (Table of Contents)
: The table of contents file for a Target; it determines the order and hierarchy of Topics.

Snippet
: A reusable content fragment that can be used across different channels and may contain text, images, tables, and other content. Edit a Snippet once, and all places that reference it are updated simultaneously.

Condition
: A content output condition tag. By tagging content, you control which output format it is published in (for example, only in online Help or only in an operation guide).

XML Editor / Text Editor
: Two editing views. The XML Editor displays the code structure of the content, while the Text Editor provides a WYSIWYG editing experience.
