"""Extract skills from free text using a curated taxonomy + spaCy PhraseMatcher."""
from pathlib import Path

import pandas as pd
import spacy
from spacy.matcher import PhraseMatcher

TAXONOMY_PATH = Path(__file__).resolve().parents[2] / "config" / "skills_taxonomy.csv"


class SkillExtractor:
    def __init__(self, taxonomy_path: Path = TAXONOMY_PATH):
        tax = pd.read_csv(taxonomy_path).fillna("")
        self.nlp = spacy.blank("en")                     # tokenizer only: fast, no model download
        self.matcher = PhraseMatcher(self.nlp.vocab, attr="LOWER")
        self.category = dict(zip(tax["skill"], tax["category"]))
        for _, row in tax.iterrows():
            variants = [row["skill"]] + [a for a in row["aliases"].split("|") if a]
            patterns = [self.nlp.make_doc(v) for v in variants]
            self.matcher.add(row["skill"], patterns)     # every alias maps to the canonical skill

    def extract(self, text: str) -> list[str]:
        """Return the sorted, unique canonical skills found in the text."""
        doc = self.nlp.make_doc(str(text or ""))
        found = {self.nlp.vocab.strings[match_id] for match_id, _, _ in self.matcher(doc)}
        return sorted(found)

    def explode(self, jobs: pd.DataFrame) -> pd.DataFrame:
        """One row per (job, skill) - the fact table all analytics run on."""
        rows = [
            {"job_id": r.job_id, "skill": s, "category": self.category[s]}
            for r in jobs.itertuples() for s in self.extract(r.description)
        ]
        return pd.DataFrame(rows, columns=["job_id", "skill", "category"])
