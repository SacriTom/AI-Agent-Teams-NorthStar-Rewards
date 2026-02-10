"""
NorthStar Rewards — Challenge System
Agent 03: Max the Maker | Team AWESOME

Gamification mechanics: Welcome Week onboarding, Weekly Challenges,
and streak-based engagement.

Implements Dana's Solution Design (Sections 3, 4.2 F2/F5/F6, 5).
"""

from datetime import date, timedelta
from dataclasses import dataclass, field
from typing import Optional
from data_models import (
    Member, Challenge, ChallengeProgress, ChallengeType, TierName,
)


# --- Welcome Week System ---

class WelcomeWeek:
    """
    The Welcome Week onboarding experience.

    Per Dana's design (Section 3.1):
    - 3 progressive challenges over 7 days
    - Escalating bonus Stars: 15 → 20 → 40 (= 75 total)
    - Completion celebration + surprise bonus reward
    - Extends to Day 10 if not completed by Day 7
    """

    CHALLENGES = [
        {
            "title": "Welcome Back",
            "description": "Come back within 48 hours of your first visit",
            "target": 1,  # 1 return visit
            "bonus_stars": 15,
            "trigger": "second_visit_within_48h",
        },
        {
            "title": "Taste Explorer",
            "description": "Try a food item with your drink",
            "target": 1,  # 1 food item purchase
            "bonus_stars": 20,
            "trigger": "food_item_purchase",
        },
        {
            "title": "Three's the Charm",
            "description": "Make your third visit this week",
            "target": 1,  # 3rd visit total (cumulative check)
            "bonus_stars": 40,
            "trigger": "third_visit",
        },
    ]

    COMPLETION_BONUS_STARS = 0  # The 75 comes from the 3 challenges
    COMPLETION_SURPRISE = "Free size upgrade on your next visit"

    def __init__(self, member: Member, sign_up_date: date):
        self.member = member
        self.sign_up_date = sign_up_date
        self.end_date = sign_up_date + timedelta(days=7)
        self.extended_end_date = sign_up_date + timedelta(days=10)
        self.challenges_completed = 0
        self.total_visits = 0
        self.has_bought_food = False
        self.is_complete = False
        self.stars_earned = 0
        self.log: list[str] = []

    def record_visit(self, visit_date: date, items: list[str], visit_number: int) -> dict:
        """
        Record a visit during Welcome Week and check challenge completion.

        Returns a dict with challenge results.
        """
        result = {
            "visit_number": visit_number,
            "challenges_triggered": [],
            "bonus_stars": 0,
            "welcome_week_complete": False,
            "surprise_reward": None,
            "progress": f"{self.challenges_completed}/3",
        }

        # Check if Welcome Week is still active
        deadline = self.extended_end_date if self.challenges_completed > 0 else self.end_date
        if visit_date > deadline:
            result["expired"] = True
            return result

        self.total_visits = visit_number

        # Challenge 1: Return within 48 hours
        if (self.challenges_completed == 0 and
                visit_number >= 2 and
                (visit_date - self.sign_up_date).days <= 3):
            self.challenges_completed += 1
            self.stars_earned += 15
            result["challenges_triggered"].append({
                "name": "Welcome Back",
                "bonus_stars": 15,
                "message": "You came back! +15 bonus Stars 🎉",
            })
            result["bonus_stars"] += 15
            self.log.append(f"Day {(visit_date - self.sign_up_date).days}: "
                          f"Challenge 1 complete — Welcome Back (+15★)")

        # Challenge 2: Try a food item
        has_food = any(item.lower() in [
            "croissant", "muffin", "cookie", "sandwich", "salad",
            "cake", "brownie", "panini", "wrap", "scone", "pastry",
        ] for item in items)

        if (self.challenges_completed == 1 and has_food and not self.has_bought_food):
            self.has_bought_food = True
            self.challenges_completed += 1
            self.stars_earned += 20
            result["challenges_triggered"].append({
                "name": "Taste Explorer",
                "bonus_stars": 20,
                "message": "Great choice! +20 bonus Stars for trying a food item 🥐",
            })
            result["bonus_stars"] += 20
            self.log.append(f"Day {(visit_date - self.sign_up_date).days}: "
                          f"Challenge 2 complete — Taste Explorer (+20★)")

        # Challenge 3: Third visit
        if self.challenges_completed == 2 and visit_number >= 3:
            self.challenges_completed += 1
            self.stars_earned += 40
            result["challenges_triggered"].append({
                "name": "Three's the Charm",
                "bonus_stars": 40,
                "message": "Third visit — you're officially a regular! +40 bonus Stars 🏆",
            })
            result["bonus_stars"] += 40
            self.log.append(f"Day {(visit_date - self.sign_up_date).days}: "
                          f"Challenge 3 complete — Three's the Charm (+40★)")

        # All 3 complete = Welcome Week done
        if self.challenges_completed == 3 and not self.is_complete:
            self.is_complete = True
            self.member.welcome_week_complete = True
            result["welcome_week_complete"] = True
            result["surprise_reward"] = self.COMPLETION_SURPRISE
            self.log.append(f"Day {(visit_date - self.sign_up_date).days}: "
                          f"Welcome Week COMPLETE! Surprise: {self.COMPLETION_SURPRISE}")

        result["progress"] = f"{self.challenges_completed}/3"
        return result

    def get_status(self, today: date) -> dict:
        """Get current Welcome Week status for display."""
        days_remaining = max(0, (self.end_date - today).days)
        return {
            "is_active": not self.is_complete and today <= self.extended_end_date,
            "challenges_completed": self.challenges_completed,
            "total_challenges": 3,
            "days_remaining": days_remaining,
            "stars_earned": self.stars_earned,
            "next_challenge": (
                self.CHALLENGES[self.challenges_completed]["title"]
                if self.challenges_completed < 3 else "All complete!"
            ),
            "next_challenge_description": (
                self.CHALLENGES[self.challenges_completed]["description"]
                if self.challenges_completed < 3 else ""
            ),
        }


