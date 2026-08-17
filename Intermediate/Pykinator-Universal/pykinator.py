import json
import os
import random

try:
    import requests
except ImportError:
    print("This script needs the 'requests' package. Install it with:\n    pip install requests")
    raise SystemExit(1)

CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "universal_cache.json")

ANSWER_VALUES = {
    "y": 1.0, "yes": 1.0,
    "n": 0.0, "no": 0.0,
    "p": 0.75, "probably": 0.75,
    "pn": 0.25, "probably not": 0.25,
    "idk": 0.5, "dontknow": 0.5, "dk": 0.5, "?": 0.5,
}

GENERIC_QUESTIONS = [
    ("is_real", "Is it a real (non-fictional) entity?", "real", "fictional character"),
    ("is_person", "Is it a person or human-like being?", "person", None),
    ("is_place", "Is it a place (city, country, landmark)?", "place", None),
    ("is_animal", "Is it an animal or living creature (not human)?", "animal", None),
    ("is_thing", "Is it an object, invention, brand, or concept?", "thing", None),
    ("is_alive", "Is it currently alive / does it still exist today?", "living", "historical"),
    ("is_male", "Is it male?", "male", "female"),
    ("is_media", "Is it from a movie, show, game, or book?", "fictional character", None),
]
PHASE1_COUNT = 5
FALLBACK_QUESTIONS = GENERIC_QUESTIONS[PHASE1_COUNT:]

JUNK_CATEGORY_MARKERS = [
    "wikipedia", "cs1 ", "articles with", "pages using", "webarchive",
    "short description", "commons category", "all stub", "stub articles",
    "template", "redirect", "disambiguation", "use mdy dates", "use dmy dates",
    "pages with", "wayback", "dead external links", "dynamic lists",
    "all articles", "containing", "cs1:", "errors:",
]

def clean_categories(cats):
    out = []
    for c in cats:
        low = c.lower()
        if any(marker in low for marker in JUNK_CATEGORY_MARKERS):
            continue
        out.append(c)
    return out

def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}

def save_cache(cache):
    try:
        with open(CACHE_FILE, "w") as f:
            json.dump(cache, f, indent=2)
    except OSError:
        pass

class WikipediaClient:

    def __init__(self, lang="en", timeout=8):
        self.api = f"https://{lang}.wikipedia.org/w/api.php"
        self.timeout = timeout
        self.headers = {"User-Agent": "Pykinator/1.0 (educational guessing game)"}

    def search(self, query, limit=10):
        query = (query or "").strip() or "notable"
        params = {
            "action": "query", "list": "search", "srsearch": query,
            "format": "json", "srlimit": limit,
        }
        try:
            r = requests.get(self.api, params=params, timeout=self.timeout, headers=self.headers)
            r.raise_for_status()
            data = r.json()
            return [(item["title"], item.get("snippet", "")) for item in data.get("query", {}).get("search", [])]
        except (requests.RequestException, ValueError, KeyError):
            return []

    def get_details(self, titles):
        titles = [t for t in titles if t]
        if not titles:
            return {}
        params = {
            "action": "query", "prop": "extracts|categories",
            "exintro": 1, "explaintext": 1, "cllimit": 50,
            "titles": "|".join(titles), "format": "json",
        }
        try:
            r = requests.get(self.api, params=params, timeout=self.timeout, headers=self.headers)
            r.raise_for_status()
            data = r.json()
            pages = data.get("query", {}).get("pages", {})
            out = {}
            for page in pages.values():
                title = page.get("title")
                if not title:
                    continue
                extract = page.get("extract", "") or ""
                cats = [c.get("title", "").replace("Category:", "") for c in page.get("categories", [])]
                out[title] = {"extract": extract, "categories": clean_categories(cats)}
            return out
        except (requests.RequestException, ValueError, KeyError):
            return {}

class WikiCandidate:
    def __init__(self, title, snippet="", extract="", categories=None):
        self.title = title
        self.snippet = snippet
        self.extract = extract or ""
        self.categories = categories or []
        self.base_score = 0.0
        self.score = 0.0

