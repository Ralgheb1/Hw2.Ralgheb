# Report - AI Customer Support for Medical Clinic Appointment Booking

## Business Use Case
This prototype automates the drafting of customer support replies for a 
medical clinic's appointment booking system. Front-desk staff receive dozens 
of repetitive patient messages daily about booking, rescheduling, and 
cancellations. The AI drafts a professional, empathetic reply that the agent 
reviews before sending, reducing response time while keeping a human in the loop.

## Model Choice
I attempted three different API providers before finding a working solution:

1. **Google Gemini API** - First attempt. Despite having a free tier, 
   all requests returned a quota error with limit: 0, suggesting the 
   free tier was blocked on my account.

2. **OpenRouter (free tier)** - Second attempt. The API connected 
   successfully but all free models were heavily rate limited, making 
   testing unreliable.

3. **Groq API (Llama 3.3 70B)** - Final choice. free, 
   fast, and reliable with no rate limiting issues. Llama 3.3 70B 
   performed well for this task - responses were professional, 
   empathetic, and followed instructions consistently.

## Baseline vs Final Design

### Version 1 (Baseline):
- Responses were warm but too long
- Invented appointment availability ("we have openings today")
- Used theatrical language like "(pause)"
- Did not consistently collect patient information

### Version 3 (Final):
- Responses are concise and focused (3-4 sentences)
- Never invents availability - always says it will check
- Immediately directs emergencies to 911
- Consistently declines medical advice
- Always ends with one clear next step

## Where the Prototype Still Fails
- Occasionally repeats the request for contact information twice
- Cannot actually check real appointment availability
- Rate limiting on free API tiers makes it unreliable for production use
- Does not handle non-English patient messages
- Requires human review before every send to ensure accuracy

## Deployment Recommendation
I would not recommend deploying this prototype without tighter controls. 
However, it shows strong potential as a draft-assist tool where a human 
agent reviews every response before sending. Recommended conditions for 
deployment:
- Integration with real scheduling system for availability
- Upgrade to a paid API tier for reliability
- Additional testing with edge cases and non-English inputs