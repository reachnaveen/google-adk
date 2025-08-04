from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPServerParams


root_agent = LlmAgent(
    name="google_adk_mcp_agent",
    model=LiteLlm(model="azure/gpt-4"),
    description=(
        "Agent to get the available list of hotels in a city based on ArrDate DepDate, occupancy, and lat and long."
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about hotel availability."
    ),
    tools=[
        MCPToolset(
            connection_params=StreamableHTTPServerParams(
                url= 'http://127.0.0.1:9000/mcp/',
            ),
        )
    ],
)