class UniversalEngine:
    MAX_QUESTIONS = 15
    GUESS_THRESHOLD = 6.0
    GUESS_GAP = 3.0

    def __init__(self):
        self.wiki = WikipediaClient()
        self.cache = load_cache()
        self.affirmed = []
        self.negated = []
        self.excluded = set()
        self.candidates_by_title = {}
        self.asked_generic_keys = set()
        self.asked_categories = set()

    def build_query(self):
        seen = []
        for kw, _ in reversed(self.affirmed):
            if kw not in seen:
                seen.append(kw)
            if len(seen) >= 6:
                break
        return " ".join(seen)

    def score_candidate(self, c):
        text = ((c.extract or "") + " " + " ".join(c.categories)).lower()
        score = c.base_score
        for kw, weight in self.affirmed:
            if kw.lower() in text:
                score += 2.0 * weight
        for kw, weight in self.negated:
            if kw.lower() in text:
                score -= 3.0 * weight
        cached = self.cache.get(c.title)
        if cached:
            overlap = len(set(k for k, _ in self.affirmed) & set(cached.get("keywords", [])))
            score += overlap * 1.5 + min(cached.get("hits", 0), 5) * 0.5
        c.score = score

    def rescore_all(self):
        for c in self.candidates_by_title.values():
            self.score_candidate(c)

    @property
    def candidates(self):
        ranked = [c for c in self.candidates_by_title.values() if c.title not in self.excluded]
        ranked.sort(key=lambda c: c.score, reverse=True)
        return ranked

    def refresh_candidates(self):
        query = self.build_query()
        results = self.wiki.search(query, limit=10)
        titles = [t for t, _ in results if t not in self.excluded]
        details = self.wiki.get_details(titles)
        for title, snippet in results:
            if title in self.excluded:
                continue
            d = details.get(title, {})
            existing = self.candidates_by_title.get(title)
            base = existing.base_score if existing else 0.0
            c = WikiCandidate(title=title, snippet=snippet,
                               extract=d.get("extract", ""), categories=d.get("categories", []))
            c.base_score = base
            self.candidates_by_title[title] = c
        for t in list(self.candidates_by_title.keys()):
            if t in self.excluded:
                del self.candidates_by_title[t]
        self.rescore_all()

    def record_generic(self, key, val, yes_kw, no_kw):
        self.asked_generic_keys.add(key)
        if val >= 0.6 and yes_kw:
            self.affirmed.append((yes_kw, val))
        elif val <= 0.4 and no_kw:
            self.affirmed.append((no_kw, 1.0 - val))

    def next_dynamic_question(self):
        ranked = self.candidates
        if len(ranked) < 2:
            return self._fallback_generic_question()

        top, second = ranked[0], ranked[1]
        top_only = [c for c in top.categories if c not in second.categories and c not in self.asked_categories]
        second_only = [c for c in second.categories if c not in top.categories and c not in self.asked_categories]

        if top_only:
            cat = random.choice(top_only[:5])
            self.asked_categories.add(cat)
            return {"type": "category", "text": f"Is it associated with '{cat}'?",
                     "boost_title": top.title, "penalize_title": second.title, "keyword": cat}
        if second_only:
            cat = random.choice(second_only[:5])
            self.asked_categories.add(cat)
            return {"type": "category", "text": f"Is it associated with '{cat}'?",
                     "boost_title": second.title, "penalize_title": top.title, "keyword": cat}
        return self._fallback_generic_question()

    def _fallback_generic_question(self):
        for key, text, yes_kw, no_kw in FALLBACK_QUESTIONS:
            if key not in self.asked_generic_keys:
                self.asked_generic_keys.add(key)
                return {"type": "generic", "text": text, "yes_kw": yes_kw, "no_kw": no_kw, "key": key}
        return None

    def apply_answer(self, q, val):
        if q["type"] == "category":
            kw = q["keyword"]
            boost = self.candidates_by_title.get(q["boost_title"])
            penalize = self.candidates_by_title.get(q["penalize_title"])
            if val >= 0.6:
                self.affirmed.append((kw, val))
                if boost:
                    boost.base_score += 5.0 * val
                if penalize:
                    penalize.base_score -= 4.0 * val
            elif val <= 0.4:
                self.negated.append((kw, 1.0 - val))
                if boost:
                    boost.base_score -= 4.0 * (1.0 - val)
                if penalize:
                    penalize.base_score += 3.0 * (1.0 - val)
        else:
            yes_kw, no_kw = q["yes_kw"], q["no_kw"]
            if val >= 0.6 and yes_kw:
                self.affirmed.append((yes_kw, val))
            elif val <= 0.4 and no_kw:
                self.affirmed.append((no_kw, 1.0 - val))
        self.rescore_all()

    def best_guess(self):
        ranked = self.candidates
        if not ranked:
            return None
        top = ranked[0]
        second_score = ranked[1].score if len(ranked) > 1 else -999.0
        asked_total = len(self.asked_generic_keys) + len(self.asked_categories)
        if top.score >= self.GUESS_THRESHOLD and (top.score - second_score) >= self.GUESS_GAP:
            return top
        if asked_total >= self.MAX_QUESTIONS and top.score > 0:
            return top
        return None

    def exclude(self, title):
        self.excluded.add(title)
        self.candidates_by_title.pop(title, None)

    def remember_success(self, candidate):
        self._remember(candidate.title)

    def remember_success_named(self, name):
        self._remember(name)

    def _remember(self, title):
        kws = list({k for k, _ in self.affirmed})
        entry = self.cache.get(title, {"keywords": [], "hits": 0})
        merged = list(set(entry.get("keywords", [])) | set(kws))
        self.cache[title] = {"keywords": merged, "hits": entry.get("hits", 0) + 1}
        save_cache(self.cache)

