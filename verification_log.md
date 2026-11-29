PASS headline_structures==5: parsed=5 names=['利益点型', '场景型', '数字型', '提问型', '宣言型']
PASS examples_each_2: each row has two non-empty example cells
PASS main_title<=12: parsed=10 over=[]
PASS subtitle<=24: parsed=10 over=[]
PASS social_formats==3: parsed=3
PASS template_and_example_each: pairs=[True, True, True]
PASS short_post<=140: chars=114 post=Northwind Labs met Lumen Works here. One intro bec
PASS video_script_30s: marks=[True, True, True, True]
PASS video_script_~120_chars: spoken CJK=119 (target ~120)
PASS event_variants==3: parsed=['公开活动', '会员专享', '闭门会']
PASS event_five_part_structure: header_parts=True rows=3
PASS closed_door_rule: closed-door row states non-disclosure
PASS event_fail_closed: missing inputs block publish
PASS written_authorization_required: in section 5 only
PASS anonymization_rules>=5: rules in section 5=7
PASS all_fictional: found=5/5
PASS real_brand_hits==0: hits=[]
PASS hashtags<=3: sample tags=['#资源对接', '#会员活动']
PASS press_5w: 5W mapping table
PASS press_fictional_byline: fictional byline
PASS press_800_1200: standalone CJK=939
PASS press_embedded_800_1200: embedded CJK=1172
PASS press_no_absolutives: no advertising-law absolutes in body (meta-lines excluded)
TOTAL 23/23
