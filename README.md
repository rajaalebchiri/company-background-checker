# Company Background Checker

An AI-powered research team that searches the web to collect, analyze, and summarize key information about a company or business.

This project helps you:

✅ Research competitors

Verify potential partners or clients

Investigate startups and businesses

Monitor company reputation

Generate concise business intelligence reports

## How It Works

### Step 1: Collect Company Information
Gather basic company details such as:

- Official website
- Headquarters location
- Industry
- Company size
- Founding date

### Step 2: Search Recent News
Find recent news articles, announcements, achievements, controversies, or other important updates related to the company.

### Step 3: Analyze Public Reputation
Review:

- Customer reviews
- Social media presence
- Public sentiment
- Online discussions

### Step 4: Research Leadership
Investigate company executives and founders, including:

- Previous experience
- Professional background
- Reputation
- Past companies and projects

### Step 5: Generate Final Report
Combine all collected information into a clean, structured summary report.

---

# Running the App

## Chainlit Chat UI

Run the chatbot interface with:

```bash
uv run chainlit run app.py
```

---

## CLI Version

Edit the input message inside `main.py`, then run:

```bash
uv run python main.py
```

---

# Customizing the System Prompt

You can modify the system prompt in:

```bash
agent/prompts.py
```

---

# Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Then fill in the required environment variables inside `.env`.