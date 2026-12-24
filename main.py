from provider_abstraction_layer import get_response

print("=" * 45)
print("       MULTI-LLM PLAYGROUND")
print("=" * 45)

print("\nChoose an LLM provider:")

print("1. OpenAI")
print("2. Gemini")
print("3. Anthropic")
print("4. Groq")


choice = input("\nEnter your choice (1-4): ").strip()

providers = {
    "1": "openai",
    "2": "gemini",
    "3": "anthropic",
    "4": "groq"
}

provider = providers.get(choice)

if not provider:

    print("Invalid provider selection.")

else:

    prompt = input("\nEnter your prompt: ").strip()


    if not prompt:
        print("Prompt cannot be empty.")

    else:

        try:

            print("\nGenerating response...\n")

            result = get_response(
                provider,
                prompt
            )

            print("=" * 45)
            print(f"PROVIDER: {provider.upper()}")
            print("=" * 45)

            print(result)

        except Exception as error:

            print("\nAn error occurred:")
            print(error)


    



