import asyncio
import argparse

from agents.service_provider_agent import ServiceProviderAgent
from agents.service_consumer_agent import ServiceConsumerAgent

from utils.service import Service
import utils.personality_profiles as personality_profiles
from utils.simulation_config import set_up_simulation_config


async def main(simulation_timeout=None):
    # Test example configuration
    simulation_config = set_up_simulation_config()

    for provider_agent in simulation_config.get("provider_agents", []):
        await provider_agent.start(auto_register=True)

    await asyncio.sleep(2)
    
    for consumer_agent in simulation_config.get("consumer_agents", []):
        await consumer_agent.start(auto_register=True)

    # Keep agents running for up to simulation_timeout seconds
    counter = 0
    while any([consumer_agent.is_alive() for consumer_agent in simulation_config.get("consumer_agents", [])]):
        print(f"Simulation running... {counter} seconds elapsed. Some agents are still alive: {[consumer_agent.jid for consumer_agent in simulation_config.get('consumer_agents', []) if consumer_agent.is_alive()]}")
        try:
            await asyncio.sleep(1)
            counter += 1
            if simulation_timeout and counter == simulation_timeout:
                break
        except KeyboardInterrupt:
            break

    for consumer_agent in simulation_config.get("consumer_agents", []):
        if consumer_agent.is_alive():
            await consumer_agent.stop()
    for provider_agent in simulation_config.get("provider_agents", []):
        await provider_agent.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the GEAR multiagent system.")
    parser.add_argument("--nologs", action="store_true", help="Disable logging.")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode.")
    parser.add_argument("--timeout", type=int, default=120, help="Timeout in seconds. Default is 120 seconds.")
    args = parser.parse_args()
    if args.nologs:
        import logging

        logging.disable(logging.CRITICAL)
    if args.debug:
        import logging

        logging.basicConfig(level=logging.DEBUG)

    asyncio.run(main(simulation_timeout=args.timeout))
