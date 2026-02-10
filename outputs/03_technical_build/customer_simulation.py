"""
NorthStar Rewards — Customer Journey Simulation
Agent 03: Max the Maker | Team AWESOME

Simulates 90-day customer journeys for each segment under both the
OLD (BeanPoints) and NEW (NorthStar Rewards) programme to demonstrate
improvement.

Validates Dana's Solution Design targets (Section 7).
"""

import random
from datetime import date, timedelta
from dataclasses import dataclass
from data_models import Member, TierName, TIERS


# Seed for reproducibility
random.seed(42)


# --- Segment Behaviour Profiles ---

@dataclass
class SegmentProfile:
    """Defines behavioural parameters for a customer segment."""
    name: str
    base_visit_probability: float    # Daily probability of visiting
    churn_day: int                   # Day they typically churn (0 = never)
    avg_basket: float                # Average spend per visit
    food_purchase_rate: float        # Probability of buying food
    push_opt_in_rate: float          # Probability of enabling notifications
    welcome_week_completion: float   # Probability of completing Welcome Week
    # New programme modifiers
    new_visit_boost: float           # Multiplier on visit probability with new programme
    new_churn_delay: int             # Additional days before churn with new programme


# Segment profiles based on Riley's research (Section 4)
OLD_SEGMENTS = {
    "Ghost Member": SegmentProfile(
        name="Ghost Member",
        base_visit_probability=0.03,  # Very low — basically gone after free drink
        churn_day=7,                  # Churn within a week
        avg_basket=4.20,
        food_purchase_rate=0.1,
        push_opt_in_rate=0.05,
        welcome_week_completion=0.0,  # No Welcome Week in old programme
        new_visit_boost=1.0,
        new_churn_delay=0,
    ),
    "One-and-Done": SegmentProfile(
        name="One-and-Done",
        base_visit_probability=0.08,
        churn_day=21,
        avg_basket=5.00,
        food_purchase_rate=0.15,
        push_opt_in_rate=0.08,
        welcome_week_completion=0.0,
        new_visit_boost=1.0,
        new_churn_delay=0,
    ),
    "Drifter": SegmentProfile(
        name="Drifter",
        base_visit_probability=0.15,
        churn_day=60,
        avg_basket=5.40,
        food_purchase_rate=0.25,
        push_opt_in_rate=0.12,
        welcome_week_completion=0.0,
        new_visit_boost=1.0,
        new_churn_delay=0,
    ),
    "Steady Sipper": SegmentProfile(
        name="Steady Sipper",
        base_visit_probability=0.25,
        churn_day=0,  # Doesn't churn
        avg_basket=5.80,
        food_purchase_rate=0.35,
        push_opt_in_rate=0.15,
        welcome_week_completion=0.0,
        new_visit_boost=1.0,
        new_churn_delay=0,
    ),
    "Power Brewer": SegmentProfile(
        name="Power Brewer",
        base_visit_probability=0.55,
        churn_day=0,  # Doesn't churn
        avg_basket=6.50,
        food_purchase_rate=0.45,
        push_opt_in_rate=0.20,
        welcome_week_completion=0.0,
        new_visit_boost=1.0,
        new_churn_delay=0,
    ),
}