# --- Weekly Challenge System ---

class WeeklyChallengeSystem:
    """
    Rotating weekly challenges for ongoing engagement.

    Per Dana's design (Section 4.2, F5):
    - New challenge every Monday at 6am
    - One active challenge at a time
    - Difficulty scales with tier
    - Missed challenges roll over as "Last Chance" on Saturday
    """

    # Challenge templates with tier-scaled targets
    CHALLENGE_TEMPLATES = [
        {
            "type": ChallengeType.FREQUENCY,
            "title": "Regular Visitor",
            "description": "Visit {target} times this week",
            "targets": {TierName.EXPLORER: 3, TierName.REGULAR: 4, TierName.CONNOISSEUR: 5},
            "bonus_stars": {TierName.EXPLORER: 25, TierName.REGULAR: 35, TierName.CONNOISSEUR: 50},
        },
        {
            "type": ChallengeType.DISCOVERY,
            "title": "Taste Adventure",
            "description": "Try a drink you've never ordered before",
            "targets": {TierName.EXPLORER: 1, TierName.REGULAR: 1, TierName.CONNOISSEUR: 2},
            "bonus_stars": {TierName.EXPLORER: 20, TierName.REGULAR: 30, TierName.CONNOISSEUR: 45},
        },
        {
            "type": ChallengeType.TIME_BASED,
            "title": "Early Bird",
            "description": "Visit before 9am on {target} days",
            "targets": {TierName.EXPLORER: 2, TierName.REGULAR: 3, TierName.CONNOISSEUR: 4},
            "bonus_stars": {TierName.EXPLORER: 20, TierName.REGULAR: 30, TierName.CONNOISSEUR: 45},
        },
        {
            "type": ChallengeType.UPSELL,
            "title": "The Full Experience",
            "description": "Add a food item to your order",
            "targets": {TierName.EXPLORER: 1, TierName.REGULAR: 2, TierName.CONNOISSEUR: 3},
            "bonus_stars": {TierName.EXPLORER: 15, TierName.REGULAR: 25, TierName.CONNOISSEUR: 40},
        },
        {
            "type": ChallengeType.SOCIAL,
            "title": "Better Together",
            "description": "Visit with a friend who scans their app too",
            "targets": {TierName.EXPLORER: 1, TierName.REGULAR: 1, TierName.CONNOISSEUR: 2},
            "bonus_stars": {TierName.EXPLORER: 30, TierName.REGULAR: 40, TierName.CONNOISSEUR: 55},
        },
        {
            "type": ChallengeType.SEASONAL,
            "title": "Season's Best",
            "description": "Try the seasonal special",
            "targets": {TierName.EXPLORER: 1, TierName.REGULAR: 1, TierName.CONNOISSEUR: 1},
            "bonus_stars": {TierName.EXPLORER: 30, TierName.REGULAR: 40, TierName.CONNOISSEUR: 55},
        },
    ]

    def __init__(self):
        self.current_week = 0

    def get_weekly_challenge(self, member: Member, week_number: int) -> dict:
        """
        Get the challenge for a specific week, scaled to the member's tier.

        Challenges rotate through templates based on week number.
        """
        template_index = week_number % len(self.CHALLENGE_TEMPLATES)
        template = self.CHALLENGE_TEMPLATES[template_index]
        tier = member.tier

        target = template["targets"][tier]
        bonus = template["bonus_stars"][tier]
        desc = template["description"].format(target=target)

        return {
            "week": week_number,
            "type": template["type"].value,
            "title": template["title"],
            "description": desc,
            "target": target,
            "bonus_stars": bonus,
            "tier": tier.value,
            "progress": 0,
            "completed": False,
        }

    def check_progress(self, challenge: dict, action_count: int) -> dict:
        """Update challenge progress and check for completion."""
        challenge["progress"] = min(action_count, challenge["target"])
        if challenge["progress"] >= challenge["target"] and not challenge["completed"]:
            challenge["completed"] = True
        return challenge


