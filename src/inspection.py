"""Apply a trained classifier to unseen paired-view cells."""
from feature_extraction import features

def inspect(model,view_id,aligned,threshold=.65):
    x,valid=features(view_id,aligned)
    scores=[round(float(p),5) if v else None for p,v in zip(model.predict_proba(x)[:,1],valid)]
    count=sum(s is not None and s>=threshold for s in scores)
    action=('Inspect flagged regions from another view; check rendering quality before diagnosing a cause.' if count else 'Record no flags at this threshold; inspect another viewpoint.')
    return {'scores':scores,'flagged_cells':count,'next_action':action}
