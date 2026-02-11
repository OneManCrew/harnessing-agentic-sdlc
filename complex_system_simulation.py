from crewai import Agent, Task, Crew, Process
from crewai.environments import SimCityEnvironment
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import asyncio
import os

# Configure environment variables
API_KEY = os.getenv('SIMCITY_API_KEY')

# Load a transformer model for decision making
model_name = 'facebook/bart-large'
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

class ResourceManagementAgent(Agent):
    def __init__(self, name: str, environment: SimCityEnvironment):
        super().__init__(name)
        self.environment = environment

    async def manage_resources(self):
        """Agent manages resources by making decisions based on the environment state."""
        state = await self.environment.get_state()
        inputs = tokenizer(state, return_tensors="pt", truncation=True)
        outputs = model.generate(**inputs)
        decision = tokenizer.decode(outputs[0], skip_special_tokens=True)
        await self.environment.apply_decision(decision)

async def main():
    # Initialize the simulation environment
    environment = SimCityEnvironment(api_key=API_KEY)
    agent = ResourceManagementAgent(name="CityManager", environment=environment)

    crew = Crew(agents=[agent])
    process = Process(name="City Management Process", crew=crew, tasks=[Task(func=agent.manage_resources)])

    try:
        # Run the simulation
        await process.run()
    except Exception as e:
        print(f"Error during simulation: {e}")

# Run the event loop
if __name__ == "__main__":
    asyncio.run(main())
