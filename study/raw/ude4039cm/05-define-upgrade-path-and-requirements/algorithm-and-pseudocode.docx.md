---
source_file: "UDE4039CM ITB Activity Led Learning Project 1/05 Define upgrade path and requirements/algorithm_and_pseudocode.docx"
module: "UDE4039CM ITB Activity Led Learning Project 1"
week: "05 Define upgrade path and requirements"
type: docx
info: "0 images"
sha256: ff18caff9bcc4fb6fa3f6a0e4abfe441cc54b7e5d202340ce7a317414c861e53
---

# algorithm_and_pseudocode.docx

ITB Project 1 – Week 5 Task

Algorithm Design and Pseudocode

1. Task Overview

Based on your research and analysis of existing mobile devices, you are required to design algorithms and write pseudocode for multiple features of your proposed mobile device.

Your proposed device is an initial concept that may be developed further in ITB Project 2 next semester. This task focuses on translating your research findings and proposed features into logical steps that describe how the device should function.

You are expected to work independently, maintain evidence of your progress and present your work during the weekly mini viva voce.

2. Task Requirements

Task 1: Identify the Proposed Features

Review your research and select multiple features that you would like to incorporate into your proposed mobile device.

For each feature, provide:

Feature name.

Purpose and functionality.

Intended users and expected benefits.

Brief justification based on your research into existing mobile devices.

Task 2: Develop Algorithms

Write a step-by-step algorithm for each selected feature.

Each algorithm should:

Clearly identify the beginning and end.

Specify the required inputs.

Describe the processing steps.

Include appropriate decisions and conditions where necessary.

Specify the expected outputs.

Consider invalid inputs or exceptional situations where relevant.

Task 3: Write Pseudocode

Convert each algorithm into structured pseudocode.

Use appropriate pseudocode keywords, such as BEGIN, INPUT, IF, ELSE, WHILE, DISPLAY and END, wherever appropriate.

Ensure that the pseudocode follows the corresponding algorithm and is logically organised and independent of any particular programming language.

Task 4: Test the Proposed Logic

Prepare at least three test cases for each algorithm. For each test case, specify:

Test input or scenario.

Expected output.

Explanation of the expected result.

Where applicable, include normal operation, alternative conditions and invalid inputs.

Task 5: Maintain Project Progress Evidence

Maintain a project log documenting:

Features selected and reasons for selection.

Algorithms and pseudocode developed.

Changes made following testing or supervisor feedback.

Problems encountered and how they were addressed.

Progress made during the week.

3. Example: Smart Battery Management Feature

The following example demonstrates how to develop an algorithm and corresponding pseudocode for a proposed mobile device feature. Use it as a reference for the format and level of detail expected. Do not copy it as your own feature.

Feature name: Smart Battery Management

Purpose: To monitor the battery level and display an appropriate message to help users manage their device's battery.

Algorithm: Check Battery Level

Start.

Input the current battery percentage.

Check whether the battery percentage is less than 0 or greater than 100.

If the percentage is invalid, display an invalid battery level message.

Otherwise, check whether the battery percentage is below 20.

If it is below 20, display a low battery warning.

Otherwise, display that the battery level is normal.

Stop.

Corresponding pseudocode:

BEGIN

INPUT battery_percentage

IF battery_percentage < 0 OR battery_percentage > 100 THEN

DISPLAY "Invalid battery level"

ELSE IF battery_percentage < 20 THEN

DISPLAY "Low battery warning"

ELSE

DISPLAY "Battery level is normal"

END IF

END

Test cases:

| Test case | Input | Expected output |
|---|---|---|
| 1 | 15 | Low battery warning |
| 2 | 75 | Battery level is normal |
| 3 | 120 | Invalid battery level |

This example illustrates how a proposed feature can be converted into an algorithm, represented through pseudocode and checked using test cases.

4. Weekly Mini Viva Voce

Every student must present and explain their work during the weekly mini viva voce with the project supervisor.

Students should be prepared to:

Explain their proposed mobile device and selected features.

Justify their feature selection using research findings.

Explain the logic behind each algorithm.

Walk through their pseudocode and explain important statements.

Demonstrate how their algorithms handle different test cases.

Answer questions about inputs, outputs, decisions and conditions.

Explain any changes made following supervisor feedback.

Students must be able to explain their work independently and demonstrate their understanding of the submitted algorithms and pseudocode.

5. Week 5 Deliverables

By the end of Week 5, students must submit:

A list of selected features for their proposed mobile device.

A step-by-step algorithm for each selected feature.

Corresponding pseudocode for each algorithm.

At least three test cases for each algorithm.

An updated project log.

Evidence of participation in the weekly mini viva voce and feedback received.