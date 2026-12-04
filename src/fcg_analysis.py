"""Reproducible MECH 509/698 least-squares fatigue research analyses.

Three intentionally different responses are kept separate:
1. Virkler: derived instantaneous crack-growth rate, mm/cycle.
2. Amjad: observed crack-propagation interval, load cycles (NOT da/dN).
3. Zangeneh: published experimental crack-growth rate, mm/cycle.

No unreported local residual-stress magnitudes or new specimens are invented.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupShuffleSplit, LeaveOneOut

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data'/'raw'
OUT=ROOT/'outputs'


def score(y,pred):
    return dict(mae=float(mean_absolute_error(y,pred)),rmse=float(np.sqrt(mean_squared_error(y,pred))),r2=float(r2_score(y,pred)))


def savefig(fig,name):
    p=OUT/'figures'/name
    p.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(p,dpi=175,bbox_inches='tight')
    plt.close(fig)
    return p


def analyze_virkler():
    raw=pd.read_csv(RAW/'virkler_digitized_80_points.csv')
    assert len(raw)==80 and raw.specimen_id.nunique()==8, 'Expected 80 rows from eight digitized specimen curves'
    # Approximate specimen stress intensity formula, based on nominal geometry/loading.
    width_mm=152.4; thickness_mm=2.54
    load_range_N=4.2*4448.2216152605
    stress_range_MPa=load_range_N/(width_mm*thickness_mm)
    parts=[]
    for specimen_id,g in raw.groupby('specimen_id'):
        g=g.sort_values('cycle_index_thousands').copy()
        cycles=g.cycle_index_thousands.to_numpy()*1000
        g['rate_mm_cycle']=np.gradient(g.crack_half_length_mm,cycles)
        a_m=g.crack_half_length_mm.to_numpy()/1000.0
        g['deltaK']=stress_range_MPa*np.sqrt(np.pi*a_m)*np.sqrt(1/np.cos(np.pi*a_m/(width_mm/1000.0)))
        g['position']=range(len(g))
        parts.append(g)
    derived=pd.concat(parts,ignore_index=True)
    valid=derived[derived.position.between(1,8)].copy()
    valid=valid[(valid.rate_mm_cycle>0)&(valid.deltaK>0)].copy()
    assert len(valid)==64
    valid['ln_deltaK']=np.log(valid.deltaK);valid['ln_rate']=np.log(valid.rate_mm_cycle)
    tr_idx,te_idx=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=42).split(valid,groups=valid.specimen_id))
    train=valid.iloc[tr_idx].copy(); test=valid.iloc[te_idx].copy()
    assert set(train.specimen_id).isdisjoint(set(test.specimen_id))
    model=LinearRegression().fit(train[['ln_deltaK']],train.ln_rate)
    m=float(model.coef_[0]);C=float(np.exp(model.intercept_))
    test['predicted_rate_mm_cycle']=np.exp(model.predict(test[['ln_deltaK']]))
    stats=score(test.rate_mm_cycle,test.predicted_rate_mm_cycle)
    stats.update({'n_raw':80,'n_derived':64,'train_specimens':sorted(map(int,train.specimen_id.unique())),
                  'test_specimens':sorted(map(int,test.specimen_id.unique())),'C':C,'m':m,
                  'target':'derived da/dN (mm/cycle)',
                  'caveat':'Digitized crack histories; derivative and delta-K estimated with geometry assumptions, not independent measured-rate validation.'})
    fig,ax=plt.subplots(figsize=(7.5,4.2))
    for sid,g in valid.groupby('specimen_id'):
        ax.scatter(g.deltaK,g.rate_mm_cycle,label=str(sid),s=24,alpha=.75)
    x=np.geomspace(valid.deltaK.min(),valid.deltaK.max(),100)
    ax.plot(x,C*x**m,color='#173e6b',lw=2.5,label='OLS Paris fit')
    ax.set(xscale='log',yscale='log',xlabel='Derived ΔK (MPa√m)',ylabel='Derived da/dN (mm/cycle)',title='Phase II: Virkler digitized trajectories and fitted Paris law')
    ax.legend(fontsize=7,ncol=3)
    fig.tight_layout();savefig(fig,'01_virkler_paris_fit.png')
    fig,ax=plt.subplots(figsize=(6.6,4))
    ax.scatter(test.rate_mm_cycle,test.predicted_rate_mm_cycle,s=44)
    lim=[min(test.rate_mm_cycle.min(),test.predicted_rate_mm_cycle.min()),max(test.rate_mm_cycle.max(),test.predicted_rate_mm_cycle.max())]
    ax.plot(lim,lim,'--',color='gray');ax.set(xscale='log',yscale='log',xlabel='Derived observed da/dN (mm/cycle)',ylabel='Predicted da/dN (mm/cycle)',title='Phase II: two held-out specimens')
    fig.tight_layout();savefig(fig,'02_virkler_test_predictions.png')
    valid.to_csv(OUT/'metrics'/'virkler_derived_64_points.csv',index=False)
    test.to_csv(OUT/'metrics'/'virkler_test_predictions.csv',index=False)
    return stats


def analyze_amjad():
    df=pd.read_csv(RAW/'amjad_2017_14_specimens.csv')
    assert len(df)==14 and df.specimen_id.nunique()==14
    assert np.all(df.failure_cycles-df.first_observed_crack_cycles == df.observed_propagation_cycles)
    tr=df[df.condition!='cold_expanded_overload'].copy()
    te=df[df.condition=='cold_expanded_overload'].copy()
    model=LinearRegression().fit(tr[['cold_expanded']],tr.observed_propagation_cycles)
    te['predicted_propagation_cycles']=model.predict(te[['cold_expanded']])
    hold=score(te.observed_propagation_cycles,te.predicted_propagation_cycles)
    hold.update({'n_train_specimens':len(tr),'n_test_specimens':len(te),'test_ids':list(te.specimen_id),
                 'predicted_cycles':list(map(float,te.predicted_propagation_cycles)),
                 'observed_cycles':list(map(int,te.observed_propagation_cycles)),
                 'target':'N_failure - N_first_observed_crack (cycles), NOT da/dN',
                 'caveat':'Different nominal stress (150/170 MPa) confounds treatment; overload cases both withheld.'})
    te.to_csv(OUT/'metrics'/'amjad_unseen_overload_holdout.csv',index=False)
    fig,ax=plt.subplots(figsize=(6.7,4))
    ix=np.arange(len(te));ax.bar(ix-.19,te.observed_propagation_cycles/1e3,.38,label='Observed')
    ax.bar(ix+.19,te.predicted_propagation_cycles/1e3,.38,label='Predicted')
    ax.set(xticks=ix,xticklabels=list(te.specimen_id),ylabel='Cycles (thousands)',title='Unseen overload: treatment-only interval model')
    ax.legend();fig.tight_layout();savefig(fig,'03_amjad_unseen_overload.png')
    specs={'treatment_only':['cold_expanded'], 'treatment_plus_overload':['cold_expanded','prior_overload_MPa']}
    results={};preds=df[['specimen_id','condition','observed_propagation_cycles']].copy()
    for name,features in specs.items():
        ypred=np.zeros(len(df))
        for ti,vi in LeaveOneOut().split(df):
            fitted=LinearRegression().fit(df.iloc[ti][features],df.iloc[ti].observed_propagation_cycles)
            ypred[vi]=fitted.predict(df.iloc[vi][features])
        preds[name]=ypred
        results[name]=score(df.observed_propagation_cycles,ypred)
        results[name].update({'n_specimens':14,'validation':'leave-one-specimen-out within same publication',
                             'target':'observed propagation interval (cycles)',
                             'caveat':'Only two overloaded specimens; for each held-out overload one is present in training. Prior overload is not measured local residual stress.'})
    preds.to_csv(OUT/'metrics'/'amjad_LOOCV_predictions.csv',index=False)
    fig,ax=plt.subplots(figsize=(7,4.3))
    y=df.observed_propagation_cycles.to_numpy()
    for name,label in [('treatment_only','Treatment only'),('treatment_plus_overload','+ prior overload')]:
        ax.scatter(y,preds[name],label=label,s=42,alpha=.75)
    ll=[min(y.min(),preds[['treatment_only','treatment_plus_overload']].min().min()),max(y.max(),preds[['treatment_only','treatment_plus_overload']].max().max())]
    ax.plot(ll,ll,'--',color='gray')
    ax.set(xlabel='Observed propagation interval (cycles)',ylabel='Predicted propagation interval (cycles)',title='Amjad: 14 specimen LOOCV — target is NOT da/dN');ax.legend()
    fig.tight_layout();savefig(fig,'04_amjad_LOOCV.png')
    results['strict_overload_holdout']=hold
    return results


def analyze_zangeneh():
    df=pd.read_csv(RAW/'zangeneh_2022_table2_six_rate_rows.csv')
    assert len(df)==6 and sorted(df.deltaK_MPa_sqrt_m.unique().tolist())==[51.,71.,99.]
    assert df.da_dN_mm_cycle.gt(0).all()
    df['ln_deltaK']=np.log(df.deltaK_MPa_sqrt_m)
    df['rs_interaction']=df.residual_stress_present*(df.ln_deltaK-np.log(71.))
    specs={'paris_only':['ln_deltaK'],
           'rs_indicator':['ln_deltaK','residual_stress_present'],
           'rs_interaction':['ln_deltaK','residual_stress_present','rs_interaction']}
    metrics={};rows=[]
    for name,features in specs.items():
        pred=np.zeros(len(df))
        for k in sorted(df.deltaK_MPa_sqrt_m.unique()):
            tr=df.deltaK_MPa_sqrt_m!=k;te=~tr
            assert tr.sum()==4 and te.sum()==2
            fitted=LinearRegression().fit(df.loc[tr,features],np.log(df.loc[tr,'da_dN_mm_cycle']))
            pred[te]=np.exp(fitted.predict(df.loc[te,features]))
        s=score(df.da_dN_mm_cycle,pred)
        s['mae_log_rate']=float(mean_absolute_error(np.log(df.da_dN_mm_cycle),np.log(pred)))
        s.update({'n_group_condition_rows':6,'n_heldout_deltaK_folds':3,'target':'published da/dN (mm/cycle)',
                  'validation':'leave-one-DeltaK-level-out; both residual-stress conditions present in each training fold',
                  'caveat':'No quantitative local residual stress magnitude, no independent held-out residual-stress condition, only 6 aggregate rows. Interaction fits 4 parameters on 4 training rows per fold.'})
        metrics[name]=s
        for i, row in df.iterrows():
            rows.append({'model':name,'heldout_deltaK':row.deltaK_MPa_sqrt_m,
                         'residual_stress_present':int(row.residual_stress_present),
                         'observed_da_dN_mm_cycle':row.da_dN_mm_cycle,
                         'predicted_da_dN_mm_cycle':pred[i],
                         'absolute_error_mm_cycle':abs(row.da_dN_mm_cycle-pred[i])})
    preds=pd.DataFrame(rows);preds.to_csv(OUT/'metrics'/'zangeneh_heldout_rate_predictions.csv',index=False)
    fig,ax=plt.subplots(figsize=(7,4.3))
    for cond,g in df.groupby('condition'):
        g=g.sort_values('deltaK_MPa_sqrt_m')
        ax.plot(g.deltaK_MPa_sqrt_m,g.da_dN_mm_cycle,'o-',lw=2,label=cond.replace('_',' '))
    ax.set(xscale='log',yscale='log',xlabel='Published ΔK (MPa√m)',ylabel='Published da/dN (mm/cycle)',title='Zangeneh (2022): measured rate by treatment condition')
    ax.legend(fontsize=8);fig.tight_layout();savefig(fig,'05_zangeneh_published_rates.png')
    fig,ax=plt.subplots(figsize=(7,4.3))
    for name,g in preds.groupby('model'):
        ax.scatter(g.observed_da_dN_mm_cycle,g.predicted_da_dN_mm_cycle,s=35,label=name)
    lim=[preds[['observed_da_dN_mm_cycle','predicted_da_dN_mm_cycle']].min().min(),preds[['observed_da_dN_mm_cycle','predicted_da_dN_mm_cycle']].max().max()]
    ax.plot(lim,lim,'--',color='gray');ax.set(xscale='log',yscale='log',xlabel='Held-out observed da/dN',ylabel='Held-out predicted da/dN',title='Three held-out ΔK values (two conditions per fold)')
    ax.legend(fontsize=8);fig.tight_layout();savefig(fig,'06_zangeneh_rate_predictions.png')
    return metrics


def run_all():
    (OUT/'figures').mkdir(parents=True,exist_ok=True)
    (OUT/'metrics').mkdir(parents=True,exist_ok=True)
    metrics={'virkler_phase_II':analyze_virkler(),'amjad_phase_III_intervals':analyze_amjad(),
             'zangeneh_phase_III_direct_rates':analyze_zangeneh()}
    with (OUT/'metrics'/'all_model_metrics.json').open('w') as f:
        json.dump(metrics,f,indent=2)
    return metrics


def main():
    parser=argparse.ArgumentParser(description='Reproduce FCG results on published/digitized experiment tables')
    parser.add_argument('--quiet',action='store_true')
    args=parser.parse_args()
    metrics=run_all()
    if not args.quiet:
        print(json.dumps(metrics,indent=2))
        print('\nSaved results under outputs/metrics and outputs/figures')

if __name__=='__main__':
    main()
