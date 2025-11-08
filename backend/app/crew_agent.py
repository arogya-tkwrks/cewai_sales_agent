from typing import List, Optional
import sys
import os


# Example import — adjust based on your actual CrewAI project structure
# from sales_agent_crewai.crew import SalesOfferCrew
from marketing_agent.crew import MarketingAgent

class SalesAgentService:
    """
    Service to integrate with your CrewAI sales agent.
    This assumes your CrewAI project follows a similar structure
    to the standard CrewAI template.
    """

    def __init__(self):
        """Initialize the sales agent"""
        
        self.crew = MarketingAgent()
        

    def get_agent_response(self, user_message: str, chat_history: Optional[List[dict]] = None) -> str:
        """
        Get response from CrewAI sales agent.

        Args:
            user_message: The user's message.
            chat_history: Previous messages in the conversation.

        Returns:
            Agent's response as a string.
        """
        # For now, this is a placeholder implementation
        # Replace this with actual CrewAI integration
        # Example:
        try:
            inputs = {
                "user_message": user_message,
                "chat_history": chat_history or []
            }
            result = self.crew.crew().kickoff(inputs=inputs)
            return str(result)
        except Exception as e:
            return f"I apologize, but I encountered an error processing your request: {str(e)}"

        # message_lower = user_message.lower()

        # # Simple keyword-based logic (placeholder)
        # if any(word in message_lower for word in ['product', 'service', 'offering', 'solution']):
        #     return (
        #         "I'd be happy to tell you about our products! We offer a comprehensive range of "
        #         "solutions designed to meet your business needs. Our flagship offerings include "
        #         "enterprise software, cloud services, and consulting packages — all tailored to "
        #         "drive efficiency and growth. What specific area are you most interested in?"
        #     )

        # elif any(word in message_lower for word in ['price', 'cost', 'pricing', 'how much', 'payment']):
        #     return (
        #         "Great question! Our pricing is flexible and scalable based on your needs. "
        #         "We offer three main tiers: Starter ($99/month), Professional ($299/month), "
        #         "and Enterprise (custom pricing). Each tier includes different features and support levels. "
        #         "Would you like to explore a specific tier?"
        #     )

        # elif any(word in message_lower for word in ['help', 'support', 'assist', 'question']):
        #     return (
        #         "I'm here to help! As your sales assistant, I can provide information about our products, "
        #         "pricing, and features, and help guide you through the decision-making process. "
        #         "I can also connect you with our team for personalized demonstrations or consultations. "
        #         "What specific assistance do you need today?"
        #     )

        # elif any(word in message_lower for word in ['buy', 'purchase', 'interested', 'demo', 'trial']):
        #     return (
        #         "Excellent! I'm excited to help you move forward. We offer free 14-day trials of all our products, "
        #         "and I can arrange a personalized demo with one of our specialists. We also provide flexible onboarding "
        #         "support to ensure a smooth transition. Would you like to start with a trial, schedule a demo, "
        #         "or discuss the implementation process?"
        #     )

        # else:
        #     return (
        #         "Thank you for your message! As your sales assistant, I'm here to help you discover "
        #         "how our solutions can benefit your business. I can provide information about our products, "
        #         "pricing, and features, or help you get started with a trial or demo. How can I assist you today?"
        #     )

    def initialize_conversation(self) -> str:
        """Return the initial greeting message"""
        return (
            "Hello! I'm your AI sales assistant. I'm here to help you discover the perfect solution "
            "for your business needs. Whether you're interested in learning about our products, "
            "pricing, or want to schedule a demo, I'm here to guide you. How can I help you today?"
        )


# Singleton instance
sales_agent_service = SalesAgentService()


# from typing import List, Optional
# from sales_agent.marketing_agent.crew import MarketingAgent


# class SalesAgentService:
#     """
#     Service to integrate with your CrewAI marketing agent.
#     """

#     def __init__(self):
#         """Initialize the CrewAI marketing agent"""
#         # Initialize the CrewAI agent only once
#         self.crew_instance = MarketingAgent().crew()

#     def get_agent_response(self, user_message: str, chat_history: Optional[List[dict]] = None) -> str:
#         """
#         Get response from CrewAI marketing agent.

#         Args:
#             user_message: The user's message.
#             chat_history: Previous messages in the conversation.

#         Returns:
#             Agent's response as a string.
#         """
#         try:
#             inputs = {
#                 "user_input": user_message,
#                 "chat_history": chat_history or []
#             }

#             result = self.crew_instance.kickoff(inputs=inputs)
#             return str(result.final_output)  # crewai result object has final_output
#         except Exception as e:
#             return f"⚠️ Error from marketing agent: {str(e)}"

#     def initialize_conversation(self) -> str:
#         """Return the initial greeting message"""
#         return (
#             "Hello! I'm your AI marketing assistant. I can help you analyze campaigns, "
#             "optimize SEO, or generate marketing insights. What would you like to work on today?"
#         )


# # Singleton instance
# sales_agent_service = SalesAgentService()
