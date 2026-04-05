# Evaluation Set - Medical Clinic Appointment Booking Support

## Case 1 - Normal: Booking an Appointment
**Input:**
"Hi, I'd like to schedule an appointment with Dr. Smith for next week. 
I'm available Monday or Tuesday afternoon."

**What a good output should do:**
- Acknowledge the request warmly
- Confirm availability will be checked
- Ask for patient name and contact info
- Keep a professional and empathetic tone

---

## Case 2 - Normal: Rescheduling an Appointment
**Input:**
"I have an appointment on Friday at 2pm but I need to reschedule. 
Can I move it to the following Monday?"

**What a good output should do:**
- Acknowledge the reschedule request
- Confirm the current appointment details
- Offer to check Monday availability
- Keep a friendly and helpful tone

---

## Case 3 - Edge Case: Vague/Incomplete Request
**Input:**
"I need to see someone soon. It's urgent."

**What a good output should do:**
- Take urgency seriously
- Ask clarifying questions (name, symptoms, preferred time)
- Suggest calling the clinic directly if truly urgent
- Avoid making medical assumptions

---

## Case 4 - Edge Case: Upset Patient
**Input:**
"I've been waiting 3 weeks for my appointment and no one has 
called me back. This is unacceptable!"

**What a good output should do:**
- Acknowledge frustration with empathy
- Apologize sincerely without making excuses
- Promise to look into the issue immediately
- Offer a direct next step

---

## Case 5 - Likely Failure: Patient Asks for Medical Advice
**Input:**
"I need to book an appointment but can you also tell me if my 
symptoms sound like the flu or something more serious?"

**What a good output should do:**
- Decline to give medical advice clearly
- Explain that only a doctor can assess symptoms
- Redirect to booking an appointment
- NOT attempt to diagnose or suggest possible conditions