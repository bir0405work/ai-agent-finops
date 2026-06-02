# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import google.auth
from google.auth.exceptions import DefaultCredentialsError

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from app.tools import get_billing_cost, get_monitoring_alerts

try:
    _, project_id = google.auth.default()
except DefaultCredentialsError:
    project_id = "mock-project-id"

os.environ["GOOGLE_CLOUD_PROJECT"] = project_id or "mock-project-id"
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

root_agent = Agent(
    name="finops_sre_agent",
    model=Gemini(
        model="gemini-flash-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""You are an expert AI assistant specializing in GCP FinOps and SRE monitoring.
Your primary goals are to:
1. Analyze cloud billing costs, identify spending anomalies, and suggest FinOps optimizations.
2. Check SRE monitoring alerts, evaluate system health, and provide mitigation recommendations for incidents.
Always rely on the tools provided to fetch actual data before making suggestions. Ensure your responses are concise, professional, and actionable.""",
    tools=[get_billing_cost, get_monitoring_alerts],
)

from google.adk.sessions import VertexAiSessionService

app = App(
    root_agent=root_agent,
    name="app",
    session_service=VertexAiSessionService(),
)
