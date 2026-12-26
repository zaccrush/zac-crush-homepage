// Who a website is for, and what it should do, on the form at /websites/#start. The functions import this file and _build/websites.py puts the same words on the page.
// Keep everything after "export default" plain JSON: the build reads it with Python. Don't rename a key: saved requests use them.
export default {
  "fighter": { "name": "A fighter or coach", "goals": { "sponsors": "Find sponsors", "fights": "Get booked for fights", "teach": "Sell seminars and privates", "story": "Tell my story" } },
  "gym": { "name": "A gym", "goals": { "members": "Bring in new members", "coaches": "Show the coaches", "kids": "Fill the kids’ classes", "visitors": "Host visitors and camps" } },
  "event": { "name": "An event", "goals": { "signups": "Sign up fighters", "seats": "Fill the seats", "sponsors": "Win sponsors", "results": "Keep the results" } },
  "business": { "name": "A small business", "goals": { "bookings": "Take bookings", "prices": "Show my prices", "explain": "Explain what we do", "start": "Tell how it started" } },
  "story": { "name": "A person or a family", "goals": { "gift": "A gift for someone", "life": "A life or a career", "trip": "A trip", "team": "A team" } },
  "rescue": { "name": "A fix, not a new site", "goals": { "domain": "My domain", "cloudflare": "Cloudflare", "github": "GitHub", "all": "All of it", "other": "Something else" } }
};
