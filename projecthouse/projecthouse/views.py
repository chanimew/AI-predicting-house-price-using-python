#pip install joblib
from django.shortcuts import render, HttpResponseRedirect
from joblib import load

model = load(r'D:\SP_PublicAd\AI-oral-cancer-prediction\AI-predicting-oral-cancer-using-random-forest\project\modelAI\oral_cancer_model.pkl')
												
def predictor(request):
    if  request.method == 'POST':
        sqft_lot15 = request.POST['sqft_lot15']
        sqft_living15 = request.POST['sqft_living15']
        long = request.POST['long']
        lat = request.POST['lat']
        zipcode = request.POST['zipcode']
        yr_built = request.POST['yr_built']
        sqft_above = request.POST['sqft_above']
        floors = request.POST['floors']
        sqft_lot = request.POST['sqft_lot']
        sqft_living = request.POST['sqft_living']
        bathrooms = request.POST['bathrooms']
        bedrooms = request.POST['bedrooms']
        Bleeding = request.POST['Bleeding']
        DifficultySwallowing = request.POST['DifficultySwallowing']
        PatchesMouth = request.POST['PatchesMouth']
        TumorSize = request.POST['TumorSize']
        CancerStage = request.POST['CancerStage']
        TreatmentType = request.POST['TreatmentType']
        SurvivalRate = request.POST['SurvivalRate']
        CostTreatment = request.POST['CostTreatment']        
        EconomicBurden = request.POST['EconomicBurden']
        EarlyDiagnosis = request.POST['EarlyDiagnosis']
		
        y_pred = model.predict([[sqft_lot15,sqft_living15,long,lat,zipcode,yr_built,sqft_above,grade,condition,floors,sqft_lot,sqft_living,bathrooms,bedrooms]]) 
        return render(request, 'result.html', {'result':y_pred})
    return render(request, 'form.html')