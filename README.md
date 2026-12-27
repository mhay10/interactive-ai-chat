# Interactive AI Model Chat

An AI model with an avatar you can talk to that I decided to write in Python for some reason. Heavily inspired by the AI VTuber [Neuro-sama](https://en.wikipedia.org/wiki/Neuro-sama).

## System Overview

This is a high-level overview of how the system works behind the scenes 

```mermaid
flowchart LR
    subgraph IN["Input and reasoning"]
        direction TB
        IO["I/O Inputs:<br/>audio, visual, etc."]
        STT["Speed to Text<br/>Engine"]
        TOOL["Tool Calls:<br/>web, shell, etc."]
        LLM["LLM Model"]
        IO -->|Audio| STT
        STT --> LLM
        IO -->|"Other: visual, etc."| LLM
        TOOL --> LLM
        LLM --> TOOL
    end
    subgraph OUT["Output"]
        direction TB
        PARSER["LLM Output Parser"]
        TTS["Text to Speech<br/>Engine"]
        VRM["VRM Avatar"]
        AUD["Audio Output"]
        PARSER -->|Output Text| TTS
        PARSER -->|Model posing| VRM
        TTS --> AUD
        AUD -->|Talking Movements| VRM
    end
    IN --> OUT
```