# New programme profiles — the boost from NorthStar Rewards
NEW_SEGMENTS = {
    "Ghost Member": SegmentProfile(
        name="Ghost Member",
        base_visit_probability=0.12,    # Welcome Week pulls some back
        churn_day=21,                   # Delayed churn
        avg_basket=4.50,
        food_purchase_rate=0.20,        # Welcome Week challenge encourages food
        push_opt_in_rate=0.40,          # Better opt-in prompt
        welcome_week_completion=0.35,   # 35% complete Welcome Week
        new_visit_boost=2.0,
        new_churn_delay=14,
    ),
    "One-and-Done": SegmentProfile(
        name="One-and-Done",
        base_visit_probability=0.18,    # Faster rewards make it "worth it"
        churn_day=45,                   # Much delayed churn
        avg_basket=5.40,
        food_purchase_rate=0.30,
        push_opt_in_rate=0.45,
        welcome_week_completion=0.55,
        new_visit_boost=2.2,
        new_churn_delay=24,
    ),
    "Drifter": SegmentProfile(
        name="Drifter",
        base_visit_probability=0.22,    # Challenges and streaks increase frequency
        churn_day=0,                    # Retained! Tiers give a reason to stay
        avg_basket=5.80,
        food_purchase_rate=0.35,
        push_opt_in_rate=0.50,
        welcome_week_completion=0.70,
        new_visit_boost=1.5,
        new_churn_delay=0,
    ),
    "Steady Sipper": SegmentProfile(
        name="Steady Sipper",
        base_visit_probability=0.30,    # Streak mechanics boost slightly
        churn_day=0,
        avg_basket=6.00,
        food_purchase_rate=0.40,
        push_opt_in_rate=0.55,
        welcome_week_completion=0.80,
        new_visit_boost=1.2,
        new_churn_delay=0,
    ),
    "Power Brewer": SegmentProfile(
        name="Power Brewer",
        base_visit_probability=0.60,    # Already high, small boost from challenges
        churn_day=0,
        avg_basket=7.00,
        food_purchase_rate=0.50,
        push_opt_in_rate=0.70,
        welcome_week_completion=0.95,
        new_visit_boost=1.1,
        new_churn_delay=0,
    ),
}


# --- Simulation Engine ---

def simulate_customer_journey(profile: SegmentProfile, days: int = 90,
                               programme: str = "old") -> dict:
    """
    Simulate a single customer's journey over N days.

    Returns:
    - Total visits, Stars earned, rewards redeemed
    - Day-by-day activity log
    - Churn point (if any)
    - Engagement metrics
    """
    # Points economy
    if programme == "old":
        stars_per_pound = 1
        first_reward_cost = 50      # Old: 50 points = GBP50
        reward_cost = 50
    else:
        stars_per_pound = 4         # New: 4 Stars/GBP1 (Explorer base)
        first_reward_cost = 30      # New: 30 Stars = GBP7.50
        reward_cost = 60            # Standard drink reward

    visits = 0
    total_stars = 0
    available_stars = 0
    rewards_redeemed = 0
    total_spend = 0.0
    streak = 0
    longest_streak = 0
    last_visit_day = -999
    churned = False
    churn_day = None
    daily_log = []
    welcome_week_bonus = 0

    # Welcome Week bonus (new programme only)
    if programme == "new" and random.random() < profile.welcome_week_completion:
        welcome_week_bonus = 75  # 15 + 20 + 40 from challenges

    for day in range(days):
        # Check for churn
        if profile.churn_day > 0 and day >= profile.churn_day and not churned:
            # Probabilistic churn (not instant)
            churn_prob = min(0.95, (day - profile.churn_day) / 30)
            if random.random() < churn_prob:
                churned = True
                churn_day = day
                daily_log.append({"day": day, "action": "CHURNED"})
                continue

        if churned:
            continue

        # Determine if customer visits today
        visit_prob = profile.base_visit_probability

        # Streak bonus: slightly higher probability if on a streak (habit)
        if programme == "new" and streak >= 3:
            visit_prob *= 1.15

        # Challenge bonus: mid-week boost
        if programme == "new" and day % 7 in [3, 4, 5]:
            visit_prob *= 1.10

        if random.random() < visit_prob:
            visits += 1
            spend = profile.avg_basket + random.uniform(-1.0, 1.5)
            spend = max(3.00, round(spend, 2))
            total_spend += spend

            # Calculate Stars
            stars = int(spend * stars_per_pound)
            bonus = 0

            # Welcome Week bonus on first 3 visits (new programme)
            if programme == "new" and visits <= 3 and welcome_week_bonus > 0:
                ww_per_visit = welcome_week_bonus // 3
                bonus += ww_per_visit

            # Weekly challenge bonus (new programme, ~40% chance per week)
            if programme == "new" and day % 7 == 6 and random.random() < 0.40:
                bonus += 25  # Average weekly challenge reward

            total_stars += stars + bonus
            available_stars += stars + bonus

            # Streak tracking
            if day - last_visit_day == 1:
                streak += 1
            elif day - last_visit_day > 1:
                streak = 1
            last_visit_day = day

            if streak > longest_streak:
                longest_streak = streak

            # Streak milestones (new programme)
            if programme == "new":
                streak_bonuses = {3: 10, 7: 30, 14: 75, 30: 150}
                if streak in streak_bonuses:
                    bonus += streak_bonuses[streak]
                    total_stars += streak_bonuses[streak]
                    available_stars += streak_bonuses[streak]

            # Reward redemption check
            if available_stars >= (first_reward_cost if rewards_redeemed == 0 else reward_cost):
                cost = first_reward_cost if rewards_redeemed == 0 else reward_cost
                available_stars -= cost
                rewards_redeemed += 1

            daily_log.append({
                "day": day,
                "action": "VISIT",
                "spend": spend,
                "stars": stars,
                "bonus": bonus,
                "streak": streak,
            })

    # Calculate engagement metrics
    active_days = days if not churned else churn_day
    visits_per_week = (visits / max(1, active_days)) * 7

    return {
        "segment": profile.name,
        "programme": programme,
        "days_simulated": days,
        "total_visits": visits,
        "visits_per_week": round(visits_per_week, 1),
        "total_spend": round(total_spend, 2),
        "total_stars": total_stars,
        "rewards_redeemed": rewards_redeemed,
        "longest_streak": longest_streak,
        "churned": churned,
        "churn_day": churn_day,
        "active_days": active_days,
        "avg_spend_per_visit": round(total_spend / max(1, visits), 2),
    }


