"""
NorthStar Rewards — Data Models
Agent 03: Max the Maker | Team AWESOME

Database schema and data models for the NorthStar Rewards loyalty programme.
Implements all entities specified in Dana's Solution Design (Section 9).

Uses Python dataclasses for clean, type-hinted models.
In production, these would map to an ORM (SQLAlchemy, Django ORM, etc.).
"""

from dataclasses import dataclass, field
from datetime import datetime, date
from enum import Enum
from typing import Optional


# --- Enums ---

class TierName(Enum):
    EXPLORER = "Explorer"
    REGULAR = "Regular"
    CONNOISSEUR = "Connoisseur"


class ChallengeType(Enum):
    FREQUENCY = "frequency"         # "Visit X times this week"
    DISCOVERY = "discovery"         # "Try a new drink"
    TIME_BASED = "time_based"       # "Visit before 9am"
    UPSELL = "upsell"              # "Add food to your order"
    SOCIAL = "social"              # "Bring a friend"
    SEASONAL = "seasonal"          # "Try the seasonal special"
    WELCOME = "welcome"            # Welcome Week challenges


class RewardCategory(Enum):
    QUICK_WIN = "Quick Win"
    CORE = "Core Reward"
    UPGRADE = "Upgrade"
    COMBO = "Combo"
    SURPRISE = "Surprise"
    MERCH = "Merchandise"
    EXPERIENTIAL = "Experiential"


class NotificationType(Enum):
    WELCOME = "welcome"
    STREAK_REMINDER = "streak_reminder"
    CHALLENGE_REMINDER = "challenge_reminder"
    REWARD_AVAILABLE = "reward_available"
    RE_ENGAGEMENT = "re_engagement"
    BIRTHDAY = "birthday"
    SURPRISE_REWARD = "surprise_reward"
    TIER_UPGRADE = "tier_upgrade"
    WEEKLY_CHALLENGE = "weekly_challenge"
    ANTI_CHURN = "anti_churn"


# --- Tier Configuration ---

@dataclass
class Tier:
    """Tier definition with earning multiplier and perks."""
    name: TierName
    min_stars_per_quarter: int
    stars_per_pound: int
    perks: list[str]

    def __str__(self):
        return self.name.value


# Pre-configured tiers per Dana's design (Section 2.3)
TIERS = {
    TierName.EXPLORER: Tier(
        name=TierName.EXPLORER,
        min_stars_per_quarter=0,
        stars_per_pound=4,
        perks=[
            "Base earning (4 Stars/£1)",
            "Standard rewards catalogue",
            "Birthday drink",
        ],
    ),
    TierName.REGULAR: Tier(
        name=TierName.REGULAR,
        min_stars_per_quarter=150,
        stars_per_pound=5,
        perks=[
            "Boosted earning (5 Stars/£1)",
            "Monthly bonus challenge",
            "Free size upgrade",
            "Priority mobile order",
            "1 Streak Saver per month",
        ],
    ),
    TierName.CONNOISSEUR: Tier(
        name=TierName.CONNOISSEUR,
        min_stars_per_quarter=400,
        stars_per_pound=6,
        perks=[
            "Premium earning (6 Stars/£1)",
            "Weekly surprise reward",
            "Free drink on tier entry",
            "Exclusive seasonal drinks early access",
            "Connoisseur badge in-app",
            "1 Streak Saver per month",
        ],
    ),
}


# --- Reward Catalogue ---

@dataclass
class Reward:
    """A reward that can be redeemed with Stars."""
    id: int
    name: str
    stars_cost: int
    category: RewardCategory
    description: str
    is_active: bool = True


# Pre-configured rewards per Dana's design (Section 2.4)
REWARDS_CATALOGUE = [
    Reward(1, "Free Baked Good", 30, RewardCategory.QUICK_WIN,
           "Muffin, croissant, or cookie — your choice"),
    Reward(2, "Free Standard Drink", 60, RewardCategory.CORE,
           "Any standard drink, any size"),
    Reward(3, "Free Premium Drink", 90, RewardCategory.UPGRADE,
           "Any seasonal or specialty drink"),
    Reward(4, "Drink + Food Combo", 120, RewardCategory.COMBO,
           "Free drink and baked good together"),
    Reward(5, "Barista's Choice Mystery Reward", 200, RewardCategory.SURPRISE,
           "A mystery item chosen by your store's barista"),
    Reward(6, "NorthSouth Reusable Cup", 300, RewardCategory.MERCH,
           "Branded reusable cup — good for you and the planet"),
    Reward(7, "Coffee Masterclass Experience", 500, RewardCategory.EXPERIENTIAL,
           "In-store tasting event with a master barista"),
]


# --- Core Data Models ---

@dataclass
class Store:
    """A NorthSouth Coffee store location."""
    id: int
    name: str
    location: str
    region: str


