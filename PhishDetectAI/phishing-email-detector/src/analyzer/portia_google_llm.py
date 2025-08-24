import requests

class EmailAnalyzer:
    def __init__(self):
        self.portia_api_key = 'prt-bE1SMwFi.N6Rp5dsAltfZyej1N2j7ZrqwSIjPZDsU'
        self.google_api_key = 'AIzaSyD2b3GingkYoZM1nEoLGI_QXDcjyvE3X0I'
        self.risk_scores = {
            "low": 1,
            "medium": 5,
            "high": 10
        }

    def analyze(self, email):
        subject = email.get('subject', '')
        body = email.get('body', '')
        links = email.get('links', [])

        # Step 1: Analyze with Portia AI
        portia_result = self.analyze_with_portia(subject, body, links)

        # Step 2: Further analyze with Google LLM
        llm_result = self.analyze_with_google_llm(subject, body, links)

        # Combine results (simple example)
        risk_score = max(portia_result['risk_score'], llm_result['risk_score'])
        label = "Phishing" if risk_score > 7 else ("Suspicious" if risk_score > 3 else "Safe")
        explanation = f"Portia: {portia_result['explanation']} | Google LLM: {llm_result['explanation']}"

        return risk_score, label, explanation

    def analyze_with_portia(self, subject, body, links):
        url = "https://api.portia.ai/v1/analyze"
        headers = {"Authorization": f"Bearer {self.portia_api_key}"}
        payload = {
            "subject": subject,
            "body": body,
            "links": links
        }
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            data = response.json()
            return {
                "risk_score": data.get("risk_score", 0),
                "explanation": data.get("explanation", "No explanation from Portia.")
            }
        except Exception as e:
            return {"risk_score": 0, "explanation": f"Portia error: {e}"}

    def analyze_with_google_llm(self, subject, body, links):
        url = f"https://generativelanguage.googleapis.com/v1beta2/models/text-bison-001:generateText?key={self.google_api_key}"
        prompt = f"Analyze this email for phishing risk:\nSubject: {subject}\nBody: {body}\nLinks: {links}"
        payload = {
            "prompt": {"text": prompt},
            "temperature": 0.2,
            "candidate_count": 1
        }
        try:
            response = requests.post(url, json=payload, timeout=10)
            data = response.json()
            # Parse LLM output for risk score and explanation (customize as needed)
            text = data['candidates'][0]['output']
            risk_score = 5 if "phishing" in text.lower() else (2 if "suspicious" in text.lower() else 0)
            explanation = text
            return {"risk_score": risk_score, "explanation": explanation}
        except Exception as e:
            return {"risk_score": 0, "explanation": f"Google LLM error: {e}"}