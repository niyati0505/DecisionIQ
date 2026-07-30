from fastapi import APIRouter
from model_loader import sales_model
from schemas import SalesPredictionRequest

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)


@router.post("/sales")
def predict_sales(data: SalesPredictionRequest):

    features = [[
        data.year,
        data.month,
        data.quarter,
        data.total_orders,
        data.total_products,
        data.average_order_value,
        data.average_review_score,
        data.average_delivery_days
    ]]

    prediction = sales_model.predict(features)

    return {
        "predicted_sales": round(float(prediction[0]), 2)
    }