from collections import Counter
from pydantic import PrivateAttr
from .base import Component, RequestHandler
from .apiclient import apiclient
from ..model.modelbase import *
from typing import Callable, Set, Dict, Tuple, Union
import typing
from ..model.common import *
from ..model.custom import EffectiveUnitData, ItemType
import json, base64, gzip
from ..db.assetmgr import instance as assetmgr
from ..db.dbmgr import instance as dbmgr
from ..db.database import db
from ..db.models import ItemDatum, TrainingQuestDatum
from ..util.linq import flow
from ..util.logger import instance as logger
from asyncio import Lock

_data_lck = Lock()

class datamgr(BaseModel, Component[apiclient]):
    if not PYDANTIC_V2:
        _container: apiclient = PrivateAttr()

    ready: bool = False
    settings: IniSetting = None
    stamina_full_recovery_time: int = 0
    dungeon_avaliable: bool = False
    resident_info: MonthlyGachaInfo = None
    finishedQuest: Set[int] = set()
    jewel: UserJewel = None
    gold: UserGold = None
    uid: int = 0
    clan: int = 0
    cf: RaceLoginBonusInfo = None
    dungeon_area_id: int = 0
    donation_num: int = 0
    team_level: int = 0
    stamina: int = 0
    missions: List[UserMissionInfo] = None
    growth_unit: Dict[int, GrowthInfo] = None
    unit: Dict[int, UnitData] = None
    unit_love_data: Dict[int, UserChara] = None
    recover_stamina_exec_count: int = 0
    training_quest_count: TrainingQuestCount = None
    training_quest_max_count: TrainingQuestCount = None
    quest_dict: Dict[int, UserQuestInfo] = None
    hatsune_quest_dict: Dict[int, Dict[int, HatsuneUserEventQuest]] = {}
    user_name: str = None
    clan_like_count: int = 0
    user_my_quest: List[UserMyQuest] = None
    inventory: Dict[ItemType, int] = {}
    read_story_ids: List[int] = None
    unlock_story_ids: List[int] = None
    seven_story_list: Dict[int, Dict[int, SevenStoryInfo]] = {}
    mre_story_list: Dict[int, Dict[int, SevenStoryInfo]] = {}
    event_statuses: List[EventStatus] = None
    tower_status: TowerStatus = None
    deck_list: Dict[ePartyType, LoadDeckData] = {}
    campaign_list: List[int] = []
    gacha_point: Dict[int, GachaPointInfo] = None
    dispatch_units: List[UnitDataForClanMember] = None
    event_sub_story: Dict[int, EventSubStory] = None
    user_gold_bank_info: UserBankGoldInfo = None
    ex_equips: Dict[int, ExtraEquipInfo] = {}
    user_redeem_unit: Dict[int, RedeemUnitInfo] = {}
    cleared_byway_quest_id_set: Set[int] = set({})
    return_fes_info_list: List[ReturnFesInfo] = None
    data_time: int = 0
    version: int = 8
    caravan_dishes: typing.Counter[int] = Counter()
    user_clan_battle_ex_equip_restriction: Dict[int, RestrictionExtraEquip] = {}
    talent_quest_area_info: Dict[int, TalentQuestAreaInfo] = {}
    cleared_talent_quest_ids: Dict[int, int] = {}
    princess_knight_info: PrincessKnightInfo = None
    unit_role_list: List[UnitRoleInfo] = []
    cleared_abyss_quests: Set[int] = set()
    abyss_quest_info: Dict[int, AbyssDailyClearCountList] = {}
    alces_appear_story_flag: int = 0
    alces_receive_tutorial_item_flag: int = 0
    unit_role_gacha_exec_count: int = 0

    def __setstate__(self, state):
        if PYDANTIC_V2 and not isinstance(state.get("__pydantic_fields_set__"), set):
            raise ValueError("Incompatible Pydantic client cache")
        super().__setstate__(state)

    @staticmethod
    async def try_update_database(ver: int):
        async with _data_lck:
            if not assetmgr.ver or assetmgr.ver < ver:
                assetmgr.set_version(ver)
            if not dbmgr.ver or dbmgr.ver < assetmgr.ver: 
                await dbmgr.update_db(assetmgr)
                db.update(dbmgr)

    def update_stamina_recover(self):
        max_stamina = db.team_info[self.team_level].max_stamina
        if self.stamina >= max_stamina:
            return
        now = apiclient.time
        remain = max(0, self.stamina_full_recovery_time - now + self.settings.quest.recovery_time - 1) // self.settings.quest.recovery_time
        self.stamina = max_stamina - remain

    def is_heart_piece_campaign(self) -> bool:
        return self.get_heart_piece_campaign_times() > 1

    def is_star_cup_campaign(self) -> bool:
        return self.get_star_cup_campaign_times() > 1

    def is_quest_campaign(self) -> bool:
        return self.is_normal_quest_campaign() or self.is_hard_quest_campaign() or self.is_very_hard_quest_campaign()

    def is_normal_quest_campaign(self) -> bool:
        return self.get_normal_quest_campaign_times() > 1

    def is_hard_quest_campaign(self) -> bool:
        return self.get_hard_quest_campaign_times() > 1

    def is_very_hard_quest_campaign(self) -> bool:
        return self.get_very_hard_quest_campaign_times() > 1

    def is_dungeon_mana_campaign(self) -> bool:
        return self.get_dungeon_mana_campaign_times() > 1

    def is_campaign(self, campaign: str) -> bool:
        campaign_list = {
            "n2": lambda: self.get_normal_quest_campaign_times() == 2,
            "n3": lambda: self.get_normal_quest_campaign_times() == 3,
            "n4及以上": lambda: self.get_normal_quest_campaign_times() >= 4,
            "h2": lambda: self.get_hard_quest_campaign_times() == 2,
            "h3及以上": lambda: self.get_hard_quest_campaign_times() >= 3,
            "vh2": lambda: self.get_very_hard_quest_campaign_times() == 2,
            "vh3及以上": lambda: self.get_very_hard_quest_campaign_times() >= 3,
            "无庆典": lambda: not self.is_quest_campaign(),
            "n庆典": lambda: self.is_normal_quest_campaign(),
            "h庆典": lambda: self.is_hard_quest_campaign(),
            "vh庆典": lambda: self.is_very_hard_quest_campaign(),
            "总是执行": lambda: True,
        }
        if campaign not in campaign_list:
            raise ValueError(f"不支持的庆典查询：{campaign}")
        return campaign_list[campaign]()

    def get_campaign_times(self, condition_func) -> int:
        times = [db.get_campaign_times(campaign_id) for campaign_id in self.campaign_list if condition_func(campaign_id) and db.is_level_effective_scope_in_campaign(self.team_level, campaign_id)]
        if not times:
            return 0
        times = max(times)
        return int(times)

    def get_heart_piece_campaign_times(self) -> int:
        return self.get_campaign_times(db.is_heart_piece_campaign) // 1000

    def get_star_cup_campaign_times(self) -> int:
        return self.get_campaign_times(db.is_star_cup_campaign) // 1000

    def get_normal_quest_campaign_times(self) -> int:
        return self.get_campaign_times(db.is_normal_quest_campaign) // 1000

    def get_hard_quest_campaign_times(self) -> int:
        return self.get_campaign_times(db.is_hard_quest_campaign) // 1000

    def get_very_hard_quest_campaign_times(self) -> int:
        return self.get_campaign_times(db.is_very_hard_quest_campaign) // 1000

    def get_dungeon_mana_campaign_times(self) -> int:
        return self.get_campaign_times(db.is_dungeon_mana_campaign) // 1000

    def get_quest_daily_limit(self, quest: int) -> int:
        """每轮挑战上限，首次挑战和重置后均计入次数庆典。"""
        if db.is_abyss_quest(quest):
            return self.settings.abyss.daily_clear_limit_count
        if db.is_talent_quest(quest):
            base = self.settings.talent_quest.daily_clear_limit_count
            category = eCampaignCategory.CHALLENGE_NUM_TALENT_QUEST
        else:
            base = db.quest_info[quest].daily_limit
            if db.is_hard_quest(quest):
                category = eCampaignCategory.CHALLENGE_NUM_HARD
            elif db.is_very_hard_quest(quest):
                category = eCampaignCategory.CHALLENGE_NUM_VERY_HARD
            else:
                return base

        # 次数庆典的 value 是追加次数，直接使用原值。
        return base + self.get_campaign_times(
            lambda cid: db.campaign_schedule[cid].campaign_category == category
            and db.is_quest_effective_scope_in_campaign(quest, cid)
        )

    def get_quest_stamina_half_campaign_times(self, quest: int) -> int:
        func = lambda campaign_id: \
            (
            db.is_normal_quest(quest) and db.is_normal_quest_stamina_half_campaign(campaign_id) 
            or db.is_hard_quest(quest) and db.is_hard_quest_stamina_half_campaign(campaign_id) 
            or db.is_very_hard_quest(quest) and db.is_very_hard_quest_stamina_half_campaign(campaign_id) 
            or db.is_heart_piece_quest(quest) and db.is_heart_piece_stamina_half_campaign(campaign_id) 
            or db.is_star_cup_quest(quest) and db.is_star_cup_stamina_half_campaign(campaign_id) 
            or db.is_hatsune_normal_quest(quest) and db.is_hatsune_normal_quest_stamina_half_campaign(campaign_id) 
            or db.is_hatsune_hard_quest(quest) and db.is_hatsune_hard_quest_stamina_half_campaign(campaign_id) 
            or db.is_shiori_normal_quest(quest) and db.is_shiori_normal_quest_stamina_half_campaign(campaign_id) 
            or db.is_shiori_hard_quest(quest) and db.is_shiori_hard_quest_stamina_half_campaign(campaign_id)
            ) \
            and db.is_quest_effective_scope_in_campaign(quest, campaign_id)
        return self.get_campaign_times(func)

    def prepare_kana_pure_memory(self, unit_id: int, num: int) -> typing.Counter[ItemType]:
        ret = Counter()
        kana = db.unit_data[unit_id].kana
        for kana_id in db.unit_kana_ids[kana]:
            if kana_id in db.unit_to_pure_memory:
                token = db.unit_to_pure_memory[kana_id]
                cnt = min(num, self.get_inventory(token))
                ret[token] += cnt
                num -= cnt
        if num > 0:
            return Counter()
        return ret

    def get_unique_equip_material_demand(self, equip_slot:int, unit_id: int, token: ItemType, target_rank: int = -1) -> int:
        start_rank = self.unit[unit_id].unique_equip_slot[0].rank if unit_id in self.unit and self.unit[unit_id].unique_equip_slot else 0
        demand = db.get_unique_equip_material_demand(unit_id, equip_slot, start_rank, db.unique_equipment_max_rank[equip_slot] if target_rank == -1 else target_rank)
        return demand.get(token, 0)

    def get_unit_eqiup_demand(self, unit_id: int, grow_parameter_list: Union[None, GrowthParameterList] = None) -> typing.Counter[ItemType]:
        unit = self.unit[unit_id]
        unit_id = unit.id
        rank = unit.promotion_level
        equip_slot = [equip.is_slot for equip in unit.equip_slot]
        if grow_parameter_list:
            rank = max(unit.promotion_level, grow_parameter_list.promotion_level)
            if unit.promotion_level == grow_parameter_list.promotion_level:
                slot_num = sum(equip.is_slot for equip in unit.equip_slot)
                free_num = sum(getattr(grow_parameter_list, f"equipment_{i+1}") is not None for i in range(len(unit.equip_slot)))
                left_num = max(0, free_num - slot_num)
                for i in [6, 4, 2, 5, 3, 1]:
                    if left_num <= 0:
                        break
                    if not equip_slot[i-1] and getattr(grow_parameter_list, f"equipment_{i}") is not None:
                        equip_slot[i-1] = True
                        left_num -= 1
            elif unit.promotion_level < grow_parameter_list.promotion_level:
                equip_slot = [False if getattr(grow_parameter_list, f"equipment_{i+1}") is None else True for i in range(len(unit.equip_slot))]

        equips = db.get_rank_promote_equip_demand(unit_id, rank, equip_slot, db.equip_max_rank, db.equip_max_rank_equip_slot)
        equip_demand, mana = db.craft_equip(equips)
        return equip_demand

    def get_exceed_level_unit_demand(self, unit_id: int, token: ItemType) -> int:
        if unit_id in self.unit and self.unit[unit_id].exceed_stage:
            return 0
        if unit_id not in db.exceed_level_unit_required: # 怎么还没有环奈
            return 0
        return db.exceed_level_unit_required[unit_id].consume_num_1 # 1 memory 2 ring

    def get_rarity_memory_demand(self, unit_id: int, token: ItemType, rarity_slot_num: int, target_rarity: int = 999) -> int:
        rarity = -1
        if unit_id in self.unit:
            unit_data = self.unit[unit_id]
            rarity = unit_data.unit_rarity
            if unit_data.unlock_rarity_6_item and getattr(unit_data.unlock_rarity_6_item, f"slot_{rarity_slot_num}"):
                rarity = 6
        return db.get_rarity_memory_demand(unit_id, rarity, target_rarity, token)

    def get_library_unit_data(self) -> List:
        result = []
        for unit in self.unit.values():
            if unit.id == 170101 or unit.id == 170201: # 竟然没有春环
                continue
            equip_slot = ""
            for equip in unit.equip_slot:
                equip_slot += "1" if equip.is_slot else "0"
            result.append({ 
                "e": equip_slot,
                "p": unit.promotion_level,
                "r": str(unit.unit_rarity),
                "u": hex(unit.id // 100)[2:],
                "t": f"{db.equip_max_rank}.{db.equip_max_rank_equip_num}",
                "q": str(db.unique_equip_rank[1][unit.unique_equip_slot[0].rank].enhance_level) if unit.unique_equip_slot and unit.unique_equip_slot[0].rank > 0 else "0",
                "b": "true" if unit.exceed_stage else "false",
                "f": False
            })
        return result

    def get_library_equip_data(self) -> List:
        result = []
        candidate = [item for item in db.inventory_name if db.is_equip(item) and item not in db.equip_craft] + [db.xinsui]
        for equip in candidate:
            result.append({
                "c": hex(self.get_inventory(equip))[2:],
                "e": hex(equip[1])[2:],
                "a": "1",
            })
        return result

    def get_library_memory_data(self) -> List:
        result = []
        for memory_id, unit_id in db.memory_to_unit.items():
            if unit_id == 170101 or unit_id == 170201:
                continue
            result.append({
                "c": hex(self.get_inventory((eInventoryType.Item, memory_id)))[2:],
                "u": hex(unit_id)[2:],
            })

        return result

    def get_library_import_data(self) -> str:
        result = []
        result.append(self.get_library_unit_data()) 
        result.append(self.get_library_equip_data())
        result.append(self.get_library_memory_data())
        json_str = json.dumps(result)
        compressed_data = gzip.compress(json_str.encode('utf-8'))
        encoded_data = base64.b64encode(compressed_data).decode('utf-8')
        return encoded_data

    @staticmethod
    def _weight_mapper(cnt: int) -> float:
        return max(0, cnt) + max(0, cnt + 300) * .1 + max(0, cnt + 600) * .01 + max(0, cnt + 900) * .001

    def get_ex_quest_weght(self, require_equip: typing.Counter[ItemType]) -> Dict[int, float]: 
        return (
            flow(db.travel_quest_data.items())
            .to_dict(lambda x: x[0], lambda x:
                flow(x[1].get_rewards())
                .select(lambda y: require_equip.get(y.reward_item, 0))
                .sum() 
            )
        )

    def get_quest_weght(self, require_equip: typing.Counter[ItemType]) -> Dict[int, float]: 
        return (
            flow(db.normal_quest_rewards.items())
            .to_dict(lambda x: x[0], lambda x:
                flow(x[1].items())
                .select(lambda y: datamgr._weight_mapper(require_equip.get(y[0], 0)) * y[1])
                .sum() + 
                (1000000 if x[1] and flow(x[1].items())
                .select(lambda y: require_equip.get(y[0], 0))
                .max() > 0 else 0)
            )
        )

    def get_equip_demand(self, start_rank: Union[None, int] = None, like_unit_only: bool = False, grow_parameter_list: Union[None, GrowthParameterList] = None) -> typing.Counter[ItemType]:
        cnt: typing.Counter[ItemType] = Counter()
        for unit_id in self.unit:
            if start_rank and self.unit[unit_id].promotion_level < start_rank:
                continue
            if like_unit_only and not self.unit[unit_id].favorite_flag:
                continue
            need = self.get_unit_eqiup_demand(unit_id, grow_parameter_list)
            if need:
                cnt += need
        return cnt 

    def get_equip_demand2(self, unit_list: List[int], grow_parameter_list: Union[None, GrowthParameterList] = None) -> typing.Counter[ItemType]:
        cnt: typing.Counter[ItemType] = Counter()
        for unit_id in unit_list:
            if unit_id not in self.unit:
                continue
            need = self.get_unit_eqiup_demand(unit_id, grow_parameter_list)
            if need:
                cnt += need
        return cnt 

    def get_demand_gap(self, required: typing.Counter[ItemType], filter: Callable[[ItemType], bool] = lambda x: True) -> typing.Counter[ItemType]:
        all = set(self.inventory) | set(required)
        demand = Counter({token: required[token] - self.get_inventory(token) for token in all if filter(token)})
        return demand

    def get_equip_demand2_gap(self, unit_list: List[int],  grow_parameter_list: Union[GrowthParameterList, None] = None) -> typing.Counter[ItemType]:
        demand = self.get_equip_demand2(unit_list, grow_parameter_list)
        gap = self.get_demand_gap(demand, lambda x: db.is_equip(x, uncraftable_only=True))
        return gap

    def get_equip_demand_gap(self, start_rank: Union[None, int] = None, like_unit_only: bool = False, grow_parameter_list: Union[GrowthParameterList, None] = None) -> typing.Counter[ItemType]:
        demand = self.get_equip_demand(start_rank, like_unit_only, grow_parameter_list)
        gap = self.get_demand_gap(demand, lambda x: db.is_equip(x, uncraftable_only=True))
        return gap

    def get_unit_memory_demand(self, unit_id: int, target_rarity: int = 999, target_unique_rank: int = -1, exceed_level: bool = True, to_max_demand: bool = True) -> int:
        memory_id = db.unit_to_memory[unit_id]
        token = (eInventoryType.Item, memory_id)
        need = self.get_rarity_memory_demand(unit_id, token, 2, target_rarity) + self.get_unique_equip_memory_demand(unit_id, token, target_unique_rank) + self.get_exceed_level_unit_demand(unit_id, token) * exceed_level + (370 - db.unique_equipment_max_level[1]) // 10 * 5 * to_max_demand * (unit_id in db.unit_unique_equip[1])

        return need

    def get_memory_demand(self) -> typing.Counter[ItemType]:
        result: typing.Counter[ItemType] = Counter()
        for memory_id, unit_id in db.memory_to_unit.items():
            token = (eInventoryType.Item, memory_id)
            if token not in db.inventory_name or unit_id not in db.unit_data: # 未来角色
                continue

            need = self.get_unit_memory_demand(unit_id)
            result[token] += need

        return result

    def get_pure_memory_demand(self) -> typing.Counter[ItemType]:
        result: typing.Counter[ItemType] = Counter()
        for token, unit_id in db.pure_memory_to_unit.items():
            if token not in db.inventory_name or unit_id not in db.unit_data: # 未来角色
                continue

            need = self.get_rarity_memory_demand(unit_id, token, 1)
            result[token] += need

        return result

    def get_memory_demand_gap(self) -> typing.Counter[ItemType]: # need -- >0
        demand = self.get_memory_demand()
        gap = self.get_demand_gap(demand, lambda x: db.is_unit_memory(x))
        return gap

    def get_pure_memory_demand_gap(self) -> typing.Counter[ItemType]: # need -- >0
        demand = self.get_pure_memory_demand()
        gap = self.get_demand_gap(demand, lambda x: db.is_unit_pure_memory(x))
        return gap

    def get_clan_ex_equip_demand(self, start_rank: Union[None, int] = None, like_unit_only: bool = False) -> typing.Counter[ItemType]:
        ex_type: typing.Counter[int] = Counter()
        for unit_id in self.unit:
            if like_unit_only and not self.unit[unit_id].favorite_flag:
                continue
            if start_rank and self.unit[unit_id].promotion_level < start_rank:
                continue
            ex_type[db.unit_ex_equipment_slot[unit_id].slot_category_1] += 1
            ex_type[db.unit_ex_equipment_slot[unit_id].slot_category_2] += 1
            ex_type[db.unit_ex_equipment_slot[unit_id].slot_category_3] += 1
        result: typing.Counter[ItemType] = Counter({
            (eInventoryType.ExtraEquip, db.ex_equipment_type_to_clan_battle_ex[ex]): cnt 
                for ex, cnt in ex_type.items()
        })
        return result

    def get_clan_ex_equip_gap(self, start_rank: Union[None, int] = None, like_unit_only: bool = False) -> typing.Counter[ItemType]:
        demand = self.get_clan_ex_equip_demand(start_rank, like_unit_only)
        gap = self.get_demand_gap(demand, lambda x: db.is_clan_ex_equip(x))
        return gap

    def get_suixin_demand(self) -> Tuple[List[Tuple[ItemType, int]], int]:
        cnt = 0
        result: List[Tuple[ItemType, int]] = []
        for unit_id in self.unit:
            token = (eInventoryType.Unit, unit_id)
            need = self.get_unique_equip_material_demand(1, unit_id, db.xinsui)
            if need:
                cnt += need
                result.append((token, need))
        return result, cnt

    def get_xingqiubei_demand(self) -> int:
        return sum(
            self.get_rarity_memory_demand(unit_id, db.xingqiubei, 2)
            for unit_id in self.unit
        )

    def get_unique_equip_memory_demand(self, unit_id: int, token: ItemType, target_rank: int = -1) -> int:
        return self.get_unique_equip_material_demand(1, unit_id, token, target_rank)

    def get_max_quest(self, quests: Dict[int, TrainingQuestDatum], sweep_available = False) -> int:
        now = apiclient.datetime
        return (
            flow(quests.keys())
            .where(lambda x: now >= db.parse_time(quests[x].start_time) and 
                   (not sweep_available or 
                   (quests[x].quest_id in self.quest_dict and self.quest_dict[x].clear_flg == 3)))
            .max()
        )

    def get_max_quest_exp(self, sweep_available = False) -> int:
        return self.get_max_quest(db.training_quest_exp, sweep_available)

    def get_max_quest_mana(self, sweep_available = False) -> int:
        return self.get_max_quest(db.training_quest_mana, sweep_available)

    def get_demand(self, need_point: int, items: List[ItemDatum], need_point_limit: int) -> typing.Counter[ItemType]: # not enough return empty counter
        from ..util.ilp_solver import ilp_solver
        ub = [self.get_inventory((eInventoryType.Item, item.item_id)) for item in items]
        effect = [item.value for item in items]
        ok, ret = ilp_solver(ub, need_point, need_point_limit, effect)
        if not ok:
            return Counter()
        return Counter({(eInventoryType.Item, items[i].item_id): ret[i] for i in range(len(items)) if ret[i]})

    def get_level_up_exp_potion_demand(self, exp_demand: int, exp_demand_limit: int = -1) -> typing.Counter[ItemType]: 
        return self.get_demand(exp_demand, db.exp_potion, exp_demand_limit)

    def get_love_up_cake_demand(self, love_demand: int, love_demand_limit :int = -1) -> typing.Counter[ItemType]:
        return self.get_demand(love_demand, db.love_cake, love_demand_limit)

    def get_equip_enhance_stone_demand(self, enhance_pt: int, enhance_pt_limit: int = -1) -> typing.Counter[ItemType]:
        return self.get_demand(enhance_pt, db.equip_enhance_stone, enhance_pt_limit)

    def get_mana(self, include_bank: bool = False) -> int:
        mana = self.gold.gold_id_free + self.gold.gold_id_pay + (self.user_gold_bank_info.bank_gold if include_bank and self.user_gold_bank_info else 0)
        return mana

    def get_synchro_effective_data(self) -> List[EffectiveUnitData]:
        ret: Dict[int, EffectiveUnitData] = {}
        for unit_id in self.unit:
            unit = self.unit[unit_id]
            if unit.promotion_level < 7:
                continue
            if unit_id in ret:
                effective_data = ret[unit_id]
            else:
                effective_data = EffectiveUnitData()
                effective_data.unit_id = unit_id
                ret[unit_id] = effective_data
            level = min(
                unit.unit_level, 
                flow(unit.union_burst + unit.main_skill + unit.ex_skill).select(lambda x: x.skill_level).min(),
            )
            effective_data.unit_lv = level
            effective_data.rank = unit.promotion_level
            effective_data.equip_num = sum(equip.is_slot for equip in unit.equip_slot)
            effective_data.equip_enhance_num = sum(equip.enhancement_level == db.get_equip_max_star(equip.id) for equip in unit.equip_slot if equip.is_slot and db.equip_data[equip.id].promotion_level > 2)

        for unit in self.growth_unit:
            if self.growth_unit[unit].growth_parameter_list and self.growth_unit[unit].growth_parameter_list.growth_id_list:
                growth_ids = list(set(self.growth_unit[unit].growth_parameter_list.growth_id_list) & set(db.growth_parameter.keys())) 
                for growth_id in growth_ids:
                    growth_limit = db.growth_parameter[growth_id]
                    effective_data = ret.get(unit, EffectiveUnitData(unit_id=unit))
                    level = min(
                        growth_limit.unit_level,
                        growth_limit.skill_level,
                    )
                    effective_data.unit_lv = max(effective_data.unit_lv, level)
                    effective_data.rank = max(effective_data.rank, growth_limit.promotion_level)
                    effective_data.equip_num = max(effective_data.equip_num, sum(1 for i in range(6) if getattr(growth_limit, f"equipment_{i+1}") >= 0))
                    effective_data.equip_enhance_num = max(effective_data.equip_enhance_num, sum(1 for i in range(6) if getattr(growth_limit, f"equipment_{i+1}") == 5))

        return list(ret.values())

    def get_synchro_parameter(self) -> GrowthParameterList:
        ret = GrowthParameterList()

        effective_data = self.get_synchro_effective_data()
        effective_data.sort(key=lambda x: x.unit_lv, reverse=True)
        if len(effective_data) >= self.settings.synchro.level_threshold_unit_num:
            ret.unit_level = ret.skill_level = effective_data[self.settings.synchro.level_threshold_unit_num - 1].unit_lv

        effective_data.sort(key=lambda x: (x.rank, x.equip_num), reverse=True)

        equip_slot_num = 0
        if len(effective_data) >= self.settings.synchro.rank_threshold_unit_num:
            ret.promotion_level = effective_data[self.settings.synchro.rank_threshold_unit_num - 1].rank
            equip_slot_num = effective_data[self.settings.synchro.rank_threshold_unit_num - 1].equip_num

        effective_data.sort(key=lambda x: (x.rank, x.equip_enhance_num), reverse=True)

        if len(effective_data) >= self.settings.synchro.rank_threshold_unit_num:
            max_enhance_num = effective_data[self.settings.synchro.rank_threshold_unit_num - 1].equip_enhance_num

            for i, j in zip(range(1, 6 + 1), [6, 4, 2, 5, 3, 1]):
                if i > equip_slot_num:
                    break
                max_star = 5 if i <= max_enhance_num else 0
                setattr(ret, f"equipment_{j}", max_star)

        return ret

    def update_inventory(self, item: InventoryInfo):
        token = (item.type, item.id)
        if token == db.mana:
            if item.stock is not None:
                self.gold.gold_id_free = item.stock
            else:
                gained = item.received if item.received is not None else item.count
                if gained is None:
                    logger.warning('Unhandled mana inventory update: %s', item)
                elif self.gold and self.gold.gold_id_free is not None:
                    self.gold.gold_id_free += gained
                else:
                    logger.warning('Skipped mana inventory increment because current stock is None: %s', item)
        elif token == db.jewel:
            if item.stock is not None:
                self.jewel.free_jewel = item.stock
            else:
                gained = item.received if item.received is not None else item.count
                if gained is None:
                    logger.warning('Unhandled jewel inventory update: %s', item)
                elif self.jewel and self.jewel.free_jewel is not None:
                    self.jewel.free_jewel += gained
                else:
                    logger.warning('Skipped jewel inventory increment because current stock is None: %s', item)
        elif item.type == eInventoryType.Unit:
            self.unit[item.id] = item.unit_data
            if item.id not in self.unit_love_data:
                unit_id = item.id // 100
                self.unit_love_data[unit_id] = UserChara()
                self.unit_love_data[unit_id].chara_id = unit_id
                self.unit_love_data[unit_id].chara_love = 0
                self.unit_love_data[unit_id].love_level = 0
        elif item.type == eInventoryType.ExtraEquip:
            if item.ex_equip is not None:
                self.ex_equips[item.ex_equip.serial_id] = item.ex_equip
            elif item.stock is None and (item.received is not None or item.count is not None):
                pass  # EX装备满仓进礼物箱或自动分解时不返回ex_equip实例
            else:
                logger.warning('Unhandled ExtraEquip inventory update: %s', item)
        elif item.type == eInventoryType.CaravanDish:
            if item.stock is not None:
                self.caravan_dishes[item.id] = item.stock
            elif item.received is not None:
                self.caravan_dishes[item.id] += item.received
            elif item.count is not None:
                self.caravan_dishes[item.id] += item.count
            else:
                logger.warning('Unhandled CaravanDish inventory update: %s', item)
        else:
            if item.stock is not None:
                self.inventory[token] = item.stock
            else:
                gained = item.received if item.received is not None else item.count
                current = self.get_inventory(token)
                if gained is None:
                    logger.warning('Unhandled inventory update: %s', item)
                elif current is not None:
                    self.set_inventory(token, current + gained)
                else:
                    logger.warning('Skipped inventory increment because current stock is None: %s', item)

    def recover_max_time(self, quest: int) -> int:
        if db.is_normal_quest(quest):
            return 0
        elif db.is_hard_quest(quest):
            return self.settings.recover_challenge_count.recovery_max_count
        elif db.is_very_hard_quest(quest):
            return self.settings.very_hard_recover_challenge_count.recovery_max_count
        elif db.is_heart_piece_quest(quest):
            return self.settings.equip_recover_challenge_count.recovery_max_count
        elif db.is_star_cup_quest(quest):
            return self.settings.high_rarity_equip_recover_challenge_count.recovery_max_count
        elif db.is_talent_quest(quest):
            return self.settings.talent_quest.recovery_max_count
        else: # hatsune, shiori 0
            return self.settings.hatsune_recover_challenge_count.recovery_max_count

    def filter_inventory(self, filter: Callable) -> List[ItemType]:
        return [item for item in self.inventory if filter(item) and self.inventory[item] > 0]

    def get_inventory(self, item: ItemType) -> int:
        if item == db.zmana:
            return self.gold.gold_id_free + self.gold.gold_id_pay
        elif item == db.mana:
            return self.gold.gold_id_free + self.gold.gold_id_pay
        elif item == db.jewel:
            return self.jewel.free_jewel + self.jewel.jewel
        else:
            return self.inventory.get(item, 0)

    def set_inventory(self, item: ItemType, value: int):
        self.inventory[item] = value

    def get_shop_gold(self, shop_id: int) -> int:
        if shop_id == eSystemId.NORMAL_SHOP: # 正常商店
            return self.gold.gold_id_free + self.gold.gold_id_pay
        if shop_id == eSystemId.LIMITED_SHOP: # 限定商店
            return self.gold.gold_id_free + self.gold.gold_id_pay
        elif shop_id == eSystemId.EXPEDITION_SHOP: # 地下城店
            return self.get_inventory((eInventoryType.Item, 90002))
        elif shop_id == eSystemId.ARENA_SHOP: # jjc店
            return self.get_inventory((eInventoryType.Item, 90003))
        elif shop_id == eSystemId.GRAND_ARENA_SHOP: # pjjc店
            return self.get_inventory((eInventoryType.Item, 90004))
        elif shop_id == eSystemId.MEMORY_PIECE_SHOP: # 女神店
            return self.get_inventory((eInventoryType.Item, 90005))
        elif shop_id == eSystemId.CLAN_BATTLE_SHOP: # 会战店
            return self.get_inventory((eInventoryType.Item, 90006))
        elif shop_id == eSystemId.GOLD_SHOP: # 小屋商店
            return self.get_inventory((eInventoryType.Item, 90007))
        elif shop_id == eSystemId.COUNTER_STOP_SHOP: # 大师店
            return self.get_inventory((eInventoryType.Item, 90008))
        elif shop_id == eSystemId.EX_EQUIPMENT_WEAPON_SHOP: # EX武器店
            return self.get_inventory((eInventoryType.Item, 90009))
        elif shop_id == eSystemId.EX_EQUIPMENT_ARMOR_SHOP: # EX防具店
            return self.get_inventory((eInventoryType.Item, 90010))
        elif shop_id == eSystemId.EX_EQUIPMENT_ACCESSORY_SHOP: # EX饰品店
            return self.get_inventory((eInventoryType.Item, 90011))
        elif shop_id == eSystemId.CONNECT_SHOP: # 连结商店
            return self.get_inventory((eInventoryType.Item, 90012))
        else:
            raise ValueError(f"未知的商店{shop_id}")

    def is_empty_deck(self, party_type: ePartyType):
        return all(value == 0 for key, value in vars(self.deck_list[party_type]).items() if key.startswith('unit_id'))

    def is_mission_finished(self, system_id: int):
        return len(list(
            flow(self.missions)
            .where(lambda x: 
                   db.is_daily_mission(x.mission_id) and
                   x.mission_status != eMissionStatusType.NoClear and 
                   db.daily_mission_data[x.mission_id].system_id == system_id)
        )) != 0

    def get_not_enough_item(self, demand: typing.Counter[ItemType]) -> typing.Counter[ItemType]:
        bad = Counter({item: cnt - self.get_inventory(item) for item, cnt in demand.items() if cnt > self.get_inventory(item)})
        return bad

    def get_unit_power(self, unit_id: int) -> int:
        power = db.calc_unit_power(self.unit[unit_id], set(self.read_story_ids), self.ex_equips)
        return int(power + 0.5)

    def is_quest_cleared(self, quest: int) -> bool:
        return quest in self.quest_dict and self.quest_dict[quest].result_type == eMissionStatusType.AlreadyReceive

    def is_quest_sweepable(self, quest: int) -> bool:
        return quest in self.quest_dict and self.quest_dict[quest].clear_flg == 3

    def get_talent_quest_single(self, talent_id: int) -> str:
        max_quest_id = self.cleared_talent_quest_ids.get(talent_id, 0)
        quest = "0-0" if max_quest_id == 0 else f"{db.quest_name[max_quest_id][4:]}"
        return quest

    def get_talent_quest_info(self) -> str:
        msg = []
        for talent_id in sorted([area.talent_id for area in db.talent_quest_area_data.values()]):
            talent_name = db.talents[talent_id].talent_name 
            msg.append(f"{talent_name}{self.get_talent_quest_single(talent_id)}")
        return "/".join(msg)

    def get_talent_level_single(self, talent_info: TalentLevelInfo) -> str:
        material = db.talent_level_material[talent_info.talent_id]
        cur_point = talent_info.total_point
        up_point = talent_info.total_point + self.get_inventory((material.reward_type, material.item_id)) * material.point
        cur_level = db.get_talent_level(cur_point)
        nxt_level = db.get_talent_level(up_point)
        info = f"{cur_level}"
        if cur_level != nxt_level: 
            info += f"→{nxt_level}"
        return info

    def get_talent_level_info(self) -> str:
        msg = []
        for talent_info in self.princess_knight_info.talent_level_info_list:
            msg.append(f"{db.talents[talent_info.talent_id].talent_name}{self.get_talent_level_single(talent_info)}")
        return "/".join(msg)

    def build_current_role_mastery_states(
        self,
        catalog: typing.Optional[Dict[str, typing.Any]] = None,
    ) -> Dict[Tuple[int, int], Tuple[int, int]]:
        catalog = catalog or db.unit_role_mastery_catalog
        states = {
            node_key: (0, -1)
            for node_key in catalog["nodes"]
        }
        for role_info in self.unit_role_list or []:
            role_id = role_info.unit_role_id or 0
            slot_states = (
                (1, role_info.slot_level_1, role_info.enhance_level_1),
                (2, role_info.slot_level_2, role_info.enhance_level_2),
                (3, role_info.slot_level_3, role_info.enhance_level_3),
                (4, role_info.slot_level_4, role_info.enhance_level_4),
            )
            for slot_id, slot_level, enhance_level in slot_states:
                node_key = (role_id, slot_id)
                if node_key not in states:
                    continue
                slot_level = slot_level or 0
                enhance_level = -1 if enhance_level is None else enhance_level
                states[node_key] = (
                    (0, -1)
                    if slot_level <= 0 or enhance_level < 0
                    else (slot_level, enhance_level)
                )
        return states

    def get_role_mastery_demand(
        self,
        node: Dict[str, typing.Any],
        current_state: Tuple[int, int],
        target_state: Tuple[int, int],
    ) -> typing.Counter[ItemType]:
        demand: typing.Counter[ItemType] = Counter()
        if current_state >= target_state:
            return demand

        for state, cost in node["state_costs"].items():
            if current_state < state <= target_state:
                material_tier = (
                    state[0] - 1
                    if state[0] > 1 and state[1] == 0
                    else state[0]
                )
                token = (
                    eInventoryType.Item,
                    node["material_item_ids"][material_tier],
                )
                demand[token] += cost
        return demand

    @staticmethod
    def _consume_role_mastery_exact(
        stock: typing.Counter[ItemType],
        material_item_ids: Dict[int, int],
        tier: int,
        amount: int,
        convert_rates: typing.Sequence[int],
    ) -> bool:
        if amount <= 0:
            return True

        snapshot = stock.copy()
        token = (eInventoryType.Item, material_item_ids[tier])
        direct = min(stock[token], amount)
        stock[token] -= direct
        remaining = amount - direct
        if remaining == 0:
            return True
        if tier <= 1:
            stock.clear()
            stock.update(snapshot)
            return False

        lower_amount = remaining * convert_rates[tier - 2]
        if datamgr._consume_role_mastery_exact(
            stock,
            material_item_ids,
            tier - 1,
            lower_amount,
            convert_rates,
        ):
            return True

        stock.clear()
        stock.update(snapshot)
        return False

    @staticmethod
    def _consume_role_mastery_up_to(
        stock: typing.Counter[ItemType],
        material_item_ids: Dict[int, int],
        tier: int,
        amount: int,
        convert_rates: typing.Sequence[int],
    ) -> int:
        token = (eInventoryType.Item, material_item_ids[tier])
        direct = min(stock[token], amount)
        stock[token] -= direct
        remaining = amount - direct
        if tier <= 1:
            return remaining

        while remaining > 0:
            if not datamgr._consume_role_mastery_exact(
                stock,
                material_item_ids,
                tier - 1,
                convert_rates[tier - 2],
                convert_rates,
            ):
                break
            remaining -= 1
        return remaining

    def get_role_mastery_demand_gap(
        self,
        demand: typing.Counter[ItemType],
        inventory: typing.Counter[ItemType],
        material_item_ids: Dict[int, int],
        convert_rates: typing.Sequence[int],
    ) -> Tuple[
        typing.Counter[ItemType],
        typing.Counter[ItemType],
    ]:
        remaining_inventory = inventory.copy()
        item_tiers = {
            (eInventoryType.Item, item_id): tier
            for tier, item_id in material_item_ids.items()
        }
        gap: typing.Counter[ItemType] = Counter()
        for token, amount in sorted(
            demand.items(),
            key=lambda item: item_tiers[item[0]],
        ):
            tier = item_tiers[token]
            unmet = self._consume_role_mastery_up_to(
                remaining_inventory,
                material_item_ids,
                tier,
                amount,
                convert_rates,
            )
            if unmet:
                gap[token] += unmet
        return remaining_inventory, gap

    def calculate_role_mastery_requirements(
        self,
        targets: typing.Sequence[Dict[str, typing.Any]],
        catalog: typing.Optional[Dict[str, typing.Any]] = None,
    ) -> List[Dict[str, typing.Any]]:
        catalog = catalog or db.unit_role_mastery_catalog
        material_tiers = {
            tier
            for node in catalog["nodes"].values()
            for tier in node["material_item_ids"]
        }
        max_tier = max(
            material_tiers | set(catalog["universal_item_ids"]),
            default=0,
        )
        if not self.settings or not self.settings.unit_role:
            raise ValueError("账号数据缺少职能强化设置")
        convert_rates = tuple(
            int(rate)
            for rate in (self.settings.unit_role.mastery_convert_rate_list or [])
        )
        if len(convert_rates) < max(0, max_tier - 1):
            raise ValueError(f"精通材料合成比例不足，需要至少{max_tier - 1}项")
        if any(rate <= 0 for rate in convert_rates[:max_tier - 1]):
            raise ValueError("精通材料合成比例必须为正整数")

        simulated_states = self.build_current_role_mastery_states(catalog)
        role_mastery_item_ids = {
            item_id
            for node in catalog["nodes"].values()
            for item_id in node["material_item_ids"].values()
        } | set(catalog["universal_item_ids"].values())
        simulated_inventory: typing.Counter[ItemType] = Counter({
            (eInventoryType.Item, item_id): max(
                0,
                self.get_inventory((eInventoryType.Item, item_id)),
            )
            for item_id in role_mastery_item_ids
        })
        universal_item_ids = catalog["universal_item_ids"]
        universal_item_tiers = {
            (eInventoryType.Item, item_id): tier
            for tier, item_id in universal_item_ids.items()
        }
        cumulative_missing: typing.Counter[int] = Counter()
        results: List[Dict[str, typing.Any]] = []

        for target in targets:
            missing_before = cumulative_missing.copy()
            target_state = target["state"]
            for slot_id in target["slot_ids"]:
                node_key = (target["role_id"], slot_id)
                node = catalog["nodes"][node_key]
                current_state = simulated_states[node_key]
                demand = self.get_role_mastery_demand(
                    node,
                    current_state,
                    target_state,
                )
                simulated_inventory, dedicated_gap = (
                    self.get_role_mastery_demand_gap(
                        demand,
                        simulated_inventory,
                        node["material_item_ids"],
                        convert_rates,
                    )
                )
                node_item_tiers = {
                    (eInventoryType.Item, item_id): tier
                    for tier, item_id in node["material_item_ids"].items()
                }
                universal_demand: typing.Counter[ItemType] = Counter({
                    (
                        eInventoryType.Item,
                        universal_item_ids[node_item_tiers[token]],
                    ): amount
                    for token, amount in dedicated_gap.items()
                })
                simulated_inventory, universal_gap = (
                    self.get_role_mastery_demand_gap(
                        universal_demand,
                        simulated_inventory,
                        universal_item_ids,
                        convert_rates,
                    )
                )
                cumulative_missing += Counter({
                    universal_item_tiers[token]: amount
                    for token, amount in universal_gap.items()
                })
                if current_state < target_state:
                    simulated_states[node_key] = target_state

            newly_missing = cumulative_missing - missing_before
            results.append({
                "target": target,
                "satisfied": not cumulative_missing,
                "newly_missing": dict(sorted(newly_missing.items())),
                "cumulative_missing": dict(sorted(cumulative_missing.items())),
            })
        return results

    def get_role_level_single(self, role_info : UnitRoleInfo) -> str:
        slots = []
        for i in range(1, 5):
            lvl = getattr(role_info, f"slot_level_{i}", 0)
            enh = getattr(role_info, f"enhance_level_{i}", -1)
            slots.append("-" if enh == -1 else f"{lvl}-{enh}")
        return '/'.join(slots)

    def get_role_level_info(self) -> str:
        msg = []
        for role_info in self.unit_role_list:
            msg.append(f"{db.unit_role_type[role_info.unit_role_id].unit_role_name}{self.get_role_level_single(role_info)}")
        return "\n".join(msg)

    def get_talent_skill_info(self) -> str:
        page = 0 if not self.princess_knight_info.talent_skill_last_enhanced_page_node_list else db.talent_skill_node[self.princess_knight_info.talent_skill_last_enhanced_page_node_list[0].node_id].page_num
        joined_nodes = flow(self.princess_knight_info.talent_skill_last_enhanced_page_node_list) \
                        .where(lambda x: db.talent_skill_node[x.node_id].is_joined_node()) \
                        .to_list()
        max_joined_node = max(joined_nodes, key=lambda x: x.node_id, default=TalentSkillNodeInfo(node_id=1))
        joined_node_after = flow(self.princess_knight_info.talent_skill_last_enhanced_page_node_list) \
                            .where(lambda x: x.node_id > max_joined_node.node_id) \
                            .group_by(lambda x: db.talent_skill_node[x.node_id].pos_x) \
                            .to_dict(lambda g: g.key, lambda g: g.to_list())
        joined_node_after_max = {pos: max(nodes, key=lambda x: x.node_id) for pos, nodes in joined_node_after.items()}

        prefix = f"第{page}页 第{len(joined_nodes)}合流"
        msg = []
        if not joined_node_after and joined_nodes:
            prefix += f"[{max_joined_node.enhance_level}级]"
        elif joined_node_after:
            for pos, nodes in joined_node_after.items():
                msg.append(f"{db.talent_skill_node[nodes[0].node_id].pos()}{len(nodes)}[{joined_node_after_max[pos].enhance_level}级]")

        info = prefix + " " + "/".join(msg)
        info += f"(余{self.get_inventory(db.xinyou)})"
        return info

    def get_master_skill_info(self) -> str:
        cur_node_id = self.princess_knight_info.team_skill_latest_node.node_id if self.princess_knight_info.team_skill_latest_node else 0
        up_node_id = cur_node_id
        num = self.get_inventory(db.master_fragment) + self.get_inventory(db.master_ffragment) // 100
        next_id = sorted([k for k in db.team_skill_node if k > cur_node_id])
        for node_id in next_id:
            tot = 0
            for enhance_level_id in db.team_skill_node[node_id].enhance_level_ids():
                tot += db.team_skill_enhance_level[enhance_level_id].consume_num
            if num >= tot:
                num -= tot
                up_node_id = node_id
            else:
                break

        info = f"MP{cur_node_id}"
        if cur_node_id != up_node_id:
            info += f"→{up_node_id}"
        info += f"(余{num})"
        return info

    async def request(self, request: Request[TResponse], next: RequestHandler) -> TResponse:
        resp = await next.request(request)
        if resp:
            if resp.update_bank_gold is not None:
                self.user_gold_bank_info.bank_gold = resp.update_bank_gold
            await resp.update(self, request)
        self.data_time = apiclient.time
        return resp

