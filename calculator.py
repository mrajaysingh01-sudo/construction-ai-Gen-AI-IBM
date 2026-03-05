def calculate_plan(area, floors):

    total_area = area * floors

    # Workers
    masons = int(total_area / 100)
    helpers = masons * 2
    carpenters = int(total_area / 300)
    steel_workers = int(total_area / 400)

    # Materials
    cement = int(total_area * 0.4)
    steel = round(total_area * 0.04, 2) 
    sand = round(total_area * 0.06, 2)

    # Costs
    labour_cost = (masons + helpers + carpenters + steel_workers) * 700
    material_cost = cement * 420 + steel * 60000 + sand * 1200
    total_cost = labour_cost + material_cost

    return {
        "masons": masons,
        "helpers": helpers,
        "carpenters": carpenters,
        "steel_workers": steel_workers,
        "cement": cement,
        "steel": steel,
        "sand": sand,
        "labour_cost": labour_cost,
        "material_cost": material_cost,
        "total_cost": total_cost
    }