@dataclass
class Member:
    """A NorthStar Rewards loyalty programme member."""
    id: int
    name: str
    email: str
    phone: str
    birthday: Optional[date]
    tier: TierName = TierName.EXPLORER
    total_stars: int = 0
    available_stars: int = 0       # Stars available for redemption
    quarterly_stars: int = 0       # Stars earned in current quarter (for tier calc)
    current_streak: int = 0
    longest_streak: int = 0
    streak_saver_available: bool = False
    sign_up_date: date = field(default_factory=date.today)
    home_store_id: Optional[int] = None
    push_notifications_enabled: bool = False
    favourite_drink: Optional[str] = None
    welcome_week_complete: bool = False
    is_active: bool = True
    last_visit_date: Optional[date] = None

    @property
    def tier_config(self) -> Tier:
        return TIERS[self.tier]

    @property
    def stars_per_pound(self) -> int:
        return self.tier_config.stars_per_pound

    def days_since_last_visit(self, today: date) -> Optional[int]:
        if self.last_visit_date is None:
            return None
        return (today - self.last_visit_date).days


@dataclass
class Transaction:
    """A purchase transaction by a loyalty member."""
    id: int
    member_id: int
    store_id: int
    amount: float               # £ spent
    stars_earned: int           # Base stars from spend
    bonus_stars: int = 0        # Bonus from challenges, promotions, etc.
    items: list[str] = field(default_factory=list)
    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def total_stars(self) -> int:
        return self.stars_earned + self.bonus_stars


@dataclass
class Redemption:
    """A reward redemption by a member."""
    id: int
    member_id: int
    reward_id: int
    store_id: int
    stars_spent: int
    redeemed_at: datetime = field(default_factory=datetime.now)


@dataclass
class Challenge:
    """A challenge (Welcome Week or Weekly) that members can complete."""
    id: int
    challenge_type: ChallengeType
    title: str
    description: str
    target: int                 # e.g., 3 visits, 1 new drink
    bonus_stars: int
    start_date: date
    end_date: date
    is_active: bool = True

    @property
    def is_welcome_week(self) -> bool:
        return self.challenge_type == ChallengeType.WELCOME


@dataclass
class ChallengeProgress:
    """A member's progress on a specific challenge."""
    id: int
    member_id: int
    challenge_id: int
    progress: int = 0           # Current count toward target
    completed: bool = False
    completed_at: Optional[datetime] = None

    def record_progress(self, amount: int = 1, target: int = 1):
        self.progress += amount
        if self.progress >= target and not self.completed:
            self.completed = True
            self.completed_at = datetime.now()


@dataclass
class Streak:
    """Tracks a member's visit streak data."""
    member_id: int
    current_length: int = 0
    longest_length: int = 0
    last_visit_date: Optional[date] = None
    saver_used_this_month: bool = False

    # Streak milestone rewards per Dana's design (Section 4.2, F6)
    MILESTONES = {
        3: 10,      # 3-day streak: 10 bonus Stars
        7: 30,      # 7-day streak: 30 bonus Stars
        14: 75,     # 14-day streak: 75 bonus Stars
        30: 150,    # 30-day streak: 150 bonus Stars
    }

    def check_milestone(self) -> Optional[int]:
        """Returns bonus stars if a milestone is reached, else None."""
        return self.MILESTONES.get(self.current_length)


@dataclass
class Notification:
    """A notification sent to a member."""
    id: int
    member_id: int
    notification_type: NotificationType
    message: str
    sent_at: datetime = field(default_factory=datetime.now)
    opened: bool = False
    trigger: str = ""           # What triggered this notification


# --- Schema Summary (for database implementation) ---

