from services import (
    gross_monthly, annual_ctc, tax_amount, net_monthly,
    tenure, round2
)


class Employee:
    # class variable
    company = "GECR Tech"

    def __init__(self, profile, ratings):
        self.profile = profile
        self.ratings = ratings

    def get(self, key, default=None):
        return self.profile.get(key, default)

    def update_profile(self, **kwargs):
        for k, v in kwargs.items():
            self.profile[k] = v

    def add_ratings(self, new_ratings):
        self.ratings.extend(new_ratings)

    def avg_rating(self):
        if not self.ratings:
            return 0.0
        return round2(sum(self.ratings) / len(self.ratings))

    # base bonus (polymorphism will override)
    def bonus(self):
        base = self.get("base_salary_monthly", 0.0)
        if self.avg_rating() >= 4:
            return base * 1.0
        return base * 0.5

    def breakdown(self):
        base = self.get("base_salary_monthly", 0.0)
        allow = self.get("allowances_monthly", 0.0)
        ded = self.get("deduction_monthly", 0.0)

        gross = gross_monthly(base, allow)
        bonus = self.bonus()
        ctc = annual_ctc(gross, bonus)

        annual_tax = tax_amount(ctc)
        monthly_tax = annual_tax / 12.0

        net = net_monthly(gross, monthly_tax, ded)

        y, d = tenure(self.get("join_date"))

        return {
            "gross_monthly": round2(gross),
            "annual_bonus": round2(bonus),
            "annual_ctc": round2(ctc),
            "annual_tax": round2(annual_tax),
            "net_monthly": round2(net),
            "tenure_years": y,
            "tenure_days": d,
            "avg_rating": self.avg_rating(),
        }

    def __repr__(self):
        return f"Employee({self.get('name')} | {self.get('emp_id')} | {self.get('role')})"


class Manager(Employee):
    # override bonus
    def bonus(self):
        base = self.get("base_salary_monthly", 0.0)
        if self.avg_rating() >= 4:
            return base * 1.25
        return base * 0.75


class Developer(Employee):
    # override bonus
    def bonus(self):
        base = self.get("base_salary_monthly", 0.0)
        r = self.avg_rating()
        if r >= 4.5:
            return base * 1.5
        elif r >= 4:
            return base * 1.0
        return base * 0.5
