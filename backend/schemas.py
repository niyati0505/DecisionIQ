from pydantic import BaseModel


class SalesPredictionRequest(BaseModel):
    year: int
    month: int
    quarter: int
    total_orders: int
    total_products: int
    average_order_value: float
    average_review_score: float
    average_delivery_days: float