# --- Engagement Score Calculator ---

def calculate_engagement_score(member: Member, days_active: int = 30) -> dict:
    """
    Calculate an engagement health score for a member.

    Score from 0–100 based on:
    - Visit frequency (40% weight)
    - Streak length (20%)
    - Challenge participation (20%)
    - Tier status (10%)
    - Recency (10%)
    """
    scores = {}

    # Visit frequency (40%) — based on visits per week
    visits_per_week = (member.current_streak / max(1, days_active)) * 7
    scores["frequency"] = min(40, visits_per_week * 10)

    # Streak (20%)
    scores["streak"] = min(20, member.current_streak * 2)

    # Challenge participation (20%) — simplified: based on welcome week
    scores["challenges"] = 20 if member.welcome_week_complete else 5

    # Tier (10%)
    tier_scores = {TierName.EXPLORER: 3, TierName.REGULAR: 7, TierName.CONNOISSEUR: 10}
    scores["tier"] = tier_scores[member.tier]

    # Recency (10%)
    if member.last_visit_date:
        days_since = (date.today() - member.last_visit_date).days
        scores["recency"] = max(0, 10 - days_since)
    else:
        scores["recency"] = 0

    total = sum(scores.values())
    total = min(100, round(total))

    risk_level = "low" if total >= 60 else "medium" if total >= 30 else "high"

    return {
        "total_score": total,
        "breakdown": scores,
        "risk_level": risk_level,
        "recommendation": _engagement_recommendation(risk_level, member),
    }


def _engagement_recommendation(risk: str, member: Member) -> str:
    """Generate a recommendation based on engagement risk level."""
    if risk == "low":
        return "Member is highly engaged. Consider tier upgrade recognition."
    elif risk == "medium":
        if not member.welcome_week_complete:
            return "Welcome Week incomplete. Trigger reminder with bonus offer."
        return "Engagement declining. Deploy personalised challenge or offer."
    else:
        return "High churn risk. Deploy anti-churn trigger with escalated offer."


# --- Demo ---

