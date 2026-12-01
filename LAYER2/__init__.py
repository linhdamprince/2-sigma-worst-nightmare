"""
Layer 2: Microstructure Mathematics
5000 Equations across 50 Categories
"""

# Import all category modules
from . import cat_L2_01
from . import cat_L2_02
from . import cat_L2_03
from . import cat_L2_04
from . import cat_L2_05
from . import cat_L2_06
from . import cat_L2_07
from . import cat_L2_08
from . import cat_L2_09
from . import cat_L2_10
from . import cat_L2_11
from . import cat_L2_12
from . import cat_L2_13
from . import cat_L2_14
from . import cat_L2_15
from . import cat_L2_16
from . import cat_L2_17
from . import cat_L2_18
from . import cat_L2_19
from . import cat_L2_20
from . import cat_L2_21
from . import cat_L2_22
from . import cat_L2_23
from . import cat_L2_24
from . import cat_L2_25
from . import cat_L2_26
from . import cat_L2_27
from . import cat_L2_28
from . import cat_L2_29
from . import cat_L2_30
from . import cat_L2_31
from . import cat_L2_32
from . import cat_L2_33
from . import cat_L2_34
from . import cat_L2_35
from . import cat_L2_36
from . import cat_L2_37
from . import cat_L2_38
from . import cat_L2_39
from . import cat_L2_40
from . import cat_L2_41
from . import cat_L2_42
from . import cat_L2_43
from . import cat_L2_44
from . import cat_L2_45
from . import cat_L2_46
from . import cat_L2_47
from . import cat_L2_48
from . import cat_L2_49
from . import cat_L2_50

# Build function list
BUILD_FUNCTIONS = [
    cat_L2_01.build_L2_01,
    cat_L2_02.build_L2_02,
    cat_L2_03.build_L2_03,
    cat_L2_04.build_L2_04,
    cat_L2_05.build_L2_05,
    cat_L2_06.build_L2_06,
    cat_L2_07.build_L2_07,
    cat_L2_08.build_L2_08,
    cat_L2_09.build_L2_09,
    cat_L2_10.build_L2_10,
    cat_L2_11.build_L2_11,
    cat_L2_12.build_L2_12,
    cat_L2_13.build_L2_13,
    cat_L2_14.build_L2_14,
    cat_L2_15.build_L2_15,
    cat_L2_16.build_L2_16,
    cat_L2_17.build_L2_17,
    cat_L2_18.build_L2_18,
    cat_L2_19.build_L2_19,
    cat_L2_20.build_L2_20,
    cat_L2_21.build_L2_21,
    cat_L2_22.build_L2_22,
    cat_L2_23.build_L2_23,
    cat_L2_24.build_L2_24,
    cat_L2_25.build_L2_25,
    cat_L2_26.build_L2_26,
    cat_L2_27.build_L2_27,
    cat_L2_28.build_L2_28,
    cat_L2_29.build_L2_29,
    cat_L2_30.build_L2_30,
    cat_L2_31.build_L2_31,
    cat_L2_32.build_L2_32,
    cat_L2_33.build_L2_33,
    cat_L2_34.build_L2_34,
    cat_L2_35.build_L2_35,
    cat_L2_36.build_L2_36,
    cat_L2_37.build_L2_37,
    cat_L2_38.build_L2_38,
    cat_L2_39.build_L2_39,
    cat_L2_40.build_L2_40,
    cat_L2_41.build_L2_41,
    cat_L2_42.build_L2_42,
    cat_L2_43.build_L2_43,
    cat_L2_44.build_L2_44,
    cat_L2_45.build_L2_45,
    cat_L2_46.build_L2_46,
    cat_L2_47.build_L2_47,
    cat_L2_48.build_L2_48,
    cat_L2_49.build_L2_49,
    cat_L2_50.build_L2_50,
]

def build_all_layer2(frame):
    """Build all Layer 2 features"""
    all_features = []
    for build_func in BUILD_FUNCTIONS:
        features = build_func(frame)
        all_features.append(features)
    
    # Concatenate all features
    import pandas as pd
    result = pd.concat(all_features, axis=1)
    return result