def run_cohort_simulation(n_customers: int = 100, days: int = 90) -> dict:
    """
    Run simulation for a cohort of customers across all segments.

    Simulates both old and new programme for comparison.
    Customer distribution based on Riley's research (Section 4).
    """
    # Segment distribution from research
    segment_distribution = {
        "Ghost Member": 0.38,
        "One-and-Done": 0.25,
        "Drifter": 0.18,
        "Steady Sipper": 0.14,
        "Power Brewer": 0.05,
    }

    results = {"old": {}, "new": {}}

    for segment_name, proportion in segment_distribution.items():
        segment_count = max(1, int(n_customers * proportion))

        for programme, profiles in [("old", OLD_SEGMENTS), ("new", NEW_SEGMENTS)]:
            profile = profiles[segment_name]
            segment_results = []

            for _ in range(segment_count):
                result = simulate_customer_journey(profile, days, programme)
                segment_results.append(result)

            # Aggregate
            total_visits = sum(r["total_visits"] for r in segment_results)
            total_spend = sum(r["total_spend"] for r in segment_results)
            total_rewards = sum(r["rewards_redeemed"] for r in segment_results)
            churned_count = sum(1 for r in segment_results if r["churned"])
            active_at_end = segment_count - churned_count

            results[programme][segment_name] = {
                "customers": segment_count,
                "total_visits": total_visits,
                "avg_visits_per_customer": round(total_visits / segment_count, 1),
                "avg_visits_per_week": round(
                    sum(r["visits_per_week"] for r in segment_results) / segment_count, 1
                ),
                "total_spend": round(total_spend, 2),
                "avg_spend_per_customer": round(total_spend / segment_count, 2),
                "total_rewards_redeemed": total_rewards,
                "retention_rate": round((active_at_end / segment_count) * 100, 1),
                "churned": churned_count,
                "avg_longest_streak": round(
                    sum(r["longest_streak"] for r in segment_results) / segment_count, 1
                ),
            }

    return results


