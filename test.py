from agent.research_agent import should_search  # type: ignore[import]

print(should_search("What is the latest news on AI?"))  # Expected: True
print(should_search("What is Python?"))  # Expected: False