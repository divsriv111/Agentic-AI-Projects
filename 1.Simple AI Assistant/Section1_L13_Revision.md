# Day 1 - Simple AI Assistant

**Conversation loop**  
Read user input → send the prompt via an API → display the model’s reply → repeat until the user exits.

## Key concepts

| Term | What to remember |
| --- | --- |
| Assistant | The Python app that takes instructions and displays replies. |
| Agent | Can also decide what to do and take actions independently. |
| AI model | A pretrained language model that generates the reply. |
| Ollama | Runs models locally. Once downloaded, they work offline without per-call API fees. |
| API | The interface the app uses to send requests and receive replies. |
| Prompt | The instruction given to the model, such as “Explain Python in one sentence.” |

## Quick self-check

- **How did the app evolve?** One fixed question → any typed question → repeated conversation.
- **How can you change the task without editing the code?** Change the prompt.
- **Does a conversation loop make the assistant an agent?** No. The loop repeats, but the user still directs each step.