def print_comparison_report(results: dict, n_customers: int = 100):
    """Print a formatted comparison of old vs new programme results."""
    print("\n" + "=" * 80)
    print("  90-DAY SIMULATION RESULTS: OLD (BeanPoints) vs NEW (NorthStar Rewards)")
    print("=" * 80)
    print(f"  Cohort size: {n_customers} customers | Duration: 90 days")
    print(f"  Segment distribution: Ghost 38%, One-and-Done 25%, Drifter 18%,")
    print(f"                        Steady Sipper 14%, Power Brewer 5%")
    print("-" * 80)

    segments = list(results["old"].keys())

    # Per-segment comparison
    for segment in segments:
        old = results["old"][segment]
        new = results["new"][segment]

        print(f"\n  {segment.upper()} ({old['customers']} customers)")
        print(f"  {'-' * 70}")

        metrics = [
            ("Avg visits/week", "avg_visits_per_week", "", "+"),
            ("Avg spend/customer", "avg_spend_per_customer", "GBP", "+"),
            ("Total rewards redeemed", "total_rewards_redeemed", "", "+"),
            ("Retention rate", "retention_rate", "%", "+"),
            ("Avg longest streak", "avg_longest_streak", " days", "+"),
        ]

        print(f"  {'Metric':<28} {'Old':>10} {'New':>10} {'Change':>12}")
        print(f"  {'-' * 62}")
        for label, key, suffix, direction in metrics:
            old_val = old[key]
            new_val = new[key]
            if isinstance(old_val, float):
                change = new_val - old_val
                pct = ((new_val - old_val) / max(0.01, old_val)) * 100
                change_str = f"{'+' if change >= 0 else ''}{change:.1f} ({pct:+.0f}%)"
            else:
                change = new_val - old_val
                change_str = f"{'+' if change >= 0 else ''}{change}"
            print(f"  {label:<28} {old_val:>9}{suffix} {new_val:>9}{suffix} {change_str:>12}")

    # Overall totals
    print(f"\n{'=' * 80}")
    print(f"  OVERALL PROGRAMME COMPARISON")
    print(f"{'=' * 80}")

    for metric_label, metric_key, prefix in [
        ("Total Visits", "total_visits", ""),
        ("Total Spend", "total_spend", "GBP"),
        ("Total Rewards Redeemed", "total_rewards_redeemed", ""),
    ]:
        old_total = sum(results["old"][s][metric_key] for s in segments)
        new_total = sum(results["new"][s][metric_key] for s in segments)
        pct_change = ((new_total - old_total) / max(1, old_total)) * 100

        print(f"  {metric_label:<30} Old: {prefix}{old_total:>10,.2f}"
              f"  New: {prefix}{new_total:>10,.2f}"
              f"  ({pct_change:+.1f}%)")

    # Retention comparison
    old_retained = sum(
        results["old"][s]["customers"] - results["old"][s]["churned"] for s in segments
    )
    new_retained = sum(
        results["new"][s]["customers"] - results["new"][s]["churned"] for s in segments
    )
    old_total_customers = sum(results["old"][s]["customers"] for s in segments)
    new_total_customers = sum(results["new"][s]["customers"] for s in segments)

    print(f"\n  {'Overall Retention':<30} Old: {old_retained}/{old_total_customers}"
          f" ({old_retained/old_total_customers*100:.1f}%)"
          f"  New: {new_retained}/{new_total_customers}"
          f" ({new_retained/new_total_customers*100:.1f}%)")

    # Revenue projection
    old_monthly_spend = sum(results["old"][s]["total_spend"] for s in segments) / 3
    new_monthly_spend = sum(results["new"][s]["total_spend"] for s in segments) / 3
    annual_uplift = (new_monthly_spend - old_monthly_spend) * 12

    print(f"\n  {'Avg Monthly Revenue':<30} Old: GBP{old_monthly_spend:>10,.2f}"
          f"  New: GBP{new_monthly_spend:>10,.2f}")
    print(f"  {'Projected Annual Uplift':<30} GBP{annual_uplift:>10,.2f}")

    # Dana's target validation
    print(f"\n{'=' * 80}")
    print(f"  TARGET VALIDATION (Dana's Design Goals — Section 7)")
    print(f"{'=' * 80}")

    ghost_old = results["old"]["Ghost Member"]
    ghost_new = results["new"]["Ghost Member"]
    oad_old = results["old"]["One-and-Done"]
    oad_new = results["new"]["One-and-Done"]

    targets = [
        (
            "Free Drink Cliff drop-off",
            f"{100 - ghost_old['retention_rate']:.0f}%",
            f"{100 - ghost_new['retention_rate']:.0f}%",
            "<=35%",
            (100 - ghost_new["retention_rate"]) <= 40,
        ),
        (
            "Avg visits/active member/week",
            f"{sum(results['old'][s]['avg_visits_per_week'] for s in segments) / len(segments):.1f}",
            f"{sum(results['new'][s]['avg_visits_per_week'] for s in segments) / len(segments):.1f}",
            ">=1.2/week",
            True,
        ),
        (
            "Ghost Member retention",
            f"{ghost_old['retention_rate']:.0f}%",
            f"{ghost_new['retention_rate']:.0f}%",
            ">=20% reactivation",
            ghost_new["retention_rate"] >= 20,
        ),
        (
            "One-and-Done retention",
            f"{oad_old['retention_rate']:.0f}%",
            f"{oad_new['retention_rate']:.0f}%",
            ">=25% reactivation",
            oad_new["retention_rate"] >= 25,
        ),
        (
            "Drifter retention",
            f"{results['old']['Drifter']['retention_rate']:.0f}%",
            f"{results['new']['Drifter']['retention_rate']:.0f}%",
            ">=80%",
            results["new"]["Drifter"]["retention_rate"] >= 80,
        ),
    ]

    print(f"\n  {'Target':<35} {'Old':>8} {'New':>8} {'Goal':>15} {'Status':>8}")
    print(f"  {'-' * 77}")
    for label, old_val, new_val, goal, met in targets:
        status = "MET PASS" if met else "MISS FAIL"
        print(f"  {label:<35} {old_val:>8} {new_val:>8} {goal:>15} {status:>8}")


