"""
NorthStar Rewards — Loyalty Engine
Agent 03: Max the Maker | Team AWESOME

Core loyalty programme logic: points calculation, tier progression,
reward redemption, and streak management.

Implements Dana's Solution Design (Sections 2, 3, 5).
"""

from datetime import date, datetime, timedelta
from typing import Optional
from data_models import (
    Member, Transaction, Redemption, Streak, Notification,
    TierName, TIERS, Reward, REWARDS_CATALOGUE,
    NotificationType, RewardCategory,
)


class LoyaltyEngine:
    """
    Core engine for the NorthStar Rewards programme.

    Handles:
    - Star earning (base + bonus)
    - Tier evaluation and progression
    - Reward redemption
    - Streak tracking
    - Anti-churn trigger detection
    """

    def __init__(self):
        self.rewards = {r.id: r for r in REWARDS_CATALOGUE}

    # --- Star Earning ---

    def earn_stars(self, member: Member, amount_spent: float) -> int:
        """
        Calculate and award Stars for a purchase.

        Per Dana's design (Section 2.2):
        - Explorer: 4 Stars/£1
        - Regular:  5 Stars/£1
        - Connoisseur: 6 Stars/£1

        Stars are calculated on whole pounds (floor).
        """
        rate = member.stars_per_pound
        stars = int(amount_spent * rate)

        member.total_stars += stars
        member.available_stars += stars
        member.quarterly_stars += stars

        return stars

    def award_bonus_stars(self, member: Member, bonus: int, reason: str = "") -> None:
        """Award bonus Stars from challenges, promotions, or surprises."""
        member.total_stars += bonus
        member.available_stars += bonus
        member.quarterly_stars += bonus

    # --- Tier System ---

    def evaluate_tier(self, member: Member) -> Optional[TierName]:
        """
        Evaluate and update member's tier based on quarterly Stars.

        Per Dana's design (Section 2.3):
        - Explorer:     0+ Stars/quarter
        - Regular:      150+ Stars/quarter (~£37.50 / ~9 visits)
        - Connoisseur:  400+ Stars/quarter (~£100 / ~24 visits)

        Returns the new tier if changed, None otherwise.
        """
        old_tier = member.tier
        stars = member.quarterly_stars

        if stars >= TIERS[TierName.CONNOISSEUR].min_stars_per_quarter:
            member.tier = TierName.CONNOISSEUR
        elif stars >= TIERS[TierName.REGULAR].min_stars_per_quarter:
            member.tier = TierName.REGULAR
        else:
            member.tier = TierName.EXPLORER

        if member.tier != old_tier:
            # Grant streak saver for Regular+
            if member.tier in (TierName.REGULAR, TierName.CONNOISSEUR):
                member.streak_saver_available = True
            return member.tier

        return None

    def get_tier_progress(self, member: Member) -> dict:
        """
        Calculate progress toward the next tier.

        Returns a dict with current tier, next tier, stars needed, and progress %.
        Uses the endowed progress effect (Dana's Section 5.1).
        """
        current = member.tier
        stars = member.quarterly_stars

        if current == TierName.CONNOISSEUR:
            return {
                "current_tier": current.value,
                "next_tier": None,
                "stars_earned": stars,
                "stars_needed": 0,
                "progress_pct": 100.0,
                "message": "You're at the top! Enjoy your Connoisseur perks.",
            }

        if current == TierName.REGULAR:
            target = TIERS[TierName.CONNOISSEUR].min_stars_per_quarter
            next_tier = TierName.CONNOISSEUR
        else:
            target = TIERS[TierName.REGULAR].min_stars_per_quarter
            next_tier = TierName.REGULAR

        remaining = max(0, target - stars)
        progress = min(100.0, (stars / target) * 100)

        return {
            "current_tier": current.value,
            "next_tier": next_tier.value,
            "stars_earned": stars,
            "stars_needed": remaining,
            "progress_pct": round(progress, 1),
            "message": f"{remaining} Stars to {next_tier.value} — you're {progress:.0f}% there!",
        }

    # --- Reward Redemption ---

    def get_available_rewards(self, member: Member) -> list[dict]:
        """
        Get rewards the member can currently afford, plus upcoming ones.

        Per Dana's design (Section 4.2, F3): show "Available Now" and "Keep Going".
        """
        available = []
        upcoming = []

        for reward in REWARDS_CATALOGUE:
            if not reward.is_active:
                continue

            info = {
                "id": reward.id,
                "name": reward.name,
                "stars_cost": reward.stars_cost,
                "category": reward.category.value,
                "description": reward.description,
            }

            if member.available_stars >= reward.stars_cost:
                info["status"] = "AVAILABLE"
                info["stars_remaining"] = 0
                available.append(info)
            else:
                info["status"] = "LOCKED"
                info["stars_remaining"] = reward.stars_cost - member.available_stars
                upcoming.append(info)

        return {"available": available, "upcoming": upcoming}

    def redeem_reward(self, member: Member, reward_id: int, store_id: int) -> Optional[Redemption]:
        """
        Redeem a reward for a member.

        Returns a Redemption object if successful, None if insufficient Stars.
        """
        reward = self.rewards.get(reward_id)
        if reward is None or not reward.is_active:
            return None

        if member.available_stars < reward.stars_cost:
            return None

        member.available_stars -= reward.stars_cost

        redemption = Redemption(
            id=0,  # Would be auto-generated by DB
            member_id=member.id,
            reward_id=reward_id,
            store_id=store_id,
            stars_spent=reward.stars_cost,
        )

        return redemption

    # --- Streak Tracking ---

    def update_streak(self, member: Member, visit_date: date) -> dict:
        """
        Update visit streak based on a new visit.

        Per Dana's design (Section 4.2, F6):
        - Consecutive-day visits build the streak
        - Missing a day resets (unless Streak Saver used)
        - Milestones: 3d=10★, 7d=30★, 14d=75★, 30d=150★

        Returns dict with streak info and any milestone bonus.
        """
        result = {
            "previous_streak": member.current_streak,
            "new_streak": 0,
            "milestone_reached": None,
            "bonus_stars": 0,
            "streak_saved": False,
        }

        if member.last_visit_date is None:
            # First ever visit
            member.current_streak = 1
        elif visit_date == member.last_visit_date:
            # Same day — no streak change
            result["new_streak"] = member.current_streak
            return result
        elif (visit_date - member.last_visit_date).days == 1:
            # Consecutive day — streak continues!
            member.current_streak += 1
        elif (visit_date - member.last_visit_date).days == 2 and member.streak_saver_available:
            # Missed one day but has Streak Saver (Regular+ perk)
            member.current_streak += 1
            member.streak_saver_available = False
            result["streak_saved"] = True
        else:
            # Streak broken
            member.current_streak = 1

        member.last_visit_date = visit_date

        # Update longest streak
        if member.current_streak > member.longest_streak:
            member.longest_streak = member.current_streak

        # Check milestones
        milestone_bonuses = {3: 10, 7: 30, 14: 75, 30: 150}
        bonus = milestone_bonuses.get(member.current_streak, 0)
        if bonus > 0:
            self.award_bonus_stars(member, bonus, f"{member.current_streak}-day streak")
            result["milestone_reached"] = member.current_streak
            result["bonus_stars"] = bonus

        result["new_streak"] = member.current_streak
        return result

    # --- Anti-Churn Detection ---

    def check_anti_churn_triggers(self, member: Member, today: date) -> list[dict]:
        """
        Detect anti-churn triggers per Dana's design (Section 5.2).

        Returns a list of triggered actions.
        """
        triggers = []
        days_inactive = member.days_since_last_visit(today)

        if days_inactive is None:
            return triggers

        # Streak break: 2 days inactive with active streak
        if days_inactive == 2 and member.current_streak >= 3:
            triggers.append({
                "trigger": "streak_break",
                "days_inactive": days_inactive,
                "action": "push_notification",
                "message": "Your streak isn't lost yet! Visit today to save it",
                "urgency": "high",
            })

        # Visit frequency declining (simplified: 7 days without visit)
        if days_inactive == 7:
            triggers.append({
                "trigger": "7_day_inactive",
                "days_inactive": days_inactive,
                "action": "email",
                "message": f"We saved your favourite spot — double Stars on your usual this week",
                "urgency": "medium",
            })

        # 14-day inactivity
        if days_inactive == 14:
            triggers.append({
                "trigger": "14_day_inactive",
                "days_inactive": days_inactive,
                "action": "push_and_email",
                "message": "We've got a free baked good with your name on it — visit this week!",
                "urgency": "high",
            })

        # 30-day inactivity — entering churn zone
        if days_inactive == 30:
            triggers.append({
                "trigger": "churn_zone",
                "days_inactive": days_inactive,
                "action": "final_re_engagement",
                "message": "Here's 30 Stars on us — don't let them expire!",
                "urgency": "critical",
            })

        return triggers

    # --- Birthday Rewards ---

    def check_birthday(self, member: Member, today: date) -> Optional[dict]:
        """
        Check if today is the member's birthday.

        Per Dana's design (Section 4.2, F8):
        - Free drink (any size, any type)
        - Double Stars for birthday week
        - Personalised notification
        """
        if member.birthday is None:
            return None

        if member.birthday.month == today.month and member.birthday.day == today.day:
            return {
                "is_birthday": True,
                "rewards": ["Free drink (any size, any type)", "Double Stars all week"],
                "message": f"Happy Birthday {member.name}! 🎂 Your free drink is waiting!",
                "double_stars_until": today + timedelta(days=7),
            }

        return None

    # --- Process a Full Transaction ---

    def process_purchase(
        self,
        member: Member,
        amount: float,
        store_id: int,
        items: list[str],
        visit_date: date,
        is_birthday_week: bool = False,
    ) -> dict:
        """
        Process a complete purchase: earn Stars, update streak, check tier.

        This is the main entry point for a transaction.
        Returns a comprehensive result dict.
        """
        # Earn Stars
        stars = self.earn_stars(member, amount)

        # Birthday week: double Stars
        if is_birthday_week:
            self.award_bonus_stars(member, stars, "Birthday week double Stars")
            stars *= 2

        # Update streak
        streak_result = self.update_streak(member, visit_date)

        # Check tier
        tier_change = self.evaluate_tier(member)

        # Check available rewards
        rewards = self.get_available_rewards(member)
        newly_available = [r for r in rewards["available"]
                         if r["stars_cost"] <= member.available_stars
                         and r["stars_cost"] > (member.available_stars - stars)]

        # Build result
        result = {
            "stars_earned": stars,
            "total_stars": member.total_stars,
            "available_stars": member.available_stars,
            "tier": member.tier.value,
            "tier_changed": tier_change.value if tier_change else None,
            "streak": streak_result,
            "newly_available_rewards": [r["name"] for r in newly_available],
            "tier_progress": self.get_tier_progress(member),
        }

        return result


