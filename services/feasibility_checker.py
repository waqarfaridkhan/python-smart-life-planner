class TripFeasibilityChecker:
    @staticmethod
    def classify(balance):
        return 'Within Budget' if balance>0 else 'Exactly Within Budget' if balance==0 else 'Over Budget'