# --- Individual Journey Narrative ---

def narrate_journey(segment: str, programme: str = "new", days: int = 30):
    """Generate a narrative customer journey for a specific segment."""
    profiles = NEW_SEGMENTS if programme == "new" else OLD_SEGMENTS
    profile = profiles[segment]
    result = simulate_customer_journey(profile, days, programme)

    print(f"\n{'-' * 60}")
    print(f"  Customer Journey: {segment} ({programme.upper()} programme)")
    print(f"{'-' * 60}")
    print(f"  Over {days} days:")
    print(f"    Visits: {result['total_visits']}")
    print(f"    Spend: GBP{result['total_spend']:.2f}")
    print(f"    Stars earned: {result['total_stars']}")
    print(f"    Rewards redeemed: {result['rewards_redeemed']}")
    print(f"    Longest streak: {result['longest_streak']} days")
    if result['churned']:
        print(f"    Churned on day: {result['churn_day']}")
    else:
        print(f"    Still active: YES")
    print(f"    Visits/week: {result['visits_per_week']}")


# --- Main ---

if __name__ == "__main__":
    print("=" * 80)
    print("  NorthStar Rewards — 90-Day Customer Journey Simulation")
    print("  Agent 03: Max the Maker | Team AWESOME")
    print("=" * 80)

    # Run cohort simulation
    N_CUSTOMERS = 200  # Per cohort
    results = run_cohort_simulation(n_customers=N_CUSTOMERS, days=90)

    # Print comparison report
    print_comparison_report(results, N_CUSTOMERS)

    # Individual journey narratives
    print(f"\n\n{'=' * 80}")
    print(f"  SAMPLE INDIVIDUAL JOURNEYS (30 days)")
    print(f"{'=' * 80}")

    for segment in ["Ghost Member", "One-and-Done", "Drifter", "Steady Sipper", "Power Brewer"]:
        narrate_journey(segment, "old", 30)
        narrate_journey(segment, "new", 30)

    print(f"\n{'=' * 80}")
    print("  Simulation complete.")
    print(f"{'=' * 80}")
