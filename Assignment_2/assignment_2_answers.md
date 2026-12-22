# Assignment 2 – AI Security Engineer Trainee

## Question 1: Self-Rating

| Area | Rating |
|---|---|
| Large Language Models (LLM) | B |
| Deep Learning | B |
| Artificial Intelligence (AI) | B |
| Machine Learning (ML) | B |

I have a foundational understanding and practical exposure to these areas through academic learning and hands-on projects. I can implement concepts with some guidance and am actively improving my ability to work independently.

## Question 2: High-Level Architecture of an LLM Chatbot

An LLM chatbot allows users to ask questions in natural language and receive relevant responses.

The main components are:

1. **User Interface:** Allows users to enter questions through a website or application.
2. **Backend:** Receives the user's question and manages the application logic.
3. **Prompt:** Organizes the user's question and provides instructions to the LLM.
4. **Large Language Model (LLM):** Understands the input and generates a response.
5. **Database or Memory:** Can store conversation history or useful information for future interactions.
6. **Response:** The generated answer is returned and displayed to the user.

The overall flow is: User → User Interface → Backend → LLM → Response.

## Question 3: Vector Databases

A vector database is a database designed to store and search vector embeddings. Vector embeddings are numerical representations of data such as text, images or documents. They help computers understand the similarity in meaning between different pieces of information.

Unlike traditional databases that mainly search using exact values or keywords, vector databases can find information based on semantic similarity.

**Example:**

If a user searches for "How do I secure my account?", a vector database can retrieve a document about "account protection and password security", even if the exact words are different.

### Hypothetical Problem and Database Selection

**Problem:** Suppose I want to develop a chatbot that answers employees' questions using company security policies and documentation.

I would choose **ChromaDB** as the vector database for this application.

**Reasons for choosing ChromaDB:**

1. It is open-source and easy to set up for a small project or prototype.
2. It integrates well with Python and supports storing and searching vector embeddings.
3. It supports similarity search, which helps retrieve relevant documents based on the meaning of a user's question.
4. It can store metadata along with embeddings, which helps filter and organize documents.

### How it would work

First, company security documents would be divided into smaller text sections. An embedding model would convert these sections into numerical vectors, which would then be stored in ChromaDB.

When an employee asks a question, the chatbot converts the question into a vector and searches ChromaDB for similar document sections. The retrieved information is then provided to the LLM, which generates an answer based on the company documentation.

This approach is called Retrieval-Augmented Generation (RAG). It helps the chatbot provide more relevant answers using the organization's own information.