if __name__ == "__main__":
    print("=" * 60)
    print("  NorthStar Rewards — Challenge System Demo")
    print("=" * 60)

    # Create a new member
    member = Member(
        id=1, name="Jordan Lee", email="jordan@example.com",
        phone="07700900002", birthday=None,
        sign_up_date=date(2026, 2, 3),
    )

    # --- Welcome Week Demo ---
    print("\n--- Welcome Week Simulation ---\n")

    ww = WelcomeWeek(member, sign_up_date=date(2026, 2, 3))

    # Day 0: Sign up (no visit yet — they get their free drink)
    print("Day 0 (Feb 3): Signed up and redeemed free drink")
    status = ww.get_status(date(2026, 2, 3))
    print(f"  Welcome Week: {status['challenges_completed']}/{status['total_challenges']}")
    print(f"  Next: {status['next_challenge']} — {status['next_challenge_description']}")

    # Day 1: Return visit with just a drink
    print("\nDay 1 (Feb 4): Return visit — Latte only")
    result = ww.record_visit(date(2026, 2, 4), ["Latte"], visit_number=2)
    for c in result["challenges_triggered"]:
        print(f"  CHALLENGE COMPLETE: {c['name']} — {c['message']}")
    print(f"  Progress: {result['progress']}")

    # Day 3: Visit with food item
    print("\nDay 3 (Feb 6): Visit with food — Latte + Croissant")
    result = ww.record_visit(date(2026, 2, 6), ["Latte", "Croissant"], visit_number=3)
    for c in result["challenges_triggered"]:
        print(f"  CHALLENGE COMPLETE: {c['name']} — {c['message']}")
    if result["welcome_week_complete"]:
        print(f"  🎉 WELCOME WEEK COMPLETE!")
        print(f"  Surprise reward: {result['surprise_reward']}")
    print(f"  Progress: {result['progress']}")

    # Summary
    print(f"\n  Total bonus Stars earned in Welcome Week: {ww.stars_earned}")
    print(f"\n  Log:")
    for entry in ww.log:
        print(f"    {entry}")

    # --- Weekly Challenge Demo ---
    print("\n--- Weekly Challenge Demo ---\n")

    wcs = WeeklyChallengeSystem()

    # Show challenges for weeks 0–5 for an Explorer
    print(f"Member tier: {member.tier.value}\n")
    for week in range(6):
        challenge = wcs.get_weekly_challenge(member, week)
        print(f"  Week {week + 1}: {challenge['title']}")
        print(f"    {challenge['description']}")
        print(f"    Target: {challenge['target']} | Reward: +{challenge['bonus_stars']} Stars")
        print()

    # Simulate completing a challenge
    print("Simulating Week 1 challenge progress:")
    challenge = wcs.get_weekly_challenge(member, 0)
    for visits in range(1, challenge["target"] + 1):
        challenge = wcs.check_progress(challenge, visits)
        status = "COMPLETE! ✅" if challenge["completed"] else f"{challenge['progress']}/{challenge['target']}"
        print(f"  Visit {visits}: {status}")

    # --- Engagement Score Demo ---
    print("\n--- Engagement Score ---\n")

    # Simulate an engaged member
    member.current_streak = 5
    member.welcome_week_complete = True
    member.last_visit_date = date(2026, 2, 9)
    member.tier = TierName.REGULAR

    score = calculate_engagement_score(member)
    print(f"  Overall Score: {score['total_score']}/100")
    print(f"  Risk Level: {score['risk_level']}")
    print(f"  Breakdown:")
    for component, value in score["breakdown"].items():
        print(f"    {component}: {value}")
    print(f"  Recommendation: {score['recommendation']}")

    # Simulate a disengaged member
    print("\n  --- Disengaged member comparison ---")
    member2 = Member(
        id=2, name="Ghost User", email="ghost@example.com",
        phone="07700900003", birthday=None,
        sign_up_date=date(2025, 10, 1),
        current_streak=0, last_visit_date=date(2025, 11, 15),
    )
    score2 = calculate_engagement_score(member2)
    print(f"  Overall Score: {score2['total_score']}/100")
    print(f"  Risk Level: {score2['risk_level']}")
    print(f"  Recommendation: {score2['recommendation']}")

    print(f"\n{'=' * 60}")
    print("  Challenge system demo complete.")
    print(f"{'=' * 60}")
