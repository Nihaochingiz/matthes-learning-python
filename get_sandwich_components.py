def get_sandwich_components(*sandwich_components):
    for component in sandwich_components:
        print(f'We make sandwich from: {component}')


get_sandwich_components("cheese", 'pepperoni','sausages','tomatoes')