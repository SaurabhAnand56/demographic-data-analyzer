from ucimlrepo import fetch_ucirepo
adult = fetch_ucirepo(id=2)
print(type(adult))
print('features:', type(adult.data.features), getattr(adult.data.features, 'shape', None))
print('targets:', type(adult.data.targets), getattr(adult.data.targets, 'shape', None))
print('metadata type:', type(adult.metadata))
print('variables len:', len(adult.variables))
print('first var:', list(adult.variables.keys())[:5] if hasattr(adult.variables, 'keys') else adult.variables[:5])
