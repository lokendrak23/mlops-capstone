def test_accuracy_meets_threshold():
    # Imagine this is the result of your trained model
    model_accuracy = 0.85
    minimum_required = 0.80
    
    # The Quality Control rule
    assert model_accuracy >= minimum_required, "Error: Model accuracy dropped below 80%!"