# --- Home Screen Builder ---

def build_home_screen(engine: LoyaltyEngine, member: Member, today: date) -> dict:
    """
    Build the data for the NorthStar Home Screen.

    Per Dana's design (Section 4.2, F1): personalised hub with
    Stars, streak, challenge, and recommendations.
    """
    rewards = engine.get_available_rewards(member)
    tier_progress = engine.get_tier_progress(member)

    # Find next reward
    next_reward = None
    if rewards["upcoming"]:
        next_reward = min(rewards["upcoming"], key=lambda r: r["stars_remaining"])

    home = {
        "greeting": f"Hi {member.name.split()[0]}!",
        "tier": member.tier.value,
        "stars": {
            "available": member.available_stars,
            "total": member.total_stars,
            "next_reward": next_reward["name"] if next_reward else "All rewards unlocked!",
            "stars_to_next": next_reward["stars_remaining"] if next_reward else 0,
        },
        "streak": {
            "current": member.current_streak,
            "message": (
                f"Visit tomorrow to keep your {member.current_streak}-day streak going!"
                if member.current_streak > 0
                else "Start a streak with your next visit!"
            ),
        },
        "tier_progress": tier_progress,
        "rewards_available_count": len(rewards["available"]),
    }

    # Birthday check
    birthday = engine.check_birthday(member, today)
    if birthday:
        home["birthday"] = birthday

    return home


