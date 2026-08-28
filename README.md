# Simple Graph Maker

A Python-based desktop application designed to make basic graph creation and data visualization easier through a simple graphical interface.

The application allows users to enter data manually, select a graph type, generate the visualization, make basic customizations, and save the resulting graph as a PNG image. It is designed with simplicity in mind, particularly for users who may have little or no programming experience.

## Overview

Creating a graph with Python normally requires writing code and working directly with visualization libraries. The **Simple Graph Maker** provides a graphical interface that handles this process through user inputs and predefined graph-making functions.

The project was developed as a hands-on exploration of **Python GUI development, data visualization, and AI-assisted coding**.

## Objectives

* Provide a simple graphical interface for creating and visualizing data.
* Allow users to create graphs without directly writing plotting code.
* Support multiple commonly used graph types.
* Provide basic customization options.
* Allow users to save generated visualizations as PNG images.
* Make basic data visualization more accessible to users with minimal programming knowledge.

## Current Features

### Graph Types

The application currently supports:

* **Vertical Bar Graphs**
* **Horizontal Bar Graphs**
* **Line Graphs**
* **Histograms**

### Manual Data Entry

Users can enter the required data directly through the application's graphical interface and generate the selected graph.

### Basic Customization

The application currently provides basic customization options for generated graphs, including the ability to **change line colours** where applicable.

More advanced customization options are planned for future development.

### Graph Display

Generated graphs are displayed directly within the application interface using Matplotlib's `FigureCanvasTkAgg`, allowing users to view the visualization without having to work with a separate plotting window.

### Save as PNG

Users can save their generated graphs as **PNG image files**, making it possible to use the visualizations outside the application.

## Technologies Used

| Technology     | Purpose                                         |
| -------------- | ----------------------------------------------- |
| **Python**     | Core programming language and application logic |
| **Tkinter**    | Building the graphical user interface           |
| **Matplotlib** | Creating and displaying graphs                  |

### 1. Launch the Application

The application opens with a graphical interface through which the user can select the desired graph-making option.

### 2. Select Graph Type

The user selects the type of graph they want to create, such as a bar graph, line graph, or histogram.

### 3. Enter Data

The user provides the data required to generate the selected visualization through the application's input fields.

### 4. Generate the Graph

The application processes the input and uses the appropriate Matplotlib functionality to generate the graph.

### 5. Save

After generating the graph, users can apply the available basic customization options and save the resulting visualization as a PNG image.

### Note: ### The current version is run locally by executing the Python source code.

## Project Structure

The application's functionality is organised into different functions responsible for handling the interface and individual graph types.

### Main Application

The `graph_maker` function initializes the main application window and manages the interface according to user interaction.

### Graph Functions

Individual functions handle different graph types and process the relevant user input before generating the visualization.

Examples include functions such as:

* `plot_vertical_bar`
* `plot_line_chart`

Other graph-specific functions follow the same general approach.

### Graph Rendering

Matplotlib is integrated with Tkinter using:

`FigureCanvasTkAgg`

This allows generated graphs to be displayed directly within the application's GUI.

## Error Handling

The application includes input validation to handle common issues during graph creation, such as invalid data values.

The aim is to provide a more user-friendly experience by preventing invalid inputs from causing unexpected behaviour.

## AI-Assisted Development

Parts of this project were developed with assistance from **ChatGPT**.

ChatGPT was used selectively for portions of **code generation and debugging** during development. The overall project idea, functionality, workflow, user interface requirements, and development direction were independently planned.

The process provided practical experience in using generative AI as a development aid while reviewing, adapting, and integrating AI-generated code into the application.

## What I Learned

Through this project, I gained practical experience with:

* Building graphical user interfaces using **Tkinter**.
* Creating different types of visualizations with **Matplotlib**.
* Connecting user input with program functionality.
* Embedding Matplotlib visualizations inside a Tkinter application.
* Implementing basic graph customization.
* Saving generated visualizations as image files.
* Handling and validating user input.
* Using generative AI as an **AI-assisted coding tool** while maintaining control over the project's design and functionality.

## Future Improvements

The current version focuses on manual data entry and basic graph creation. Potential future improvements include:

* Adding support for **importing and visualizing data from CSV files**.
* Expanding graph customization options, including:

  * Graph titles
  * Axis labels
  * Additional colour options
  * Other visual properties
* Adding support for additional graph types, such as:

  * Pie charts
  * Scatter plots
* Adding more flexible data-entry options.
* Enabling graphs to update dynamically when input data is edited.
* Improving the overall user interface and user experience.

## Conclusion

The **Simple Graph Maker** is a hands-on project focused on making basic data visualization accessible through a graphical interface.

By combining **Python, Tkinter, and Matplotlib**, the application allows users to enter data, generate different types of graphs, apply basic customization, and save their visualizations as PNG files without needing to write plotting code themselves.

The project also served as practical experience in GUI development, data visualization, input validation, and AI-assisted software development, while providing a foundation for adding more advanced data-handling and visualization features in the future.
# Simple-Graph-Maker
