document.addEventListener('DOMContentLoaded', () => {
    const fetchPriceBtn = document.getElementById('fetch-price-btn');
    const brandSelection = document.getElementById('brand-selection');
    const modelSelectionSection = document.getElementById('model-selection-section');
    const predictionFormSection = document.getElementById('prediction-form-section');
    const brandLogosContainer = document.querySelector('.brand-logos');
    const modelCardsContainer = document.querySelector('.model-cards');
    const formContainer = document.querySelector('.form-container');
    const companyInput = document.getElementById('Company');
    const modelInput = document.getElementById('Model');

    const carData = {
        'Maruti': {
            logo: '/static/images/maruti logo.jpg',
            models: ['Swift', 'Baleno', 'WagonR', 'Dzire', 'Alto', 'Celerio']
        },
        'Hyundai': {
            logo: '/static/images/hyundailogo.jpg',
            models: ['i20', 'i10', 'Creta', 'Venue', 'Verna']
        },
        'Tata': {
            logo: '/static/images/tata logo.jpg',
            models: ['Nexon', 'Altroz', 'Harrier', 'Tiago', 'Punch']
        },
        'Mahindra': {
            logo: '/static/images/mahindra logo.jpg',
            models: ['Scorpio', 'XUV500', 'XUV700', 'Bolero', 'Thar']
        },
        'Honda': {
            logo: '/static/images/honda logo.jpg',
            models: ['City', 'Amaze', 'Jazz', 'WR-V']
        },
        'Toyota': {
            logo: '/static/images/toyotologo.jpg',
            models: ['Innova', 'Fortuner', 'Glanza', 'Etios']
        },
        'Kia': {
            logo: '/static/images/kia logo.jpg',
            models: ['Seltos', 'Sonet', 'Carens']
        },
        'Ford': {
            logo: '/static/images/ford logo.jpg',
            models: ['EcoSport', 'Endeavour', 'Figo']
        },
        'Skoda': {
            logo: '/static/images/skodalogo.jpg',
            models: ['Rapid', 'Superb', 'Octavia']
        },
        'Volkswagen': {
            logo: '/static/images/volkswagan logo.jpg',
            models: ['Polo', 'Vento', 'Taigun']
        },
        'Renault': {
            logo: '/static/images/renault logo.jpg',
            models: ['Kwid', 'Duster', 'Triber']
        },
        'Nissan': {
            logo: '/static/images/nissan logo.jpg',
            models: ['Magnite', 'Kicks', 'Sunny']
        },
        'BMW': {
            logo: '/static/images/bmw logo.jpg',
            models: ['X1', 'X3', '3 Series']
        },
        'Mercedes': {
            logo: '/static/images/mercedes logo.jpg',
            models: ['C-Class', 'E-Class', 'GLA']
        },
        'Audi': {
            logo: '/static/images/audi logo.jpg',
            models: ['A3', 'A4', 'Q3']
        }
    };

    fetchPriceBtn.addEventListener('click', () => {
        document.querySelector('.hero').style.display = 'none';
        brandSelection.style.display = 'block';
    });

    Object.keys(carData).forEach(brand => {
        const logoDiv = document.createElement('div');
        logoDiv.classList.add('brand-logo');
        const img = document.createElement('img');
        img.src = carData[brand].logo;
        img.alt = brand;
        logoDiv.appendChild(img);
        logoDiv.addEventListener('click', () => {
            brandSelection.style.display = 'none';
            displayModels(brand);
            modelSelectionSection.style.display = 'block';
        });
        brandLogosContainer.appendChild(logoDiv);
    });

    function displayModels(brand) {
        modelCardsContainer.innerHTML = '';
        const models = carData[brand].models;
        
        models.forEach(model => {
            const modelCard = document.createElement('div');
            modelCard.classList.add('model-card');
            const modelName = document.createElement('h3');
            modelName.textContent = model;
            modelCard.appendChild(modelName);
            modelCard.addEventListener('click', () => {
                modelSelectionSection.style.display = 'none';
                predictionFormSection.style.display = 'block';
                companyInput.value = brand;
                modelInput.value = model;
                
            });
            modelCardsContainer.appendChild(modelCard);
        });
    }
});