SCHEMA_SUMMARY = """
DATABASE SCHEMA — NorthStar Rewards
====================================

Table: members
  - id              INTEGER PRIMARY KEY
  - name            VARCHAR(100) NOT NULL
  - email           VARCHAR(255) UNIQUE NOT NULL
  - phone           VARCHAR(20)
  - birthday        DATE
  - tier            ENUM('Explorer','Regular','Connoisseur') DEFAULT 'Explorer'
  - total_stars     INTEGER DEFAULT 0
  - available_stars INTEGER DEFAULT 0
  - quarterly_stars INTEGER DEFAULT 0
  - current_streak  INTEGER DEFAULT 0
  - longest_streak  INTEGER DEFAULT 0
  - sign_up_date    DATE NOT NULL
  - home_store_id   INTEGER REFERENCES stores(id)
  - push_enabled    BOOLEAN DEFAULT FALSE
  - favourite_drink VARCHAR(100)
  - welcome_week_complete BOOLEAN DEFAULT FALSE
  - is_active       BOOLEAN DEFAULT TRUE
  - last_visit_date DATE
  - created_at      TIMESTAMP DEFAULT NOW()
  - updated_at      TIMESTAMP DEFAULT NOW()

Table: stores
  - id              INTEGER PRIMARY KEY
  - name            VARCHAR(100) NOT NULL
  - location        VARCHAR(255)
  - region          VARCHAR(50)

Table: transactions
  - id              INTEGER PRIMARY KEY
  - member_id       INTEGER REFERENCES members(id)
  - store_id        INTEGER REFERENCES stores(id)
  - amount          DECIMAL(10,2) NOT NULL
  - stars_earned    INTEGER NOT NULL
  - bonus_stars     INTEGER DEFAULT 0
  - items           JSONB
  - timestamp       TIMESTAMP DEFAULT NOW()
  INDEX: idx_transactions_member_id
  INDEX: idx_transactions_timestamp

Table: rewards
  - id              INTEGER PRIMARY KEY
  - name            VARCHAR(100) NOT NULL
  - stars_cost      INTEGER NOT NULL
  - category        VARCHAR(50)
  - description     TEXT
  - is_active       BOOLEAN DEFAULT TRUE

Table: redemptions
  - id              INTEGER PRIMARY KEY
  - member_id       INTEGER REFERENCES members(id)
  - reward_id       INTEGER REFERENCES rewards(id)
  - store_id        INTEGER REFERENCES stores(id)
  - stars_spent     INTEGER NOT NULL
  - redeemed_at     TIMESTAMP DEFAULT NOW()
  INDEX: idx_redemptions_member_id

Table: challenges
  - id              INTEGER PRIMARY KEY
  - challenge_type  VARCHAR(50) NOT NULL
  - title           VARCHAR(200) NOT NULL
  - description     TEXT
  - target          INTEGER NOT NULL
  - bonus_stars     INTEGER NOT NULL
  - start_date      DATE NOT NULL
  - end_date        DATE NOT NULL
  - is_active       BOOLEAN DEFAULT TRUE

Table: challenge_progress
  - id              INTEGER PRIMARY KEY
  - member_id       INTEGER REFERENCES members(id)
  - challenge_id    INTEGER REFERENCES challenges(id)
  - progress        INTEGER DEFAULT 0
  - completed       BOOLEAN DEFAULT FALSE
  - completed_at    TIMESTAMP
  UNIQUE: (member_id, challenge_id)

Table: streaks
  - member_id       INTEGER PRIMARY KEY REFERENCES members(id)
  - current_length  INTEGER DEFAULT 0
  - longest_length  INTEGER DEFAULT 0
  - last_visit_date DATE
  - saver_used      BOOLEAN DEFAULT FALSE

Table: notifications
  - id              INTEGER PRIMARY KEY
  - member_id       INTEGER REFERENCES members(id)
  - type            VARCHAR(50) NOT NULL
  - message         TEXT NOT NULL
  - sent_at         TIMESTAMP DEFAULT NOW()
  - opened          BOOLEAN DEFAULT FALSE
  - trigger         VARCHAR(100)
  INDEX: idx_notifications_member_id
"""


if __name__ == "__main__":
    # Quick demo: create sample objects to verify models work
    print("=== NorthStar Rewards — Data Models Demo ===\n")

    # Show tier configuration
    print("TIER CONFIGURATION:")
    for tier_name, tier in TIERS.items():
        print(f"  {tier.name.value}: {tier.stars_per_pound} Stars/£1, "
              f"min {tier.min_stars_per_quarter} Stars/quarter")
        for perk in tier.perks:
            print(f"    - {perk}")
        print()

    # Show rewards catalogue
    print("REWARDS CATALOGUE:")
    for reward in REWARDS_CATALOGUE:
        print(f"  {reward.stars_cost:>3} Stars | {reward.name} ({reward.category.value})")
        print(f"           {reward.description}")
    print()

    # Create a sample member
    member = Member(
        id=1,
        name="Sarah Chen",
        email="sarah@example.com",
        phone="07700900001",
        birthday=date(1992, 5, 15),
        tier=TierName.REGULAR,
        total_stars=210,
        available_stars=85,
        quarterly_stars=210,
        current_streak=5,
        longest_streak=12,
        sign_up_date=date(2026, 1, 5),
        favourite_drink="Oat Milk Latte",
        welcome_week_complete=True,
        last_visit_date=date(2026, 2, 9),
    )

    print(f"SAMPLE MEMBER: {member.name}")
    print(f"  Tier: {member.tier.value} ({member.stars_per_pound} Stars/£1)")
    print(f"  Available Stars: {member.available_stars}")
    print(f"  Current Streak: {member.current_streak} days")
    print(f"  Days since last visit: {member.days_since_last_visit(date(2026, 2, 10))}")
    print()

    # Show schema
    print("DATABASE SCHEMA:")
    print(SCHEMA_SUMMARY)