def build_single_category(category_id, frame):
    """Build features for a single category"""
    if category_id == "L2_01":
        return cat_L2_01.build_L2_01(frame)
    elif category_id == "L2_02":
        return cat_L2_02.build_L2_02(frame)
    elif category_id == "L2_03":
        return cat_L2_03.build_L2_03(frame)
    elif category_id == "L2_04":
        return cat_L2_04.build_L2_04(frame)
    elif category_id == "L2_05":
        return cat_L2_05.build_L2_05(frame)
    elif category_id == "L2_06":
        return cat_L2_06.build_L2_06(frame)
    elif category_id == "L2_07":
        return cat_L2_07.build_L2_07(frame)
    elif category_id == "L2_08":
        return cat_L2_08.build_L2_08(frame)
    elif category_id == "L2_09":
        return cat_L2_09.build_L2_09(frame)
    elif category_id == "L2_10":
        return cat_L2_10.build_L2_10(frame)
    elif category_id == "L2_11":
        return cat_L2_11.build_L2_11(frame)
    elif category_id == "L2_12":
        return cat_L2_12.build_L2_12(frame)
    elif category_id == "L2_13":
        return cat_L2_13.build_L2_13(frame)
    elif category_id == "L2_14":
        return cat_L2_14.build_L2_14(frame)
    elif category_id == "L2_15":
        return cat_L2_15.build_L2_15(frame)
    elif category_id == "L2_16":
        return cat_L2_16.build_L2_16(frame)
    elif category_id == "L2_17":
        return cat_L2_17.build_L2_17(frame)
    elif category_id == "L2_18":
        return cat_L2_18.build_L2_18(frame)
    elif category_id == "L2_19":
        return cat_L2_19.build_L2_19(frame)
    elif category_id == "L2_20":
        return cat_L2_20.build_L2_20(frame)
    elif category_id == "L2_21":
        return cat_L2_21.build_L2_21(frame)
    elif category_id == "L2_22":
        return cat_L2_22.build_L2_22(frame)
    elif category_id == "L2_23":
        return cat_L2_23.build_L2_23(frame)
    elif category_id == "L2_24":
        return cat_L2_24.build_L2_24(frame)
    elif category_id == "L2_25":
        return cat_L2_25.build_L2_25(frame)
    elif category_id == "L2_26":
        return cat_L2_26.build_L2_26(frame)
    elif category_id == "L2_27":
        return cat_L2_27.build_L2_27(frame)
    elif category_id == "L2_28":
        return cat_L2_28.build_L2_28(frame)
    elif category_id == "L2_29":
        return cat_L2_29.build_L2_29(frame)
    elif category_id == "L2_30":
        return cat_L2_30.build_L2_30(frame)
    elif category_id == "L2_31":
        return cat_L2_31.build_L2_31(frame)
    elif category_id == "L2_32":
        return cat_L2_32.build_L2_32(frame)
    elif category_id == "L2_33":
        return cat_L2_33.build_L2_33(frame)
    elif category_id == "L2_34":
        return cat_L2_34.build_L2_34(frame)
    elif category_id == "L2_35":
        return cat_L2_35.build_L2_35(frame)
    elif category_id == "L2_36":
        return cat_L2_36.build_L2_36(frame)
    elif category_id == "L2_37":
        return cat_L2_37.build_L2_37(frame)
    elif category_id == "L2_38":
        return cat_L2_38.build_L2_38(frame)
    elif category_id == "L2_39":
        return cat_L2_39.build_L2_39(frame)
    elif category_id == "L2_40":
        return cat_L2_40.build_L2_40(frame)
    elif category_id == "L2_41":
        return cat_L2_41.build_L2_41(frame)
    elif category_id == "L2_42":
        return cat_L2_42.build_L2_42(frame)
    elif category_id == "L2_43":
        return cat_L2_43.build_L2_43(frame)
    elif category_id == "L2_44":
        return cat_L2_44.build_L2_44(frame)
    elif category_id == "L2_45":
        return cat_L2_45.build_L2_45(frame)
    elif category_id == "L2_46":
        return cat_L2_46.build_L2_46(frame)
    elif category_id == "L2_47":
        return cat_L2_47.build_L2_47(frame)
    elif category_id == "L2_48":
        return cat_L2_48.build_L2_48(frame)
    elif category_id == "L2_49":
        return cat_L2_49.build_L2_49(frame)
    elif category_id == "L2_50":
        return cat_L2_50.build_L2_50(frame)
    else:
        raise ValueError(f"Unknown category ID: {category_id}")