# --- Demo ---

if __name__ == "__main__":
    print("=" * 60)
    print("  NorthStar Rewards — Loyalty Engine Demo")
    print("=" * 60)

    engine = LoyaltyEngine()

    # Create a sample member
    member = Member(
        id=1, name="Alex Thompson", email="alex@example.com",
        phone="07700900001", birthday=date(1990, 2, 10),
        sign_up_date=date(2026, 2, 1),
    )

    print(f"\nNew member: {member.name}")
    print(f"  Tier: {member.tier.value}")
    print(f"  Stars: {member.available_stars}")

    # Simulate a week of visits
    print("\n--- Simulating Welcome Week ---\n")
    visit_dates = [
        date(2026, 2, 1),   # Day 1: Sign-up + first purchase
        date(2026, 2, 2),   # Day 2: Return visit (Challenge 1)
        date(2026, 2, 3),   # Day 3: Third visit
        date(2026, 2, 5),   # Day 5: Skipped a day
        date(2026, 2, 6),   # Day 6: Back again
        date(2026, 2, 7),   # Day 7: End of Welcome Week
    ]

    for i, visit_date in enumerate(visit_dates, 1):
        is_bday = (visit_date.month == member.birthday.month and
                   visit_date.day == member.birthday.day)
        result = engine.process_purchase(
            member=member,
            amount=5.80,   # Average basket size from research
            store_id=1,
            items=["Oat Milk Latte", "Croissant"],
            visit_date=visit_date,
            is_birthday_week=is_bday,
        )

        print(f"Visit {i} ({visit_date}):")
        print(f"  Stars earned: +{result['stars_earned']}")
        print(f"  Available Stars: {result['available_stars']}")
        print(f"  Streak: {result['streak']['new_streak']} days", end="")
        if result['streak']['bonus_stars'] > 0:
            print(f" — MILESTONE! +{result['streak']['bonus_stars']} bonus Stars!", end="")
        if result['streak']['streak_saved']:
            print(" (Streak Saver used!)", end="")
        print()
        if result['tier_changed']:
            print(f"  TIER UP: {result['tier_changed']}!")
        if result['newly_available_rewards']:
            print(f"  NEW REWARDS UNLOCKED: {', '.join(result['newly_available_rewards'])}")
        print()

    # Show home screen
    print("--- Home Screen ---\n")
    home = build_home_screen(engine, member, date(2026, 2, 10))
    for key, value in home.items():
        if isinstance(value, dict):
            print(f"  {key}:")
            for k, v in value.items():
                print(f"    {k}: {v}")
        else:
            print(f"  {key}: {value}")

    # Show tier progress
    print(f"\n--- Tier Progress ---")
    progress = engine.get_tier_progress(member)
    print(f"  {progress['message']}")

    # Show available rewards
    print(f"\n--- Rewards ---")
    rewards = engine.get_available_rewards(member)
    print(f"  Available ({len(rewards['available'])}):")
    for r in rewards['available']:
        print(f"    [{r['stars_cost']}★] {r['name']}")
    print(f"  Upcoming ({len(rewards['upcoming'])}):")
    for r in rewards['upcoming']:
        print(f"    [{r['stars_cost']}★] {r['name']} — {r['stars_remaining']} more Stars needed")

    # Redeem a reward
    print(f"\n--- Redemption ---")
    if rewards['available']:
        r = rewards['available'][0]
        redemption = engine.redeem_reward(member, r['id'], store_id=1)
        if redemption:
            print(f"  Redeemed: {r['name']} for {r['stars_cost']} Stars")
            print(f"  Remaining Stars: {member.available_stars}")

    # Check anti-churn triggers
    print(f"\n--- Anti-Churn Check (simulating 8 days later) ---")
    triggers = engine.check_anti_churn_triggers(member, date(2026, 2, 15))
    if triggers:
        for t in triggers:
            print(f"  TRIGGER: {t['trigger']} — {t['message']}")
    else:
        print("  No triggers — member is active")

    # Birthday check
    print(f"\n--- Birthday Check ---")
    bday = engine.check_birthday(member, date(2026, 2, 10))
    if bday:
        print(f"  {bday['message']}")
        print(f"  Rewards: {', '.join(bday['rewards'])}")
    else:
        print("  Not their birthday today")

    print(f"\n{'=' * 60}")
    print("  Engine demo complete.")
    print(f"{'=' * 60}")
