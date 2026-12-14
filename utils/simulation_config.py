import owlready2

from agents.service_provider_agent import ServiceProviderAgent
from agents.service_consumer_agent import ServiceConsumerAgent

from utils.service import Service
import utils.personality_profiles as personality_profiles

def set_up_simulation_config():
    provider_agents, consumer_agents = read_config_test()
    
    simulation_config = {
        "provider_agents": provider_agents,
        "consumer_agents": consumer_agents,
    }

    return simulation_config

def read_config_owl():
    provider_agents = []
    consumer_agents = []
    
    return provider_agents, consumer_agents

def read_config_test():
    provider_agents = []
    consumer_agents = []

    # provider agents' instances

    provider_agents.append(
        ServiceProviderAgent(
            "provider1@localhost",
            "password",
            [Service("A", 10, 3), Service("B", 15, 5)],
            personality={
                "personality profile": personality_profiles.anti_gamification
            },
        )
    )
    provider_agents.append(
        ServiceProviderAgent(
            "provider2@localhost",
            "password",
            [Service("A", 8, 4), Service("C", 20, 2)],
            personality={"personality profile": personality_profiles.creative_innovator},
        )
    )
    
    # consumer agents' instances
    consumer_agents.append(
        ServiceConsumerAgent(
            "consumer1@localhost",
            "password",
            providers={provider.jid: {"services": None} for provider in provider_agents},
        )
    )

    return provider_agents, consumer_agents