def ask_yes_no(prompt):
    while True:
        raw = input(prompt + "  [y/n/p=probably/pn=probably not/idk]: ").strip().lower()
        if raw in ANSWER_VALUES:
            return ANSWER_VALUES[raw]
        print("  -> Please answer y, n, p, pn, or idk.")

def play_round():
    engine = UniversalEngine()
    print("\nThink of ANY real or fictional entity - a person, animal, place, or thing.")
    print("I'll search Wikipedia live and try to guess it.\n")

    phase1 = GENERIC_QUESTIONS[:PHASE1_COUNT]
    for i, (key, text, yes_kw, no_kw) in enumerate(phase1, 1):
        val = ask_yes_no(f"Q{i}: {text}")
        engine.record_generic(key, val, yes_kw, no_kw)

    print("\nSearching Wikipedia...")
    engine.refresh_candidates()
    q_num = len(phase1)

    while q_num < engine.MAX_QUESTIONS + PHASE1_COUNT:
        guess = engine.best_guess()
        if guess:
            print(f"\n>> My guess: {guess.title}")
            if guess.extract:
                snippet = guess.extract.strip().split("\n")[0]
                if len(snippet) > 180:
                    snippet = snippet[:180] + "..."
                print(f"   {snippet}")
            q_num += 1
            if ask_yes_no("Is that it?") == 1.0:
                engine.remember_success(guess)
                print(f"\nCorrect! It was {guess.title}. I'll remember what led here for next time.")
                return True
            print("Not it - let me narrow it down further.\n")
            engine.exclude(guess.title)
            continue

        q = engine.next_dynamic_question()
        if q is None:
            engine.refresh_candidates()
            if engine.best_guess():
                continue
            break

        q_num += 1
        val = ask_yes_no(f"Q{q_num}: {q['text']}")
        engine.apply_answer(q, val)

        if q_num % 3 == 0:
            engine.refresh_candidates()

    name = input("\nI'm stuck! What is it? (its Wikipedia page title works best): ").strip()
    if name:
        engine.remember_success_named(name)
        print(f"Thanks - I've noted the traits you confirmed under '{name}' for next time.")
    return False

def play_game():
    print("=" * 62)
    print("        P Y K I N A T O R   -   U N I V E R S A L")
    print("   No pre-loaded database. Live Wikipedia-powered guessing.")
    print("=" * 62)
    while True:
        play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for playing PYKINATOR UNIVERSAL! Goodbye.")
            break

if __name__ == "__main__":
    play_game()
