# OpenWebUI Nameday Pipeline Plugin

## Project Description
This project creates a pipeline plugin for OpenWebUI that integrates with the Nameday API. The plugin fetches today's nameday information for a specified country and injects it into the user prompt before sending it to the LLM.

## Features
- Fetches today's nameday for a given country code
- Injects nameday information into user prompts
- Configurable country code (default: US)
- Error handling for API failures
- Compatible with OpenWebUI pipeline system

## Usage Example
If a user asks "write a small story about one name which nameday is today", the plugin will:
1. Query the Nameday API for today's nameday
2. Extract a name from the response
3. Inject the name into the prompt: "write a small story about [name]"

## Installation
Copy the plugin file to OpenWebUI's pipeline plugins directory and restart the service.

## Configuration
Configure the country code in the plugin settings (default is US).