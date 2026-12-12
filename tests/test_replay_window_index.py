import pandas as pd
from historical_replay import closed_prefix

def test_closed_prefix_exact_sorted_unsorted_duplicate_and_missing_clocks():
    idx=pd.date_range("2026-01-01",periods=100,freq="h",tz="UTC")
    cases=[idx,idx[[2,1,1,4,0]],pd.DatetimeIndex([idx[0],pd.NaT,idx[2]])]
    for index in cases:
        frame=pd.DataFrame({"value":range(len(index))},index=index)
        for clocks in (index,index+pd.Timedelta(hours=1),index.normalize()):
            for cutoff in (idx[0],idx[2],idx[-1],idx[-1]+pd.Timedelta(days=1)):
                for inclusive in (True,False):
                    for limit in (0,1,17,200):
                        expected=frame[clocks<=cutoff if inclusive else clocks<cutoff].tail(limit)
                        pd.testing.assert_frame_equal(closed_prefix(frame,clocks,cutoff,limit,inclusive=inclusive),expected)
    s=pd.Series(range(len(idx)),index=idx)
    pd.testing.assert_series_equal(closed_prefix(s,idx,idx[7],3),s[s.index<=idx[7]].tail(3))
