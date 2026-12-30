from typing import Callable, List, Dict, Set, Tuple, Union, Optional
import typing
import asyncio
import re
from ..model.enums import eCampaignCategory, eParamType
from ..model.common import ExtraEquipInfo, ExtraEquipSubStatus, UnitData, eInventoryType, RoomUserItem, InventoryInfo
from ..model.custom import ItemType, eDifficulty
import datetime
import time
from collections import Counter, defaultdict
from .dbmgr import dbmgr
from .methods import *
from .models import *
from ..util.linq import flow
from queue import SimpleQueue
from .constdata import extra_drops
from ..core.apiclient import apiclient
from typing import TypeVar, Generic
from ..util.pcr_data import CHARA_NICKNAME
from ..util.logger import instance as logger

T = TypeVar("T")

class lazy_property(Generic[T]):
    def __init__(self, func):
        self.func = func
        self.attr_name = f"__cached_{func.__name__}"
        self.version_attr = f"__cached_version_{func.__name__}"
        self.__doc__ = func.__doc__

    def __get__(self, instance, owner) -> T:
        if instance is None:
            return self # type: ignore

        instance._touch_cache_access()
        dbmgr = getattr(instance, "dbmgr", None)
        if dbmgr is None:
            raise ValueError("数据库未初始化完成，请稍等片刻")
        current_version = dbmgr.ver
        cached = getattr(instance, self.attr_name, None)
        cached_version = getattr(instance, self.version_attr, None)

        if cached is None or current_version != cached_version:
            value = self.func(instance)  # 现在函数里自己处理 db
            setattr(instance, self.attr_name, value)
            setattr(instance, self.version_attr, current_version)
            return value

        return cached

class database():
    heart: ItemType = (eInventoryType.Equip, 140000)
    xinsui: ItemType = (eInventoryType.Equip, 140001)
    xingqiubei: ItemType = (eInventoryType.Item, 25001)
    zmana: ItemType = (eInventoryType.Gold, 94000)
    mana: ItemType = (eInventoryType.Gold, 94002)
    jewel: ItemType = (eInventoryType.Jewel, 91002)
    travel_speed_up_paper: ItemType = (eInventoryType.Item, 23002)
    gacha_single_ticket: ItemType = (eInventoryType.Item, 24001)
    gacha_ten_tickets: List[ItemType] = [(eInventoryType.Item, 24002), (eInventoryType.Item, 24004)]
    dice: ItemType = (eInventoryType.Item, 99009)
    licheng_point: ItemType = (eInventoryType.CaravanItem, 99007)
    ex_pt: ItemType = (eInventoryType.Item, 26201)
    xinyou: ItemType = (eInventoryType.Item, 25021)
    master_fragment: ItemType = (eInventoryType.Item, 25101)
    master_ffragment: ItemType = (eInventoryType.Item, 25102)
    fire_ball: ItemType = (eInventoryType.Item, 25011)
    water_ball: ItemType = (eInventoryType.Item, 25012)
    wind_ball: ItemType = (eInventoryType.Item, 25013)
    sun_ball: ItemType = (eInventoryType.Item, 25014)
    dark_ball: ItemType = (eInventoryType.Item, 25015)
    ex_rainbow_enhance_pt: ItemType = (eInventoryType.Item, 26202)
    ex_rainbow_enhance_ball: ItemType = (eInventoryType.Item, 26203)
    unit_role_gach_ticket: ItemType = (eInventoryType.Item, 23003)
    labyrinth_ticket: ItemType = (eInventoryType.Item, 99013)

    def __init__(self):
        self.dbmgr: Optional[dbmgr] = None
        self._cache_active_tasks: int = 0
        self._cache_last_access: float = time.monotonic()
        self._cache_cleanup_task: Optional[asyncio.Task] = None
        self._cache_cooldown_seconds: int = 90

    def update(self, dbmgr):
        self.dbmgr = dbmgr
        self._touch_cache_access()

    def _touch_cache_access(self):
        self._cache_last_access = time.monotonic()

    def cached_props(self) -> List[str]:
        return [
            key[len("__cached_"):] for key in self.__dict__
            if key.startswith("__cached_") and not key.startswith("__cached_version_")
        ]

    def clear_cache(self, keep: Optional[Set[str]] = None) -> Tuple[int, int]:
        keep = keep or set()
        cached = self.cached_props()
        before = len(cached)
        for name in cached:
            if name in keep:
                continue
            self.__dict__.pop(f"__cached_{name}", None)
            self.__dict__.pop(f"__cached_version_{name}", None)
        after = len(self.cached_props())
        return before, after

    async def enter_cache_scope(self):
        self._cache_active_tasks += 1
        self._touch_cache_access()
        if self._cache_cleanup_task and not self._cache_cleanup_task.done():
            self._cache_cleanup_task.cancel()
        self._cache_cleanup_task = None

    async def exit_cache_scope(self):
        self._cache_active_tasks = max(0, self._cache_active_tasks - 1)
        self._touch_cache_access()
        if self._cache_active_tasks == 0:
            self._schedule_idle_cleanup()

    def _schedule_idle_cleanup(self):
        if self._cache_cleanup_task and not self._cache_cleanup_task.done():
            return
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            return
        self._cache_cleanup_task = loop.create_task(self._clear_cache_when_idle())

    async def _clear_cache_when_idle(self):
        try:
            while True:
                if self._cache_active_tasks > 0:
                    return

                idle_for = time.monotonic() - self._cache_last_access
                wait = self._cache_cooldown_seconds - idle_for
                if wait > 0:
                    await asyncio.sleep(wait)
                    continue

                before, after = self.clear_cache()
                if before > after:
                    logger.info(
                        f"db cache cleared after idle {idle_for:.1f}s, "
                        f"cached props: {before} -> {after}"
                    )
                return
        except asyncio.CancelledError:
            return
        finally:
            if asyncio.current_task() is self._cache_cleanup_task:
                self._cache_cleanup_task = None

    @lazy_property
    def labyrinth_enter_guild(self) -> Dict[int, LabyrinthEnterGuild]:
        with self.dbmgr.session() as db:
            return (
                LabyrinthEnterGuild.query(db)
                .to_dict(lambda x: x.guild_id, lambda x: x)
            )

    @lazy_property
    def labyrinth_quest_data(self) -> Dict[int, LabyrinthQuestDatum]:
        with self.dbmgr.session() as db:
            return (
                LabyrinthQuestDatum.query(db)
                .to_dict(lambda x: x.quest_id, lambda x: x)
            )

    @lazy_property
    def labyrinth_wave_group_data(self) -> Dict[int, LabyrinthWaveGroupDatum]:
        with self.dbmgr.session() as db:
            return (
                LabyrinthWaveGroupDatum.query(db)
                .to_dict(lambda x: x.wave_group_id, lambda x: x)
            )

    @lazy_property
    def labyrinth_enemy_parameter(self) -> Dict[int, LabyrinthEnemyParameter]:
        with self.dbmgr.session() as db:
            return (
                LabyrinthEnemyParameter.query(db)
                .to_dict(lambda x: x.enemy_id, lambda x: x)
            )

    @lazy_property
    def labyrinth_boss_info(self) -> Dict[int, Dict[int, str]]:
        boss_info: Dict[int, Dict[int, str]] = {}
        for quest in self.labyrinth_quest_data.values():
            area = quest.quest_id // 100000 % 10
            if quest.quest_type != 3:
                continue

            area_info = boss_info.setdefault(area, {})

            wave_group = self.labyrinth_wave_group_data.get(quest.wave_group_id)
            if not wave_group:
                continue

            enemies = [
                self.labyrinth_enemy_parameter.get(enemy_id)
                for enemy_id in wave_group.get_enemy_ids()
            ]
            enemies = [enemy for enemy in enemies if enemy]
            if not enemies:
                continue

            boss = max(enemies, key=lambda enemy: enemy.hp)
            area_info[boss.unit_id] = boss.name

        return {
            area: dict(sorted(area_info.items()))
            for area, area_info in boss_info.items()
        }

    @lazy_property
    def redeem_unit(self) -> Dict[int, Dict[int, RedeemUnit]]:
        with self.dbmgr.session() as db:
            return (
                RedeemUnit.query(db)
                .group_by(lambda x: x.unit_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(lambda x: x.slot_id, lambda x: x))
            )

    @lazy_property
    def caravan_buddy(self) -> Dict[int, CaravanBuddy]:
        with self.dbmgr.session() as db:
            return (
                CaravanBuddy.query(db)
                .to_dict(lambda x: x.buddy_id, lambda x: x)
            )

    @lazy_property
    def caravan_dish(self) -> Dict[int, CaravanDish]:
        with self.dbmgr.session() as db:
            return (
                CaravanDish.query(db)
                .to_dict(lambda x: x.dish_id, lambda x: x)
            )

    @lazy_property
    def caravan_event_effect(self) -> Dict[int, CaravanEventEffect]:
        with self.dbmgr.session() as db:
            return (
                CaravanEventEffect.query(db)
                .to_dict(lambda x: x.event_id, lambda x: x)
            )

    @lazy_property
    def caravan_map(self) -> Dict[int, CaravanMap]:
        with self.dbmgr.session() as db:
            return (
                CaravanMap.query(db)
                .to_dict(lambda x: x.block_id, lambda x: x)
            )

    @lazy_property
    def caravan_shortcut(self) -> Dict[int, CaravanShortcut]:
        with self.dbmgr.session() as db:
            return (
                CaravanShortcut.query(db)
                .to_dict(lambda x: x.shortcut_id, lambda x: x)
            )

    @lazy_property
    def caravan_coin_shop_lineup(self) -> Dict[int, List[CaravanCoinShopLineup]]:
        with self.dbmgr.session() as db:
            return (
                CaravanCoinShopLineup.query(db)
                .group_by(lambda x: x.season_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    @lazy_property
    def caravan_schedule(self) -> Dict[int, CaravanSchedule]:
        with self.dbmgr.session() as db:
            return (
                CaravanSchedule.query(db)
                .to_dict(lambda x: x.season_id, lambda x: x)
            )

    @lazy_property
    def caravan_gacha_block_lineup(self) -> Dict[int, CaravanGachaBlockLineup]:
        with self.dbmgr.session() as db:
            return (
                CaravanGachaBlockLineup.query(db)
                .to_dict(lambda x: x.group_id, lambda x: x)
            )

    @lazy_property
    def ccc_scenario(self) -> Dict[int, List[CccScenario]]:
        with self.dbmgr.session() as db:
            return (
                CccScenario.query(db)
                .group_by(lambda x: x.ccc_scenario_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    @lazy_property
    def ccc_object(self) -> Dict[int, CccObject]:
        with self.dbmgr.session() as db:
            return (
                CccObject.query(db)
                .to_dict(lambda x: x.ccc_object_id, lambda x: x)
            )

    @lazy_property
    def dear_story_data(self) -> Dict[int, DearStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                DearStoryDatum.query(db)
                .to_dict(lambda x: x.value, lambda x: x)
            )

    @lazy_property
    def dear_story_detail(self) -> Dict[int, Dict[int, DearStoryDetail]]:
        with self.dbmgr.session() as db:
            return (
                DearStoryDetail.query(db)
                .group_by(lambda x: x.story_group_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(
                            lambda x: x.story_id, lambda x: x))
            )

    @lazy_property
    def seasonpass_level_reward(self) -> Dict[int, SeasonpassLevelReward]:
        with self.dbmgr.session() as db:
            return (
                SeasonpassLevelReward.query(db)
                .to_dict(lambda x: x.level_id, lambda x: x)
            )

    @lazy_property
    def seasonpass_foundation(self) -> Dict[int, SeasonpassFoundation]:
        with self.dbmgr.session() as db:
            return (
                SeasonpassFoundation.query(db)
                .to_dict(lambda x: x.season_id, lambda x: x)
            )

    @lazy_property
    def guild_data(self) -> Dict[int, Guild]:
        with self.dbmgr.session() as db:
            return (
                Guild.query(db)
                .to_dict(lambda x: x.guild_id, lambda x: x)
            )

    @lazy_property
    def normal_quest_data(self) -> Dict[int, QuestDatum]:
        with self.dbmgr.session() as db:
            return (
                QuestDatum.query(db)
                .where(lambda x: self.is_normal_quest(x.quest_id)) 
                .to_dict(lambda x: x.quest_id, lambda x: x)
            )

    @lazy_property
    def wave_groups(self) -> Dict[int, WaveGroupDatum]:
        with self.dbmgr.session() as db:
            return (
                WaveGroupDatum.query(db)
                .to_dict(lambda x: x.wave_group_id, lambda x: x)
            )

    @lazy_property
    def reward_groups(self) -> Dict[int, EnemyRewardDatum]:
        with self.dbmgr.session() as db:
            return (
                EnemyRewardDatum.query(db)
                .to_dict(lambda x: x.drop_reward_id, lambda x: x)
            )

    @lazy_property
    def normal_quest_rewards(self) -> Dict[int, typing.Counter[ItemType]]:
        return (
                flow(self.normal_quest_data.values())
            .to_dict(lambda x: x.quest_id, lambda x:
                flow(x.get_wave_group_ids())
                .where(lambda y: y != 0)
                .select_many(lambda y: self.wave_groups[y].get_drop_reward_ids() if y in self.wave_groups else [])
                .where(lambda y: y != 0)
                .select_many(lambda y: self.reward_groups[y].get_rewards() if y in self.reward_groups else [])
                .where(lambda y: y != 0 and y.reward_item[0] == eInventoryType.Equip)
                .select(lambda y: Counter({y.reward_item: y.reward_num * y.odds / 100.0}))
                .sum(seed=Counter()) + 
                extra_drops.get(x.quest_id // 1000, Counter())
            )
        )

    @lazy_property
    def unique_equipment_data(self) -> Dict[int, UniqueEquipmentDatum]:
        with self.dbmgr.session() as db:
            return (
                UniqueEquipmentDatum.query(db)
                .to_dict(lambda x: x.equipment_id, lambda x: x)
            )

    @lazy_property
    def unique_equip_enhance_rate(self) -> Dict[int, List[UniqueEquipEnhanceRate]]:
        with self.dbmgr.session() as db:
            return (
                UniqueEquipEnhanceRate.query(db)
                .group_by(lambda x: x.equipment_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )
        
    @lazy_property
    def unique_equip_rank(self) -> Dict[int, Dict[int, UniqueEquipmentEnhanceDatum]]:
            with self.dbmgr.session() as db:
                return ( 
                UniqueEquipmentEnhanceDatum.query(db)
                .group_by(lambda x: x.equip_slot)
                .to_dict(lambda x: x.key, lambda x: x
                .group_by(lambda x: x.rank)
                .to_dict(lambda x: x.key, lambda x: x.max(lambda y: y.enhance_level)))
        )

    @lazy_property
    def equip_craft(self) -> Dict[ItemType, List[Tuple[ItemType, int]]]:
        with self.dbmgr.session() as db:
            return (
                EquipmentCraft.query(db)
                .to_dict(lambda x: (eInventoryType.Equip, x.equipment_id), lambda x: 
                    flow(x.get_materials())
                    .where(lambda y: y[0][1] != 0 and y[1] != 0)
                    .to_list()
                )
            )

    @lazy_property
    def equip_craft_mana(self) -> Dict[ItemType, int]:
        with self.dbmgr.session() as db:
            return (
                EquipmentCraft.query(db)
                .to_dict(lambda x: (eInventoryType.Equip, x.equipment_id), lambda x: x.crafted_cost
                )
            )

    @lazy_property
    def unit_status_coefficient(self) -> Dict[int, UnitStatusCoefficient]:
        with self.dbmgr.session() as db:
            return (
                UnitStatusCoefficient.query(db)
                .to_dict(lambda x: x.coefficient_id, lambda x: x)
            )

    @lazy_property
    def promote_bonus(self) -> Dict[int, Dict[int, PromotionBonus]]:
        with self.dbmgr.session() as db:
            return (
                PromotionBonus.query(db)
                .group_by(lambda x: x.unit_id)
                .to_dict(lambda x: x.key, lambda x: 
                    x.to_dict(lambda x: x.promotion_level, lambda x: x))
            )

    @lazy_property
    def unit_promotion(self) -> Dict[int, Dict[int, UnitPromotion]]:
        with self.dbmgr.session() as db:
            return (
                UnitPromotion.query(db)
                .group_by(lambda x: x.unit_id)
                .to_dict(lambda x: x.key, lambda x:
                    x.to_dict(lambda y: y.promotion_level, lambda y: y
                    )
                )
            )

    @lazy_property
    def unit_promotion_status(self) -> Dict[int, Dict[int, UnitPromotionStatus]]:
        with self.dbmgr.session() as db:
            return (
                UnitPromotionStatus.query(db)
                .group_by(lambda x: x.unit_id)
                .to_dict(lambda x: x.key, lambda x:
                    x.to_dict(lambda y: y.promotion_level, lambda y: y
                     )
                 )
            )

    @lazy_property
    def unit_promotion_equip_count(self) -> Dict[int, Dict[int, typing.Counter[ItemType]]]:
        with self.dbmgr.session() as db:
            return (
                UnitPromotion.query(db)
                .group_by(lambda x: x.unit_id)
                .to_dict(lambda x: x.key, lambda x:
                    x.to_dict(lambda y: y.promotion_level, lambda y:
                        Counter(flow(range(1, 7))
                        .select(lambda z: (eInventoryType.Equip, getattr(y, f'equip_slot_{z}')))
                        .where(lambda z: z[1] != 999999)
                        .to_list()
                    ))
                )
            )

    @lazy_property
    def equip_max_rank(self) -> int:
        return max(
            max(x.keys()) for x in self.unit_promotion.values()
        )

    @lazy_property
    def equip_max_rank_equip_num(self) -> int:
        return max(
            len(x.get(self.equip_max_rank, {})) for x in self.unit_promotion_equip_count.values()
        )

    @lazy_property
    def equip_max_rank_equip_slot(self) -> List[bool]:
        return [ # 简洁
                [False, True, False, True, False, True],
                [False, True, False, True, True, True],
                [False, True, True, True, True, True],
        ][self.equip_max_rank_equip_num - 3]

    @lazy_property
    def equip_max_rank_equip_star(self) -> List[int]:
        slot = self.equip_max_rank_equip_slot
        return [-1 if not i else 5 for i in slot] # now it always 5 star

    @lazy_property
    def unique_equipment_max_rank(self) -> Dict[int, int]:
        return {
                equip_slot: max(self.unique_equip_rank[equip_slot].keys()) for equip_slot in self.unique_equip_rank
            }

    @lazy_property
    def hatsune_boss(self) -> Dict[int, HatsuneBoss]:
        with self.dbmgr.session() as db:
            return (
                HatsuneBoss.query(db)
                .to_dict(lambda x: x.boss_id, lambda x: x)
            )

    @lazy_property
    def hatsune_schedule(self) -> Dict[int, HatsuneSchedule]:
        with self.dbmgr.session() as db:
            return (
                HatsuneSchedule.query(db)
                .to_dict(lambda x: x.event_id, lambda x: x)
            )

    @lazy_property
    def seven_schedule(self) -> Dict[int, SevenSchedule]:
        with self.dbmgr.session() as db:
            return (
                SevenSchedule.query(db)
                .to_dict(lambda x: x.event_id, lambda x: x)
            )

    @lazy_property
    def seven_schedule_by_schedule_id(self) -> Dict[int, SevenSchedule]:
        with self.dbmgr.session() as db:
            return (
                SevenSchedule.query(db)
                .to_dict(lambda x: x.schedule_id, lambda x: x)
            )

    @lazy_property
    def mre_schedule_by_id(self) -> Dict[int, MreSchedule]:
        with self.dbmgr.session() as db:
            return MreSchedule.query(db).to_dict(lambda x: x.schedule_id, lambda x: x)

    @lazy_property
    def mre_setting(self) -> Dict[int, MreSetting]:
        with self.dbmgr.session() as db:
            return MreSetting.query(db).to_dict(lambda x: x.mre_id, lambda x: x)

    @lazy_property
    def mre_quest_data(self) -> Dict[int, List[MreQuestDatum]]:
        with self.dbmgr.session() as db:
            result = defaultdict(list)
            for quest in MreQuestDatum.query(db).to_list():
                result[quest.mre_id].append(quest)
            return dict(result)

    @lazy_property
    def mre_story_data(self) -> Dict[int, MreStoryDatum]:
        with self.dbmgr.session() as db:
            return MreStoryDatum.query(db).to_dict(lambda x: x.story_id, lambda x: x)

    @lazy_property
    def campaign_beginner_data(self) -> Dict[int, CampaignBeginnerDatum]:
        with self.dbmgr.session() as db:
            return (
                CampaignBeginnerDatum.query(db)
                .to_dict(lambda x: x.beginner_id, lambda x: x)
            )

    @lazy_property
    def campaign_schedule(self) -> Dict[int, CampaignSchedule]:
        with self.dbmgr.session() as db:
            return (
                CampaignSchedule.query(db)
                .to_dict(lambda x: x.id, lambda x: x)
            )

    @lazy_property
    def pure_memory_quest(self) -> Dict[ItemType, List[QuestDatum]]:
        with self.dbmgr.session() as db:
            return (
                QuestDatum.query(db)
                .where(lambda x: self.is_very_hard_quest(x.quest_id))
                .group_by(lambda x: x.reward_image_1)
                .to_dict(lambda x: (eInventoryType.Item, x.key), lambda x:
                         x.to_list()[::-1]
                )
            )

    @lazy_property
    def memory_hard_quest(self) -> Dict[ItemType, List[QuestDatum]]:
        with self.dbmgr.session() as db:
            return (
                QuestDatum.query(db)
                .where(lambda x: self.is_hard_quest(x.quest_id))
                .group_by(lambda x: x.reward_image_1)
                .to_dict(lambda x: (eInventoryType.Item, x.key), lambda x:
                         x.to_list()[::-1]
                )
            )

    @lazy_property
    def memory_shiori_quest(self) -> Dict[ItemType, List[ShioriQuest]]:
        with self.dbmgr.session() as db:
            return (
                ShioriQuest.query(db)
                .where(lambda x: self.is_shiori_hard_quest(x.quest_id))
                .group_by(lambda x: x.drop_reward_id)
                .to_dict(lambda x: (eInventoryType.Item, x.key), lambda x:
                         x.to_list()[::-1]
                )
            )

    @lazy_property
    def team_info(self) -> Dict[int, ExperienceTeam]:
        with self.dbmgr.session() as db:
            return (
                ExperienceTeam.query(db)
                .to_dict(lambda x: x.team_level, lambda x: x)
            )

    @lazy_property
    def team_max_level(self) -> int:
        return max(self.team_info.keys()) - 1

    @lazy_property
    def unit_unique_equip(self) -> Dict[int, Dict[int, UnitUniqueEquipment]]:
        with self.dbmgr.session() as db:
            return (
                    UnitUniqueEquipment.query(db)
                    .group_by(lambda x: x.equip_slot)
                    .to_dict(lambda x: x.key, lambda x: 
                        x.to_dict(lambda x: x.unit_id, lambda x: x))
                )

    @lazy_property
    def unit_talent(self) -> Dict[int, int]:
        with self.dbmgr.session() as db:
            return (
                UnitTalent.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x.talent_id)
            )

    @lazy_property
    def unit_role_data(self) -> Dict[int, int]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleDatum.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x.unit_role_id)
            )

    @lazy_property
    def unit_role_gacha_level(self) -> Dict[int, UnitRoleGachaLevel]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleGachaLevel.query(db)
                .to_dict(lambda x: x.gacha_level, lambda x: x)
            )

    @lazy_property
    def unit_role_mastery_id(self) -> Dict[int, Dict[int, UnitRoleMasteryId]]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleMasteryId.query(db)
                .group_by(lambda x: x.unit_role_id)
                .to_dict(
                    lambda x: x.key,
                    lambda x: x.to_dict(lambda x: x.slot_id, lambda x: x),
                )
            )

    @lazy_property
    def unit_role_mastery_item_data(self) -> Dict[int, Dict[int, UnitRoleMasteryItemDatum]]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleMasteryItemDatum.query(db)
                .group_by(lambda x: x.mastery_id)
                .to_dict(
                    lambda x: x.key,
                    lambda x: x.to_dict(lambda x: x.slot_level, lambda x: x),
                )
            )

    @lazy_property
    def unit_role_mastery_level(self) -> Dict[int, Dict[Tuple[int, int], UnitRoleMasteryLevel]]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleMasteryLevel.query(db)
                .group_by(lambda x: x.mastery_id)
                .to_dict(
                    lambda x: x.key,
                    lambda x: x.to_dict(
                        lambda x: (x.slot_level, x.enhance_level),
                        lambda x: x,
                    ),
                )
            )

    @lazy_property
    def unit_role_mastery_slot_data(self) -> Dict[int, Dict[int, UnitRoleMasterySlotDatum]]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleMasterySlotDatum.query(db)
                .group_by(lambda x: x.mastery_id)
                .to_dict(
                    lambda x: x.key,
                    lambda x: x.to_dict(lambda x: x.slot_level, lambda x: x),
                )
            )

    @lazy_property
    def unit_role_mastery_universal_items(self) -> Dict[int, ItemDatum]:
        with self.dbmgr.session() as db:
            items = (
                ItemDatum.query(db)
                .where(lambda x: x.item_type == 35)
                .to_list()
            )
        result = {}
        for item in items:
            level_match = re.search(r"等级(\d+)$", item.item_name)
            if level_match:
                result[int(level_match.group(1))] = item
        return result

    def build_role_mastery_catalog(self) -> Dict[str, typing.Any]:
        role_names = {
            role_id: role.unit_role_name
            for role_id, role in self.unit_role_type.items()
            if role_id > 0
        }
        nodes = {}
        for role_id, slot_rows in self.unit_role_mastery_id.items():
            if role_id not in role_names:
                continue
            for slot_id, mastery in slot_rows.items():
                mastery_id = mastery.mastery_id
                material_rows = self.unit_role_mastery_item_data.get(mastery_id, {})
                cost_rows = self.unit_role_mastery_level.get(mastery_id, {})
                name_rows = self.unit_role_mastery_slot_data.get(mastery_id, {})
                if not material_rows or not cost_rows:
                    continue

                first_name_row = name_rows[min(name_rows)] if name_rows else None
                node_name = first_name_row.name if first_name_row else "未知节点"
                node_name = node_name.replace(f"【{role_names[role_id]}】", "")
                node_name = re.sub(r"Lv\d+$", "", node_name)
                nodes[(role_id, slot_id)] = {
                    "role_id": role_id,
                    "role_name": role_names[role_id],
                    "slot_id": slot_id,
                    "mastery_id": mastery_id,
                    "node_name": node_name,
                    "material_item_ids": {
                        level: row.item_id_1
                        for level, row in material_rows.items()
                    },
                    "state_costs": {
                        state: row.num
                        for state, row in cost_rows.items()
                    },
                }

        role_slots = {
            role_id: tuple(sorted(
                slot_id
                for node_role_id, slot_id in nodes
                if node_role_id == role_id
            ))
            for role_id in role_names
        }
        return {
            "role_names": role_names,
            "role_ids_by_name": {
                role_name: role_id
                for role_id, role_name in role_names.items()
            },
            "role_slots": role_slots,
            "nodes": nodes,
            "universal_item_ids": {
                level: item.item_id
                for level, item in self.unit_role_mastery_universal_items.items()
            },
            "universal_item_names": {
                level: item.item_name
                for level, item in self.unit_role_mastery_universal_items.items()
            },
        }

    @lazy_property
    def unit_role_mastery_catalog(self) -> Dict[str, typing.Any]:
        return self.build_role_mastery_catalog()


    @lazy_property
    def unique_equipment_enhance_data(self) -> Dict[int, Dict[int, UniqueEquipmentEnhanceDatum]]:
        with self.dbmgr.session() as db:
            return (
                UniqueEquipmentEnhanceDatum.query(db)
                .group_by(lambda x: x.equip_slot)
                .to_dict(lambda x: x.key, lambda x: 
                     x.to_dict(lambda x: x.enhance_level, lambda x: x))
            )

    @lazy_property
    def unique_equipment_rank_up(self) -> Dict[int, Dict[int, UniqueEquipmentRankup]]:
        with self.dbmgr.session() as db:
            return (
                UniqueEquipmentRankup.query(db)
                .group_by(lambda x: x.equip_id)
                .to_dict(lambda x: x.key, lambda x: x
                    .to_dict(lambda x: x.unique_equip_rank, lambda x: x))
            )

    @lazy_property
    def unique_equipment_max_level(self) -> Dict[int, int]:
        ret = {
            equip_slot: max(self.unique_equipment_enhance_data[equip_slot].keys()) for equip_slot in self.unique_equipment_enhance_data
        }
        ret[1] = (self.team_max_level + 9) // 10 * 10 # 手动修正
        return ret

    @lazy_property
    def exceed_level_unit_required(self) -> Dict[int, ExceedLevelUnit]:
        with self.dbmgr.session() as db:
            return (
                ExceedLevelUnit.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x)
            )

    @lazy_property
    def unit_rarity(self) -> Dict[int, Dict[int, UnitRarity]]:
        with self.dbmgr.session() as db:
            return (
                UnitRarity.query(db)
                .group_by(lambda x: x.unit_id)
                .to_dict(lambda x: x.key, lambda x: x
                    .to_dict(lambda x: x.rarity, lambda x: x))
                )
        
    @lazy_property
    def rarity_up_required(self) -> Dict[int, Dict[int, typing.Counter[ItemType]]]:
        with self.dbmgr.session() as db:
            return (
                UnitRarity.query(db)
                .select(lambda x: (
                    x.unit_id,
                    x.rarity,
                    (eInventoryType(eInventoryType.Item), x.unit_material_id),
                    x.consume_num
                ))
                .concat(
                    UnlockRarity6.query(db)
                    .group_by(lambda x: (x.unit_id, (eInventoryType(eInventoryType.Item), x.material_id))) # 感觉有点奇怪，别问，问就是Itemtype != MaterialType
                    .select(lambda x: (
                        x.key[0],
                        6,
                        x.key[1],
                        x.sum(lambda y: y.material_count)
                    )
                ))
                .group_by(lambda x: x[0])
                .to_dict(lambda x: x.key, lambda x:
                    x.group_by(lambda y: y[1])
                    .to_dict(lambda y: y.key, lambda y:
                        Counter(y.group_by(lambda z: z[2])
                        .to_dict(lambda z: z.key, lambda z: z.sum(lambda w: w[3]))
                        )
                    )
                )
            )

    @lazy_property
    def unique_equip_required(self) -> Dict[int, Dict[int, typing.Counter[ItemType]]]:
        with self.dbmgr.session() as db:
            return (
                UniqueEquipmentCraft.query(db)
                .select_many(lambda x: [(
                    x.equip_id,
                    int(0),
                    eInventoryType(x.reward_type_1),
                    x.item_id_1,
                    x.consume_num_1
                ), (
                    x.equip_id,
                    0,
                    eInventoryType(x.reward_type_2),
                    x.item_id_2,
                    x.consume_num_2
                )])
                .concat(
                    UniqueEquipmentRankup.query(db)
                    .select_many(lambda x: [(
                        x.equip_id,
                        x.unique_equip_rank,
                        eInventoryType(x.reward_type_1),
                        x.item_id_1,
                        x.consume_num_1
                    ), (
                        x.equip_id,
                        x.unique_equip_rank,
                        eInventoryType(x.reward_type_2),
                        x.item_id_2,
                        x.consume_num_2
                    )])
                )
                .select(lambda x: (
                    x[0],
                    x[1],
                    self.xinsui[0],
                    self.xinsui[1],
                    x[4] * 10
                ) if (x[2], x[3]) == self.heart else x)
                .group_by(lambda x: x[0])
                .to_dict(lambda x: x.key, lambda x:
                    x.group_by(lambda y: y[1])
                    .to_dict(lambda y: y.key, lambda y:
                        Counter(y.group_by(lambda z: (z[2], z[3]))
                        .to_dict(lambda z: z.key, lambda z: z.sum(lambda w: w[4]))
                        )
                    )
                )
            )

    @lazy_property
    def dungeon_area(self) -> Dict[int, DungeonArea]:
        with self.dbmgr.session() as db:
            return (
                DungeonArea.query(db)
                .where(lambda x: self.is_dungeon_id(x.dungeon_area_id))
                .to_dict(lambda x: x.dungeon_area_id, lambda x: x)
            )

    @lazy_property
    def secret_dungeon_area(self) -> Dict[int, DungeonArea]:
        with self.dbmgr.session() as db:
            return (
                DungeonArea.query(db)
                .where(lambda x: self.is_secret_dungeon_id(x.dungeon_area_id))
                .to_dict(lambda x: x.dungeon_area_id, lambda x: x)
            )

    @lazy_property
    def secret_dungeon_schedule(self) -> Dict[int, SecretDungeonSchedule]:
        with self.dbmgr.session() as db:
            return (
                SecretDungeonSchedule.query(db)
                .to_dict(lambda x: x.dungeon_area_id, lambda x: x)
            )

    @lazy_property
    def training_quest_exp(self) -> Dict[int, TrainingQuestDatum]:
        with self.dbmgr.session() as db:
            return (
                TrainingQuestDatum.query(db)
                .where(lambda x: x.area_id == 21002)
                .to_dict(lambda x: x.quest_id, lambda x: x)
            )

    @lazy_property
    def training_quest_mana(self) -> Dict[int, TrainingQuestDatum]:
        with self.dbmgr.session() as db:
            return (
                TrainingQuestDatum.query(db)
                .where(lambda x: x.area_id == 21001)
                .to_dict(lambda x: x.quest_id, lambda x: x)
            )
        
    @lazy_property
    def chara_fortune_schedule(self) -> Dict[int, CharaFortuneSchedule]:
        with self.dbmgr.session() as db:
            return (
                CharaFortuneSchedule.query(db)
                .to_dict(lambda x: x.fortune_id, lambda x: x)
            )

    @lazy_property
    def clan_battle_period(self) -> Dict[int, ClanBattlePeriod]:
        with self.dbmgr.session() as db:
            return (
                ClanBattlePeriod.query(db)
                .to_dict(lambda x: x.clan_battle_id, lambda x: x)
            )

    @lazy_property
    def quest_info(self) -> Dict[int, QuestDatum]:
        with self.dbmgr.session() as db:
            return (
                QuestDatum.query(db)
                .concat(HatsuneQuest.query(db))
                .concat(SevenQuestDatum.query(db))
                .concat(ShioriQuest.query(db))
                .concat(TalentQuestDatum.query(db))
                .concat(AbyssQuestDatum.query(db))
                .to_dict(lambda x: x.quest_id, lambda x: x)
            )

    def _get_current_investigation_quests(self, quest_filter: Callable[[int], bool], reward_id: int) -> List[QuestDatum]:
        now = apiclient.datetime
        return sorted(
            [quest for quest in self.quest_info.values()
             if quest_filter(quest.quest_id)
             and quest.reward_image_1 == reward_id
             and self.parse_time(quest.start_time) <= now < self.parse_time(quest.end_time)],
            key=lambda quest: quest.quest_id,
            reverse=True,
        )

    @lazy_property
    def heart_piece_quest(self) -> List[QuestDatum]:
        return self._get_current_investigation_quests(self.is_heart_piece_quest, self.xinsui[1])

    @lazy_property
    def star_cup_quest(self) -> List[QuestDatum]:
        return self._get_current_investigation_quests(self.is_star_cup_quest, self.xingqiubei[1])

    @lazy_property
    def abyss_quest_info(self) -> Dict[int, List[AbyssQuestDatum]]:
        with self.dbmgr.session() as db:
            return (
                AbyssQuestDatum.query(db)
                .group_by(lambda x: x.abyss_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    @lazy_property
    def abyss_boss_data(self) -> Dict[int, AbyssBossDatum]:
        with self.dbmgr.session() as db:
            return (
                AbyssBossDatum.query(db)
                .to_dict(lambda x: x.boss_id, lambda x: x)
            )

    @lazy_property
    def chara_story_status(self) -> Dict[int, CharaStoryStatus]:
        with self.dbmgr.session() as db:
            return (
                CharaStoryStatus.query(db)
                .to_dict(lambda x: x.story_id, lambda x: x)
            )

    @lazy_property
    def chara2story(self) -> Dict[int, List[CharaStoryStatus]]:
        ret = defaultdict(list)
        for story in self.chara_story_status.values():
            for unit_id in story.get_effect_unit_ids():
                ret[unit_id].append(story)
        return ret
        
    @lazy_property
    def guild_story(self) -> List[StoryDetail]:
        with self.dbmgr.session() as db:
            return (
                StoryDetail.query(db)
                .where(lambda x: x.story_id >= 3000000 and x.story_id < 4000000)
                .to_list()
            )

    @lazy_property
    def birthday_story(self) -> List[StoryDetail]:
        with self.dbmgr.session() as db:
            return (
                StoryDetail.query(db)
                .where(lambda x: x.story_group_id == 4010)
                .to_list()
            )

    @lazy_property
    def main_story(self) -> List[StoryDetail]:
        with self.dbmgr.session() as db:
            return (
                StoryDetail.query(db)
                .where(lambda x: x.story_id >= 2000000 and x.story_id < 3000000)
                .concat(
                    BywayStoryDetail.query(db)
                )
                .to_list()
            )

    @lazy_property
    def tower_story(self) -> List[TowerStoryDetail]:
        with self.dbmgr.session() as db:
            return (
                TowerStoryDetail.query(db)
                .to_list()
            )

    @lazy_property
    def tower_area(self) -> Dict[int, TowerAreaDatum]:
        with self.dbmgr.session() as db:
            return (
                TowerAreaDatum.query(db)
                .to_dict(lambda x: x.max_floor_num, lambda x: x)
            )

    @lazy_property
    def tower_quest(self) -> Dict[int, TowerQuestDatum]:
        with self.dbmgr.session() as db:
            return (
                TowerQuestDatum.query(db)
                .to_dict(lambda x: x.tower_quest_id, lambda x: x)
            )

    @lazy_property
    def tdf_schedule(self) -> Dict[int, TdfSchedule]:
        with self.dbmgr.session() as db:
            return (
                TdfSchedule.query(db)
                .to_dict(lambda x: x.schedule_id, lambda x: x)
            )

    @lazy_property
    def event_story_data(self) -> Dict[int, EventStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                EventStoryDatum.query(db)
                .to_dict(lambda x: x.story_group_id, lambda x: x)
            )

    @lazy_property
    def event_name(self) -> Dict[int, str]:
        with self.dbmgr.session() as db:
            return (
                EventStoryDatum.query(db)
                .select(lambda x: (x.story_group_id + 5000, x.title))
                .concat(
                    EventStoryDatum.query(db)
                    .select(lambda x: (x.value, x.title))
                ).concat(
                    SevenEventSetting.query(db)
                    .select(lambda x: (x.event_id, x.title))
                ).to_dict(lambda x: x[0], lambda x: x[1])
            )

    @lazy_property
    def event_story_detail(self) -> List[EventStoryDetail]:
        with self.dbmgr.session() as db:
            return (
                EventStoryDetail.query(db)
                .to_list()
            )

    @lazy_property
    def seven_event_story_data(self) -> Dict[int, List[SevenStoryDatum]]:
        with self.dbmgr.session() as db:
            return (
                SevenStoryDatum.query(db)
                .where(lambda x: x.contents_type == 0 and x.story_type in (1, 2, 3))
                .group_by(lambda x: x.event_id)
                .to_dict(lambda x: x.key, lambda x: sorted(x.to_list(), key=lambda y: (y.story_index, y.story_id)))
            )

    @lazy_property
    def seven_obtent_story_data(self) -> Dict[int, List[SevenStoryDatum]]:
        with self.dbmgr.session() as db:
            return (
                SevenStoryDatum.query(db)
                .where(lambda x: x.contents_type == 4 and x.story_type == 5)
                .group_by(lambda x: x.event_id)
                .to_dict(lambda x: x.key, lambda x: sorted(x.to_list(), key=lambda y: y.story_id))
            )

    @lazy_property
    def seven_contents_condition(self) -> Dict[Tuple[int, int], SevenContentsCondition]:
        with self.dbmgr.session() as db:
            return (
                SevenContentsCondition.query(db)
                .to_dict(lambda x: (x.event_id, x.contents_type), lambda x: x)
            )

    @lazy_property
    def seven_story_detail(self) -> Dict[int, SevenStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                SevenStoryDatum.query(db)
                .to_dict(lambda x: x.story_id, lambda x: x)
            )

    @lazy_property
    def story_detail(self) -> Dict[int, StoryDetail]:
        with self.dbmgr.session() as db:
            return (
                StoryDetail.query(db)
                .to_dict(lambda x: x.story_id, lambda x: x)
            )

    @lazy_property
    def unit_story(self) -> List[StoryDetail]:
        with self.dbmgr.session() as db:
            return (
                StoryDetail.query(db)
                .where(lambda x: x.story_id >= 1000000 and x.story_id < 2000000)
                #.select(lambda x: (x.story_id, x.pre_story_id, x.story_group_id, x.love_level, x.title))
                .to_list()
            )

    @lazy_property
    def equip_data(self) -> Dict[int, EquipmentDatum]:
        with self.dbmgr.session() as db:
            return (
                EquipmentDatum.query(db)
                .to_dict(lambda x: x.equipment_id, lambda x: x)
            )

    @lazy_property
    def equip_promotion_to_raw_ore(self) -> Dict[int, ItemType]:
        with self.dbmgr.session() as db:
            return (
                EquipmentDatum.query(db)
                .where(lambda x: self.is_equip_raw_ore((eInventoryType.Equip, x.equipment_id)))
                .to_dict(lambda x: x.promotion_level, lambda x: (eInventoryType.Equip, x.equipment_id))
            )

    @lazy_property
    def skill_cost(self) -> Dict[int, int]:
        with self.dbmgr.session() as db:
            return (
                SkillCost.query(db)
                .to_dict(lambda x: x.target_level, lambda x: x.cost)
            )

    @lazy_property
    def skill_action(self) -> Dict[int, SkillAction]:
        with self.dbmgr.session() as db:
            return (
                SkillAction.query(db)
                .to_dict(lambda x: x.action_id, lambda x: x)
            )

    @lazy_property
    def skill_data(self) -> Dict[int, SkillDatum]:
        with self.dbmgr.session() as db:
            return (
                SkillDatum.query(db)
                .to_dict(lambda x: x.skill_id, lambda x: x)
            )

    @lazy_property
    def unit_skill_data(self) -> Dict[int, UnitSkillDatum]:
        with self.dbmgr.session() as db:
            return (
                UnitSkillDatum.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x)
            )

    @lazy_property
    def experience_unit(self) -> Dict[int, int]:
        with self.dbmgr.session() as db:
            return (
                ExperienceUnit.query(db)
                .to_dict(lambda x: x.unit_level, lambda x: x.total_exp)
            )

    @lazy_property
    def equipment_enhance_data(self) -> Dict[int, Dict[int, EquipmentEnhanceDatum]]:
        with self.dbmgr.session() as db:
            return (
                EquipmentEnhanceDatum.query(db)
                .group_by(lambda x: x.promotion_level)
                .to_dict(lambda x: x.key, lambda x: 
                     x.to_dict(lambda x: x.equipment_enhance_level, lambda x: x))
            )

    @lazy_property
    def equipment_enhance_rate(self) -> Dict[int, EquipmentEnhanceRate]:
        with self.dbmgr.session() as db:
            return (
                EquipmentEnhanceRate.query(db)
                .to_dict(lambda x: x.equipment_id, lambda x: x)
            )

    @lazy_property
    def inventory_name(self) -> Dict[ItemType, str]:
        ret = {}
        with self.dbmgr.session() as db:
            ret = (
                EquipmentDatum.query(db)
                .select(lambda x: (eInventoryType(eInventoryType.Equip), x.equipment_id, x.equipment_name))
                .concat(
                    ItemDatum.query(db)
                    .select(lambda x: (eInventoryType.Item, x.item_id, x.item_name))
                )
                .concat(
                    UnitDatum.query(db)
                    .select(lambda x: (eInventoryType.Unit, x.unit_id, x.unit_name))
                )
                .concat(
                    RoomItem.query(db)
                    .select(lambda x: (eInventoryType.RoomItem, x.id, x.name))
                )
                .concat(
                    EmblemDatum.query(db)
                    .select(lambda x: (eInventoryType.Emblem, x.emblem_id, x.emblem_name))
                )
                .concat(
                    CustomMypage.query(db)
                    .select(lambda x: (eInventoryType.CustomMypage, x.still_id, x.still_name))
                )
                .concat(
                    ExEquipmentDatum.query(db)
                    .select(lambda x: (eInventoryType.ExtraEquip, x.ex_equipment_id, x.name))
                )
                .concat(
                    CaravanDish.query(db)
                    .select(lambda x: (eInventoryType.CaravanDish, x.dish_id, x.name))
                )
                .concat(
                    CaravanTreasure.query(db)
                    .select(lambda x: (eInventoryType.CaravanTreasure, x.id, x.name))
                )
                .to_dict(lambda x: (x[0], x[1]), lambda x: x[2])
            )

        ret[(eInventoryType.Stamina, 93001)] = "体力"
        ret[(eInventoryType.TeamExp, 92001)] = "经验"
        ret[(eInventoryType.Jewel, 91002)] = "宝石"
        ret[(eInventoryType.Gold, 94002)] = "mana"
        ret[(eInventoryType.Gold, 94000)] = "mana"
        ret[(eInventoryType.SeasonPassPoint, 98002)] = "祝福经验值"
        ret[(eInventoryType.SeasonPassStamina, 93002)] = "星尘体力药剂"
        return ret

    @lazy_property
    def room_item(self) -> Dict[int, RoomItem]:
        with self.dbmgr.session() as db:
            return (
                RoomItem.query(db)
                .to_dict(lambda x: x.id, lambda x: x)
            )

    @lazy_property
    def room_item_detail(self) -> Dict[int, Dict[int, RoomItemDetail]]:
            with self.dbmgr.session() as db:
                return ( # id, level
                RoomItemDetail.query(db)
                .group_by(lambda x: x.room_item_id)
                .to_dict(lambda x: x.key, lambda x: 
                    x.to_dict(lambda x: x.level, lambda x: x))
        )
        
    @lazy_property
    def daily_mission_data(self) -> Dict[int, DailyMissionDatum]:
        with self.dbmgr.session() as db:
            return (
                DailyMissionDatum.query(db)
                .to_dict(lambda x: x.daily_mission_id, lambda x: x)
            )

    @property
    def VIP_mission(self) -> Optional[DailyMissionDatum]:
        return next((
            mission for mission in self.daily_mission_data.values()
            if mission.system_id == 101 and mission.condition_num == 20
            and self.parse_time(mission.start_time) <= apiclient.datetime < self.parse_time(mission.end_time)
        ), None)

    @lazy_property
    def season_pack(self) -> Dict[int, SeasonPack]:
        with self.dbmgr.session() as db:
            return (
                SeasonPack.query(db)
                .where(lambda x: x.mission_id != 0)
                .to_dict(lambda x: x.mission_id, lambda x: x)
            )

    @lazy_property
    def stationary_mission_data(self) -> Dict[int, StationaryMissionDatum]:
        with self.dbmgr.session() as db:
            return (
                StationaryMissionDatum.query(db)
                .to_dict(lambda x: x.stationary_mission_id, lambda x: x)
            )

    @lazy_property
    def emblem_data(self) -> Dict[int, EmblemDatum]:
        with self.dbmgr.session() as db:
            return (
                EmblemDatum.query(db)
                .to_dict(lambda x: x.emblem_id, lambda x: x)
            )

    @lazy_property
    def emblem_mission_data(self) -> Dict[int, EmblemMissionDatum]:
        with self.dbmgr.session() as db:
            return (
                EmblemMissionDatum.query(db)
                .to_dict(lambda x: x.mission_id, lambda x: x)
            )

    @lazy_property
    def memory_to_unit(self) -> Dict[int, int]:
        with self.dbmgr.session() as db:
            return (
                UnitRarity.query(db)
                .group_by(lambda x: x.unit_material_id)
                .to_dict(lambda x: x.key, lambda x: x.first().unit_id)
            )
    @lazy_property
    def unit_to_memory(self) -> Dict[int, int]:
        return {
            value: key for key, value in self.memory_to_unit.items()
        }

    @lazy_property
    def growth_parameter(self) -> Dict[int, GrowthParameter]:
        with self.dbmgr.session() as db:
            return (
                GrowthParameter.query(db)
                .to_dict(lambda x: x.growth_id, lambda x: x)
            )

    @lazy_property
    def growth_parameter_unique(self) -> Dict[int, GrowthParameterUnique]:
        with self.dbmgr.session() as db:
            return (
                GrowthParameterUnique.query(db)
                .to_dict(lambda x: x.growth_id, lambda x: x)
            )

    @lazy_property
    def unit_data(self) -> Dict[int, UnitDatum]:
        with self.dbmgr.session() as db:
            return (
                UnitDatum.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x)
            )

    @lazy_property
    def unlock_unit_condition(self) -> Dict[int, UnlockUnitCondition]:
        with self.dbmgr.session() as db:
            return (
                UnlockUnitCondition.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x)
            )

    @lazy_property
    def unit_kana_ids(self) -> Dict[str, List[int]]:
        with self.dbmgr.session() as db:
            return (
                UnitDatum.query(db)
                .where(lambda x: x.unit_id in self.unlock_unit_condition)
                .group_by(lambda x: x.kana)
                .to_dict(lambda x: x.key, lambda x: x.select(lambda y: y.unit_id).to_list())
            )

    @lazy_property
    def pure_memory_to_unit(self) -> Dict[ItemType, int]:
        with self.dbmgr.session() as db:
            return (
                UnlockRarity6.query(db)
                .where(lambda x: x.slot_id == 1)
                .to_dict(lambda x: (eInventoryType.Item, x.material_id), lambda x: x.unit_id)
            )
    @lazy_property
    def unit_to_pure_memory(self) -> Dict[int, ItemType]:
        return {
            value: key for key, value in self.pure_memory_to_unit.items()
        }

    @lazy_property
    def six_area(self) -> Dict[int, QuestDatum]:
        with self.dbmgr.session() as db:
            return (
                QuestDatum.query(db)
                .where(lambda x: self.is_very_hard_quest(x.quest_id))
                .to_dict(lambda x: x.quest_id, lambda x: x)
            )

    @lazy_property
    def login_bonus_data(self) -> Dict[int, LoginBonusDatum]:
        with self.dbmgr.session() as db:
            return (
                LoginBonusDatum.query(db)
                .to_dict(lambda x: x.login_bonus_id, lambda x: x)
            )

    @lazy_property
    def colosseum_schedule_data(self) -> Dict[int, ColosseumScheduleDatum]:
        with self.dbmgr.session() as db:
            return (
                ColosseumScheduleDatum.query(db)
                .to_dict(lambda x: x.schedule_id, lambda x: x)
            )

    @lazy_property
    def dome_schedule_data(self) -> Dict[int, DomeScheduleDatum]:
        with self.dbmgr.session() as db:
            return (
                DomeScheduleDatum.query(db)
                .to_dict(lambda x: x.schedule_id, lambda x: x)
            )

    @lazy_property
    def abyss_schedule(self) -> Dict[int, AbyssSchedule]:
        with self.dbmgr.session() as db:
            return (
                AbyssSchedule.query(db)
                .to_dict(lambda x: x.abyss_id, lambda x: x)
            )

    @lazy_property
    def tower_schedule(self) -> Dict[int, TowerSchedule]:
        with self.dbmgr.session() as db:
            return (
                TowerSchedule.query(db)
                .to_dict(lambda x: x.tower_schedule_id, lambda x: x)
            )
        
    @lazy_property
    def dungeon_name(self) -> Dict[int, str]:
        with self.dbmgr.session() as db:
            return (
                DungeonArea.query(db)
                .to_dict(lambda x: x.dungeon_area_id, lambda x: x.dungeon_name)
            )

    @lazy_property
    def gacha_exchange_chara(self) -> Dict[int, List[GachaExchangeLineup]]:
        with self.dbmgr.session() as db:
            return (
                GachaExchangeLineup.query(db)
                .group_by(lambda x: x.exchange_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    @lazy_property
    def campaign_free_gacha(self) -> Dict[int, CampaignFreegacha]:
        with self.dbmgr.session() as db:
            return (
                CampaignFreegacha.query(db)
                .to_dict(lambda x: x.campaign_id, lambda x: x)
            )
        
    @lazy_property
    def campaign_free_gacha_data(self) -> Dict[int, List[CampaignFreegachaDatum]]:
        with self.dbmgr.session() as db:
            return (
                CampaignFreegachaDatum.query(db)
                .group_by(lambda x: x.campaign_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    @lazy_property
    def gacha_data(self) -> Dict[int, GachaDatum]:
        with self.dbmgr.session() as db:
            return (
                GachaDatum.query(db)
                .to_dict(lambda x: x.gacha_id, lambda x: x)
            )

    @lazy_property
    def gacha_pickup(self) -> Dict[int, Dict[int, GachaPickup]]:
        with self.dbmgr.session() as db:
            return (
                GachaPickup.query(db)
                .group_by(lambda x: x.id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(
                    lambda x: x.priority, lambda x: x
                ))
            )

    @lazy_property
    def prizegacha_data(self) -> Dict[int, PrizegachaDatum]:
        with self.dbmgr.session() as db:
            return (
                PrizegachaDatum.query(db)
                .to_dict(lambda x: x.prizegacha_id, lambda x: x)
            )

    @lazy_property
    def prizegacha_sp_data(self) -> Dict[int, Dict[int, PrizegachaSpDatum]]:
        with self.dbmgr.session() as db:
            return (
                PrizegachaSpDatum.query(db)
                .group_by(lambda x: x.gacha_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(lambda x: x.rarity, lambda x: x))
            )

    @lazy_property
    def prizegacha_sp_detail(self) -> Dict[int, PrizegachaSpDetail]:
        with self.dbmgr.session() as db:
            return (
                PrizegachaSpDetail.query(db)
                .to_dict(lambda x: x.disp_rarity, lambda x: x)
            )

    @lazy_property
    def campaign_gacha(self) -> Dict[int, CampaignFreegacha]:
        with self.dbmgr.session() as db:
            return (
                CampaignFreegacha.query(db)
                .to_dict(lambda x: x.campaign_id, lambda x: x)
            )

    @lazy_property
    def love_char(self) -> Dict[int, Tuple[int, int]]:
        with self.dbmgr.session() as db:
            return (
                LoveChara.query(db)
                .group_by(lambda x: x.rarity)
                .to_dict(lambda x: x.key, lambda x:
                    x.select(lambda i: (i.love_level, i.total_love)).max()
                )
            )

    @lazy_property
    def love_cake(self) -> List[ItemDatum]:
        with self.dbmgr.session() as db:
            return (
                ItemDatum.query(db)
                .where(lambda x: x.item_id >= 50000 and x.item_id < 51000)
                .to_list()
            )

    @lazy_property
    def exp_potion(self) -> List[ItemDatum]:
        with self.dbmgr.session() as db:
            return (
                ItemDatum.query(db)
                .where(lambda x: x.item_id >= 20001 and x.item_id < 21000)
                .to_list()
            )

    @lazy_property
    def equip_enhance_stone(self) -> List[ItemDatum]:
        with self.dbmgr.session() as db:
            return (
                ItemDatum.query(db)
                .where(lambda x: x.item_id >= 22001 and x.item_id < 23000)
                .to_list()
            )

    @lazy_property
    def gacha_temp_ticket(self) -> List[ItemDatum]:
        with self.dbmgr.session() as db:
            return (
                ItemDatum.query(db)
                .where(lambda x: x.item_id >= 1024000 and x.item_id < 1025000)
                .to_list()
            )

    @lazy_property
    def quest_to_event(self) -> Dict[int, Union[HatsuneQuest, ShioriQuest, SevenQuestDatum]]:
        with self.dbmgr.session() as db:
            return (
                HatsuneQuest.query(db)
                .concat(SevenQuestDatum.query(db))
                .concat(ShioriQuest.query(db))
                .to_dict(lambda x: x.quest_id, lambda x: x) # 类型不一致，Hatsune和Shiori是否分开？
            )

    @lazy_property
    def hatsune_item(self) -> Dict[int, HatsuneItem]:
        with self.dbmgr.session() as db:
            return (
                HatsuneItem.query(db)
                .to_dict(lambda x: x.event_id, lambda x: x)
            )

    @lazy_property
    def seven_common_mission(self) -> Dict[Tuple[int, int], SevenCommonMissionDatum]:
        with self.dbmgr.session() as db:
            return (
                SevenCommonMissionDatum.query(db)
                .to_dict(lambda x: (x.mission_group_id, x.mission_id), lambda x: x)
            )

    @lazy_property
    def seven_unique_mission(self) -> Dict[Tuple[int, int], SevenUniqueMissionDatum]:
        with self.dbmgr.session() as db:
            return (
                SevenUniqueMissionDatum.query(db)
                .to_dict(lambda x: (x.event_id, x.mission_id), lambda x: x)
            )

    @lazy_property
    def event_quest_data(self) -> Dict[int, List[Union[HatsuneQuest, SevenQuestDatum]]]:
        with self.dbmgr.session() as db:
            ret: Dict[int, List[Union[HatsuneQuest, SevenQuestDatum]]] = defaultdict(list)
            quests = HatsuneQuest.query(db).concat(SevenQuestDatum.query(db)).to_list()
            for quest in quests:
                ret[quest.event_id].append(quest)
            for event_id, quests in ret.items():
                quests.sort(key=self.get_event_quest_order)
            return dict(ret)

    @lazy_property
    def rag_story_data(self) -> Dict[int, RagStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                RagStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def abd_story_data(self) -> Dict[int, AbdStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                AbdStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def lss_story_data(self) -> Dict[int, LssStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                LssStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def tpr_story_data(self) -> Dict[int, TprStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                TprStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def tpr_panel_data(self) -> Dict[int, TprPanelDatum]:
        with self.dbmgr.session() as db:
            return (
                TprPanelDatum.query(db)
                .to_dict(lambda x: x.panel_id, lambda x: x)
            )

    @lazy_property
    def apg_story_data(self) -> Dict[int, ApgStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                ApgStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def fpc_story_data(self) -> Dict[int, FpcStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                FpcStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def ais_story_data(self) -> Dict[int, AisStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                AisStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def nyd_story_data(self) -> Dict[int, NydStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                NydStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def xac_story_data(self) -> Dict[int, XacStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                XacStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def asb_story_data(self) -> Dict[int, AsbStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                AsbStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def wtm_story_data(self) -> Dict[int, WtmStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                WtmStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def wts_story_data(self) -> Dict[int, WtsStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                WtsStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def bmy_story_data(self) -> Dict[int, BmyStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                BmyStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def won_story_data(self) -> Dict[int, WonStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                WonStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def mme_story_data(self) -> Dict[int, MmeStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                MmeStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def dsb_story_data(self) -> Dict[int, DsbStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                DsbStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def xeh_story_data(self) -> Dict[int, XehStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                XehStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def dvs_story_data(self) -> Dict[int, DvsStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                DvsStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def lsv_story_data(self) -> Dict[int, LsvStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                LsvStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def ysn_story_data(self) -> Dict[int, YsnStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                YsnStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def nop_story_data(self) -> Dict[int, NopDramaDatum]:
        with self.dbmgr.session() as db:
            return (
                NopDramaDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def mhp_story_data(self) -> Dict[int, MhpStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                MhpStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def svd_story_data(self) -> Dict[int, SvdStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                SvdStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def ssp_story_data(self) -> Dict[int, SspStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                SspStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def ske_story_data(self) -> Dict[int, SkeStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                SkeStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def lto_story_data(self) -> Dict[int, LtoStoryDatum]:
        with self.dbmgr.session() as db:
            return (
                LtoStoryDatum.query(db)
                .to_dict(lambda x: x.sub_story_id, lambda x: x)
            )

    @lazy_property
    def ex_equipment_data(self) -> Dict[int, ExEquipmentDatum]:
        with self.dbmgr.session() as db:
            return (
                ExEquipmentDatum.query(db)
                .to_dict(lambda x: x.ex_equipment_id, lambda x: x)
            )

    @lazy_property
    def ex_equipment_sub_status(self) -> Dict[int, Dict[int, ExEquipmentSubStatus]]:
        with self.dbmgr.session() as db:
            return (
                ExEquipmentSubStatus.query(db)
                .group_by(lambda x: x.group_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(
                    lambda x: x.status, lambda x: x
                ))
            )

    @lazy_property
    def ex_equipment_sub_status_group(self) -> Dict[int, ExEquipmentSubStatusGroup]:
        with self.dbmgr.session() as db:
            return (
                ExEquipmentSubStatusGroup.query(db)
                .to_dict(lambda x: x.ex_equipment_id, lambda x: x)
            )

    @lazy_property
    def ex_equipment_rankup_data(self) -> Dict[int, Dict[int, ExEquipmentRankupDatum]]:
        with self.dbmgr.session() as db:
            return (
                ExEquipmentRankupDatum.query(db)
                .group_by(lambda x: x.rarity)
                .to_dict(lambda x: x.key, lambda x: 
                    x.to_dict(lambda x: x.rankup_level, lambda x: x)
                )
            )

    @lazy_property
    def unit_ex_equipment_slot(self) -> Dict[int, UnitExEquipmentSlot]:
        with self.dbmgr.session() as db:
            return (
                UnitExEquipmentSlot.query(db)
                .to_dict(lambda x: x.unit_id, lambda x: x)
            )

    @lazy_property
    def ex_equipment_type_to_clan_battle_ex(self) -> Dict[int, int]:
        return { # 只有每个类别的会战装备
            ex.category: ex.ex_equipment_id for ex in self.ex_equipment_data.values() if ex.clan_battle_equip_flag == 1 and ex.rarity == 3
        }

    @lazy_property
    def ex_equipment_enhance_data(self) -> Dict[int, Dict[int, ExEquipmentEnhanceDatum]]:
        with self.dbmgr.session() as db:
            return (
                ExEquipmentEnhanceDatum.query(db)
                .group_by(lambda x: x.rarity)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(lambda x: x.enhance_level, lambda x: x))
            )

    @lazy_property
    def ex_equipment_enhance_max_star_by_rank(self) -> Dict[int, Dict[int, int]]:
        with self.dbmgr.session() as db:
            return (
                ExEquipmentEnhanceDatum.query(db)
                .group_by(lambda x: x.rarity)
                .to_dict(lambda x: x.key,
                         lambda x: x.group_by(lambda y: y.rankup_level)
                         .to_dict(lambda y: y.key, lambda y: y.max(lambda z: z.enhance_level).enhance_level))
            )

    @lazy_property
    def ex_event_data(self) -> Dict[int, TravelExEventDatum]:
        with self.dbmgr.session() as db:
            return (
                TravelExEventDatum.query(db)
                .to_dict(lambda x: x.still_id, lambda x: x)
            )

    @lazy_property
    def travel_area_data(self) -> Dict[int, TravelAreaDatum]:
        with self.dbmgr.session() as db:
            return (
                TravelAreaDatum.query(db)
                .to_dict(lambda x: x.travel_area_id, lambda x: x)
            )

    @lazy_property
    def travel_top_event_drama(self) -> Dict[int, List[TravelTopEventDrama]]:
        with self.dbmgr.session() as db:
            return (
                TravelTopEventDrama.query(db)
                .group_by(lambda x: x.drama_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    @lazy_property
    def travel_round_event_data(self) -> Dict[int, Dict[int, TravelRoundEventDatum]]:
        with self.dbmgr.session() as db:
            return (
                TravelRoundEventDatum.query(db)
                .group_by(lambda x: x.round_event_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(
                    lambda x: x.round, lambda x: x
                ))
            )

    @lazy_property
    def travel_quest_data(self) -> Dict[int, TravelQuestDatum]:
        with self.dbmgr.session() as db:
            return (
                TravelQuestDatum.query(db)
                .to_dict(lambda x: x.travel_quest_id, lambda x: x)
            )

    @lazy_property
    def quest_name(self) -> Dict[int, str]:
        ret = {}
        with self.dbmgr.session() as db:
            ret = (
                QuestDatum.query(db)
                .concat(HatsuneQuest.query(db))
                .concat(SevenQuestDatum.query(db))
                .concat(ShioriQuest.query(db))
                .concat(TrainingQuestDatum.query(db))
                .concat(TalentQuestDatum.query(db))
                .concat(MirageNemesisQuestDisplay.query(db))
                .concat(MirageFloorQuestDisplay.query(db))
                .to_dict(lambda x: x.quest_id, lambda x: x.quest_name)
            )
        ret.update(
            {x.travel_quest_id :x.travel_quest_name for x in self.travel_quest_data.values()}
        )
        ret.update(
            {x.quest_id: f"{x.quest_name}-{eDifficulty(x.difficulty).name}" for xs in self.abyss_quest_info.values() for x in xs}
        )
        return ret

    @lazy_property
    def shop_static_price_group(self) -> Dict[int, List[ShopStaticPriceGroup]]:
        with self.dbmgr.session() as db:
            return (
                ShopStaticPriceGroup.query(db)
                .group_by(lambda x: x.price_group_id)
                .to_dict(lambda x: x.key, lambda x: x.to_list())
            )

    ex_rarity_name = {
        1: '铜',
        2: '银',
        3: '金',
        4: '粉',
        5: '彩'
    }

    @lazy_property
    def shiori_event_quests(self) -> Dict[int, Dict[int, ShioriQuest]]:
        with self.dbmgr.session() as db:
            return (
                ShioriQuest.query(db)
                .group_by(lambda x: x.event_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(lambda x: x.quest_id, lambda x: x))
            )

    @lazy_property
    def talent_quest_area_data(self) -> Dict[int, TalentQuestAreaDatum]:
        with self.dbmgr.session() as db:
            return (
                TalentQuestAreaDatum.query(db)
                .to_dict(
                    lambda x: x.area_id, lambda x: x
                )
            )

    @lazy_property
    def talent_quests_data(self) -> Dict[int, Dict[int, TalentQuestDatum]]:
        with self.dbmgr.session() as db:
            return (
                TalentQuestDatum.query(db)
                .group_by(lambda x: x.area_id)
                .to_dict(
                    lambda x: x.key,
                    lambda x: x.to_dict(lambda x: x.quest_id, lambda x: x),
                )
            )

    @lazy_property
    def experience_knight_rank(self) -> Dict[int, ExperienceKnightRank]:
        with self.dbmgr.session() as db:
            return (
                ExperienceKnightRank.query(db) 
                .to_dict(
                    lambda x: x.knight_rank,
                    lambda x: x.total_exp
                )
            )

    @lazy_property
    def talents(self) -> Dict[int, Talent]:
        with self.dbmgr.session() as db:
            return (
                Talent.query(db)
                .to_dict(lambda x: x.talent_id, lambda x: x)
            )

    @lazy_property
    def talent_level_material(self) -> Dict[int, TalentLevelMaterial]:
        with self.dbmgr.session() as db:
            return (
                TalentLevelMaterial.query(db)
                .to_dict(lambda x: x.talent_id, lambda x: x)
            )

    @lazy_property
    def talent_skill_node(self) -> Dict[int, TalentSkillNode]:
        with self.dbmgr.session() as db:
            return (
                TalentSkillNode.query(db)
                .to_dict(lambda x: x.node_id, lambda x: x)
            )

    @lazy_property
    def team_skill_enhance_level(self) -> Dict[int, TeamSkillEnhanceLevel]:
        with self.dbmgr.session() as db:
            return (
                TeamSkillEnhanceLevel.query(db)
                .to_dict(lambda x: x.enhance_level_id, lambda x: x)
            )

    @lazy_property
    def team_skill_node(self) -> Dict[int, TeamSkillNode]:
        with self.dbmgr.session() as db:
            return (
                TeamSkillNode.query(db)
                .to_dict(lambda x: x.node_id, lambda x: x)
            )

    @lazy_property
    def experience_talent_level(self) -> Dict[int, ExperienceTalentLevel]:
        with self.dbmgr.session() as db:
            return (
                ExperienceTalentLevel.query(db)
                .to_dict(lambda x: x.talent_level, lambda x: x)
            )

    @lazy_property
    def mirage_setting(self) -> Dict[int, MirageSetting]:
        with self.dbmgr.session() as db:
            return (
                MirageSetting.query(db)
                .to_dict(lambda x: x.id, lambda x: x)
            )

    @lazy_property
    def mirage_nemesis_quest(self) -> Dict[int, Dict[int, MirageNemesisQuest]]:
        with self.dbmgr.session() as db:
            return (
                MirageNemesisQuest.query(db)
                .group_by(lambda x: x.nemesis_id)
                .to_dict(lambda x: x.key, lambda x: x.to_dict(
                    lambda x: x.area_level, lambda x: x
                ))
            )

    @lazy_property
    def mirage_floor_setting(self) -> Dict[int, MirageFloorSetting]:
        with self.dbmgr.session() as db:
            return (
                MirageFloorSetting.query(db)
                .to_dict(lambda x: x.floor_num, lambda x: x)
            )

    @lazy_property
    def mirage_nemesis_area(self) -> Dict[int, MirageNemesisArea]:
        with self.dbmgr.session() as db:
            return (
                MirageNemesisArea.query(db)
                .to_dict(lambda x: x.nemesis_id, lambda x: x)
            )

    @lazy_property
    def alces_story(self) -> Dict[int, AlcesStory]:
        with self.dbmgr.session() as db:
            return (
                AlcesStory.query(db)
                .to_dict(lambda x: x.story_id, lambda x: x)
            )

    @lazy_property
    def alces_cost(self) -> Dict[ItemType, AlcesCost]:
        with self.dbmgr.session() as db:
            return (
                AlcesCost.query(db)
                .to_dict(lambda x: (x.type, x.item_id), lambda x: x)
            )

    @lazy_property
    def unit_role_type(self) -> Dict[int, UnitRoleType]:
        with self.dbmgr.session() as db:
            return (
                UnitRoleType.query(db)
                .to_dict(lambda x: x.unit_role_id, lambda x: x)
            )

    def get_mirage_setting(self) -> MirageSetting:
        max_id = max(self.mirage_setting.keys(), default=1)
        return self.mirage_setting[max_id]

    def get_ex_equip_star_from_pt(self, id: int, pt: int) -> int:
        rarity = self.get_ex_equip_rarity(id)
        star = max([star for star, enhancement_data in self.ex_equipment_enhance_data[rarity].items() if enhancement_data.total_point <= pt], default=0)
        return star

    def get_ex_equip_enhance_pt(self, id: int, pt: int, star: int) -> int:
        rarity = self.get_ex_equip_rarity(id)
        return self.ex_equipment_enhance_data[rarity][star].total_point - pt

    def get_ex_equip_enhance_mana(self, id: int, pt: int, star: int) -> int:
        rarity = self.get_ex_equip_rarity(id)
        now_star = self.get_ex_equip_star_from_pt(id, pt)
        mana = 0
        for s in range(now_star + 1, star + 1):
            mana += self.ex_equipment_enhance_data[rarity][s].needed_mana * (self.ex_equipment_enhance_data[rarity][s].total_point - pt)
            pt = self.ex_equipment_enhance_data[rarity][s].total_point
        return mana

    def get_ex_equip_max_star(self, id: int, rank: int) -> int:
        rarity = self.get_ex_equip_rarity(id)
        return self.ex_equipment_enhance_max_star_by_rank[rarity][rank]

    def get_ex_equip_rarity(self, id: int) -> int:
        return self.ex_equipment_data[id].rarity

    def get_ex_equip_max_rank(self, id: int) -> int:
        return max(self.ex_equipment_rankup_data.get(self.get_ex_equip_rarity(id), {}).keys(), default=0)

    def get_ex_equip_rarity_name(self, id: int) -> str:
        return self.ex_rarity_name[self.get_ex_equip_rarity(id)]

    def get_ex_equip_sub_status(self, ex_equip_id: int, sub_status: List[ExtraEquipSubStatus]) -> Dict[int, int]:
        data = Counter()
        group = self.ex_equipment_sub_status_group[ex_equip_id]
        sub_status_data = self.ex_equipment_sub_status[group.group_id]
        for status in sub_status or []:
            data[status.status] += sub_status_data[status.status].step_value(status.step)
        return data

    def get_ex_equip_sub_status_str(self, ex_equip_id: int, sub_status: List[ExtraEquipSubStatus]) -> str:
        data = self.get_ex_equip_sub_status(ex_equip_id, sub_status)
        msg = []
        for param, count in sorted(data.items()):
            en_name = UnitAttribute.index2name.get(eParamType(param), f"unknown_param_{param}")
            name = UnitAttribute.index2ch.get(eParamType(param), f"未知属性{param}")
            is_present = UnitAttribute.is_present.get(en_name, False)
            if is_present:
                count /= 100
                msg.append(f"{name}x{count:.2f}%")
            else:
                msg.append(f"{name}x{count}")

        if not msg:
            return '空'
        return '/'.join(msg)

    def get_ex_equip_rankup_cost(self, id: int, start_rank: int, end_rank: int) -> int:
        rarity = self.get_ex_equip_rarity(id)
        if rarity not in self.ex_equipment_rankup_data:
            return 0
        return sum((self.ex_equipment_rankup_data[rarity][rank].consume_gold for rank in self.ex_equipment_rankup_data[rarity] if start_rank < rank <= end_rank), 0)

    def get_inventory_name(self, item: InventoryInfo) -> str:
        try:
            if item.type == eInventoryType.ExtraEquip:
                return f"{self.get_ex_equip_rarity_name(item.id)}{item.ex_equip.rank}-" + self.inventory_name[(item.type, item.id)] 
            return self.inventory_name[(item.type, item.id)]
        except:
            return f"未知物品({item.id})"

    def get_inventory_name_san(self, item: ItemType) -> str:
        try:
            return self.inventory_name[(item[0], item[1])]
        except:
            return f"未知物品({item[0]}, {item[1]})"

    def get_ex_equip_name(self, item: int, rank: int = -1) -> str:
        try:
            return f"{self.ex_rarity_name[self.ex_equipment_data[item].rarity]}{rank if rank != -1 else ''}-" + self.inventory_name[(eInventoryType.ExtraEquip, item)] 
        except:
            return f"未知ex装备({item})"

    def get_unit_name(self, unit_id: int) -> str:
        try:
            if unit_id // 100 in CHARA_NICKNAME:
                return CHARA_NICKNAME[unit_id // 100]
            return self.inventory_name[(eInventoryType.Unit, unit_id)]
        except:
            return f"未知角色({unit_id})"

    def get_equip_name(self, equip_id: int) -> str:
        try:
            return self.inventory_name[(eInventoryType.Equip, equip_id)]
        except:
            return f"未知装备({equip_id})"

    def get_item_name(self, item_id: int) -> str:
        try:
            return self.inventory_name[(eInventoryType.Item, item_id)]
        except:
            return f"未知物品({item_id})"

    def get_room_item_name(self, item_id: int) -> str:
        try:
            return self.inventory_name[(eInventoryType.RoomItem, item_id)]
        except:
            return f"未知房间物品({item_id})"

    def get_quest_name(self, quest_id: int) -> str:
        try:
            if quest_id in self.travel_quest_data:
                area = self.travel_quest_data[quest_id].travel_area_id % 10
                quest = self.travel_quest_data[quest_id].travel_quest_id % 10
                return f"{area}-{quest}图"
            else:
                return self.quest_name[quest_id]
        except:
            return f"未知关卡({quest_id})"

    def is_seven_event(self, event_id: int) -> bool:
        return event_id in self.seven_schedule

    def get_event_quest_order(self, quest: Union[HatsuneQuest, SevenQuestDatum]) -> int:
        if isinstance(quest, HatsuneQuest):
            return quest.quest_seq
        return quest.quest_index

    def is_event_quest_available(self, quest: Union[HatsuneQuest, SevenQuestDatum]) -> bool:
        if isinstance(quest, HatsuneQuest):
            return True
        if quest.condition_time == '0':
            return True
        return apiclient.datetime >= self.parse_time(quest.condition_time)

    def get_event_quests(self, event_id: int) -> List[Union[HatsuneQuest, SevenQuestDatum]]:
        return [quest for quest in self.event_quest_data.get(event_id, []) if self.is_event_quest_available(quest)]

    def get_event_normal_quests(self, event_id: int) -> List[int]:
        return [quest.quest_id for quest in self.get_event_quests(event_id) if quest.daily_limit == 0]

    def get_event_hard_quests(self, event_id: int) -> List[int]:
        return [quest.quest_id for quest in self.get_event_quests(event_id) if quest.daily_limit > 0]

    def get_event_normal_quest(self, event_id: int, index: int) -> Optional[int]:
        quests = self.get_event_normal_quests(event_id)
        return quests[index - 1] if 1 <= index <= len(quests) else None

    def get_event_hard_quest(self, event_id: int, index: int) -> Optional[int]:
        quests = self.get_event_hard_quests(event_id)
        return quests[index - 1] if 1 <= index <= len(quests) else None

    def get_event_gacha_id(self, event_id: int) -> int:
        if self.is_seven_event(event_id):
            return self.seven_schedule[event_id].gacha_id
        return event_id

    def get_event_gacha_ticket_id(self, event_id: int) -> int:
        if self.is_seven_event(event_id):
            return self.seven_schedule[event_id].gacha_ticket_id
        return self.hatsune_item[event_id].gacha_ticket_id

    def get_event_schedule_id(self, event_id: int) -> int:
        return self.seven_schedule[event_id].schedule_id

    def get_seven_mission_type(self, event_id: int, mission) -> int:
        schedule = self.seven_schedule[event_id]
        common = self.seven_common_mission.get((schedule.mission_group_id, mission.mission_id))
        if common:
            return common.mission_type

        unique = self.seven_unique_mission.get((event_id, mission.mission_id))
        if unique:
            return unique.mission_type

        raise KeyError(f"无法确定seven活动任务类型: {event_id}:{mission.mission_id}")

    def is_daily_mission(self, mission_id: int) -> bool:
        return mission_id in self.daily_mission_data or mission_id in self.season_pack

    def is_stationary_mission(self, mission_id: int) -> bool:
        return mission_id in self.stationary_mission_data

    def is_emblem_mission(self, mission_id: int) -> bool:
        return mission_id in self.emblem_mission_data

    def is_ex_equip(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.ExtraEquip

    def is_clan_ex_equip(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.ExtraEquip and self.ex_equipment_data[item[1]].clan_battle_equip_flag == 1

    def is_exp_upper(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 20000 and item[1] < 21000

    def is_equip_upper(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 22000 and item[1] < 23000

    def is_unit_memory(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 31000 and item[1] < 32000

    def is_unit_pure_memory(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 32000 and item[1] < 33000

    def is_equip(self, item: ItemType, uncraftable_only: bool = False) -> bool:
        return item[0] == eInventoryType.Equip and (item[1] >= 101000 and item[1] < 140000 or item[1] > 160000) and (not uncraftable_only or not self.is_equip_craftable(item))

    def is_equip_raw_ore(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Equip and item[1] >= 150001 and item[1] < 160000

    def is_equip_craftable(self, item: ItemType) -> bool:
        return item in self.equip_craft

    def is_equip_glow_ball(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 21900 and item[1] < 21950

    def is_unique_equip_glow_ball(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 21950 and item[1] < 22000

    def is_talent_material(self, item: ItemType) -> bool:
        return item[0] == eInventoryType.Item and item[1] >= 25011 and item[1] < 25103

    def is_room_item_level_upable(self, team_level: int, item: RoomUserItem, now: int) -> bool:
        return (item.room_item_level < self.room_item[item.room_item_id].max_level and 
                item.room_item_level in self.room_item_detail[item.room_item_id] and
                team_level >= self.room_item_detail[item.room_item_id][item.room_item_level].lvup_trigger_value and 
                (item.level_up_end_time is None or item.level_up_end_time < now))

    def is_normal_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 11

    def is_hard_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 12

    def is_very_hard_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 13

    def is_heart_piece_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 18

    def is_star_cup_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 19

    def is_hatsune_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 10

    def is_event_quest(self, quest_id: int) -> bool:
        return self.is_hatsune_quest(quest_id) and quest_id in self.quest_to_event

    def is_talent_quest(self, quest_id: int) -> bool:
        top = quest_id // 1000000
        return top >= 81 and top <= 85

    def is_abyss_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 92

    def is_hatsune_normal_quest(self, quest_id: int) -> bool:
        return self.is_event_normal_quest(quest_id)

    def is_hatsune_hard_quest(self, quest_id: int) -> bool:
        return self.is_event_hard_quest(quest_id)

    def is_event_normal_quest(self, quest_id: int) -> bool:
        return self.is_event_quest(quest_id) and self.quest_info[quest_id].daily_limit == 0

    def is_event_hard_quest(self, quest_id: int) -> bool:
        return self.is_event_quest(quest_id) and self.quest_info[quest_id].daily_limit > 0

    def is_shiori_quest(self, quest_id: int) -> bool:
        return quest_id // 1000000 == 20

    def is_shiori_normal_quest(self, quest_id: int) -> bool:
        return self.is_shiori_quest(quest_id) and (quest_id // 100) % 10 == 1

    def is_shiori_hard_quest(self, quest_id: int) -> bool:
        return self.is_shiori_quest(quest_id) and (quest_id // 100) % 10 == 2

    def is_heart_piece_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.ITEM_DROP_AMOUNT_UNIQUE_EQUIP

    def is_star_cup_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.ITEM_DROP_AMOUNT_HIGH_RARITY_EQUIP

    def is_normal_quest_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.ITEM_DROP_AMOUNT_NORMAL

    def is_hard_quest_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.ITEM_DROP_AMOUNT_HARD

    def is_very_hard_quest_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.ITEM_DROP_AMOUNT_VERY_HARD

    def is_normal_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_NORMAL \
                or self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_BOTH

    def is_hard_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_HARD \
                or self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_BOTH

    def is_very_hard_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_VERY_HARD

    def is_heart_piece_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_UNIQUE_EQUIP

    def is_star_cup_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_HIGH_RARITY_EQUIP

    def is_hatsune_normal_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_HATSUNE_NORMAL \
                or self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_HATSUNE_BOTH

    def is_hatsune_hard_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_HATSUNE_HARD \
                or self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_HATSUNE_BOTH

    def is_shiori_normal_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_SHIORI_NORMAL

    def is_shiori_hard_quest_stamina_half_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.HALF_STAMINA_SHIORI_HARD

    def is_dungeon_mana_campaign(self, campaign_id: int) -> bool:
        return self.campaign_schedule[campaign_id].campaign_category == eCampaignCategory.GOLD_DROP_AMOUNT_DUNGEON

    def get_campaign_times(self, campaign_id: int) -> float:
        return self.campaign_schedule[campaign_id].value

    def get_active_hatsune(self) -> List[HatsuneSchedule]:
        now = apiclient.datetime
        return flow(self.hatsune_schedule.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.end_time)) \
                .to_list()

    def get_active_seven(self) -> List[SevenSchedule]:
        now = apiclient.datetime
        return flow(self.seven_schedule.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.end_time)) \
                .to_list()

    def get_active_mre_schedules(self) -> List[MreSchedule]:
        now = apiclient.datetime
        return flow(self.mre_schedule_by_id.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.end_time)) \
                .to_list()

    def get_active_event(self) -> List[Union[HatsuneSchedule, SevenSchedule]]:
        return self.get_active_hatsune() + self.get_active_seven()

    def get_active_hatsune_id(self) -> List[int]:
        active_hatsune = self.get_active_event()
        return [event.event_id for event in active_hatsune]

    def get_active_hatsune_name(self) -> List[str]:
        active_hatsune = self.get_active_event()
        return [f"{event.event_id}:{db.event_name.get(event.event_id, event.event_id)}" for event in active_hatsune]

    def get_open_hatsune(self) -> List[HatsuneSchedule]:
        now = apiclient.datetime
        return flow(self.hatsune_schedule.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.close_time)) \
                .to_list()

    def get_open_event(self) -> List[Union[HatsuneSchedule, SevenSchedule]]:
        return self.get_open_hatsune() + self.get_active_seven()

    def get_active_abyss(self) -> List[AbyssSchedule]:
        now = apiclient.datetime
        return flow(self.abyss_schedule.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.end_time)) \
                .to_list()

    def get_abyss_bosses(self, abyss_id: int) -> List[AbyssBossDatum]:
        return flow(self.abyss_boss_data.values()) \
                .where(lambda x: x.abyss_id == abyss_id) \
                .to_list()

    def get_active_seasonpass(self) -> List[SeasonpassFoundation]:
        now = apiclient.datetime
        return flow(self.seasonpass_foundation.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.limit_time)) \
                .to_list()

    def get_open_seasonpass(self) -> List[SeasonpassFoundation]:
        now = apiclient.datetime
        return flow(self.seasonpass_foundation.values()) \
                .where(lambda x: now >= self.parse_time(x.start_time) and now <= self.parse_time(x.end_time)) \
                .to_list()

    def seasonpass_level_reward_full_sign(self, level: int, VIP: int) -> int:
        ret = 0
        if self.seasonpass_level_reward[level].free_reward_num:
            ret |= 1
        if VIP and self.seasonpass_level_reward[level].charge_reward_num_1:
            ret |= 2
        if VIP and self.seasonpass_level_reward[level].charge_reward_num_2:
            ret |= 4
        ret = ret + level * 10
        return ret

    def get_newest_tower_id(self) -> int:
        return max(self.tower_schedule, key = lambda x: self.tower_schedule[x].start_time)

    def max_total_love(self, rarity: int) -> Tuple[int, int]:
        love_info: Tuple[int, int] = (0, 0)
        for key, value in self.love_char.items():
            if rarity >= key:
                love_info = max(love_info, value)
        return love_info

    def is_target_time(self, schedule: List[Tuple[datetime.datetime, datetime.datetime]], now: Union[None, datetime.datetime] = None) -> bool:
        if now is None:
            now = apiclient.datetime
        for start_time, end_time in schedule:
            if now >= start_time and now <= end_time:
                return True
        return False

    def is_campaign(self, campaign: str, now: Union[None, datetime.datetime] = None, level: int = 999) -> bool:
        now = apiclient.datetime if now is None else now
        tomorrow = now + datetime.timedelta(days = 1)
        half_day = datetime.timedelta(hours = 7)
        n3 = (flow(self.campaign_schedule.values())
                .where(lambda x: self.is_normal_quest_campaign(x.id) and x.value >= 3000 and self.is_level_effective_scope_in_campaign(level, x.id))
                .select(lambda x: (db.parse_time(x.start_time), db.parse_time(x.end_time)))
                .to_list()
              )
        h3 = (flow(self.campaign_schedule.values())
                .where(lambda x: self.is_hard_quest_campaign(x.id) and x.value >= 3000)
                .select(lambda x: (db.parse_time(x.start_time), db.parse_time(x.end_time)))
                .to_list()
             )
        is_afternoon = now >= self.get_start_time(now) + half_day
        campaign_list = {
            "n3以上前夕": lambda: not self.is_target_time(n3, now) and self.is_target_time(n3, tomorrow),
            "n3以上首日午前": lambda: self.is_target_time(n3, now) and not self.is_target_time(n3, now - half_day),
            "h3以上前夕": lambda: not self.is_target_time(h3, now) and self.is_target_time(h3, tomorrow),
            "会战前夕": lambda: not self.is_clan_battle_time(now) and self.is_clan_battle_time(tomorrow),
            "会战前夕午后": lambda: not self.is_clan_battle_time(now) and self.is_clan_battle_time(tomorrow) and is_afternoon,
            "会战期间": lambda: self.is_clan_battle_time(now),
            "会战期间午后": lambda: self.is_clan_battle_time(now) and is_afternoon,
            "总是执行": lambda: True,
        }
        if campaign not in campaign_list:
            raise ValueError(f"不支持的庆典查询：{campaign}")
        return campaign_list[campaign]()

    def is_level_effective_scope_in_campaign(self, level: int, campaign_id: int) -> bool:
        lv_from = self.campaign_schedule[campaign_id].lv_from
        lv_to = self.campaign_schedule[campaign_id].lv_to
        return lv_from <= level and \
                (lv_to == -1 or level <= lv_to)

    def is_quest_effective_scope_in_campaign(self, quest_id: int, campaign_id: int) -> bool:
        beginner_id = self.campaign_schedule[campaign_id].beginner_id
        if beginner_id == 0: return True
        id_from = self.campaign_beginner_data[beginner_id].id_from
        id_to = self.campaign_beginner_data[beginner_id].id_to
        return id_from <= quest_id and quest_id <= id_to

    def schedule_entries(self) -> List[dict]:
        """字段化全部日程（纯静态红标数据，不依赖账号/登录）。半月刊 module 与网站 API 共用此单一来源。
        每条：{key, category, start_time, end_time, description}
        - key: 稳定唯一标识（"类别:行主键"，hatsune+seven 同 event_id 时加 #序号），通知侧用它做已读去重
        - category: 语义类别（公会战/特别地下城/庆典/活动/...），调用方按需过滤
        - description: 与半月刊渲染文本一致的展示文案；扭蛋 fes 池带 fes| 前缀（渲染侧需剥离，见 half_schedule.do_task）
        """
        from ..module.modules.nologin import (
            ClanBattlePeriod, SecretDungeonSchedule, GachaDatum, CampaignSchedule,
            CampaignFreegacha, HatsuneSchedule, TowerSchedule, TdfSchedule,
            ColosseumScheduleData, DomeScheduleData, AbyssSchedule, CaravanSchedule,
            CharaFortuneSchedule, LoginBonusDatum, SeasonpassFoundation,
        )

        # (来源表, 工厂)；与半月刊原 schedule_sources 清单一致（顺序即渲染组内顺序）
        sources = [
            (self.clan_battle_period, lambda x: ClanBattlePeriod(x.start_time, x.end_time, "公会战")),
            (self.clan_battle_period, lambda x: ClanBattlePeriod(x.result_start, x.result_end, "公会战排名公示")),
            (self.secret_dungeon_schedule, lambda x: SecretDungeonSchedule(x.start_time, x.end_time, "特别地下城")),
            (self.seasonpass_foundation, lambda x: SeasonpassFoundation(x.name, x.start_time, x.end_time, "季卡")),
            (self.gacha_data, lambda x: GachaDatum(x.gacha_id, x.exchange_id, x.start_time, x.end_time, "扭蛋")),
            (self.campaign_schedule, lambda x: CampaignSchedule(x.id, x.campaign_category, x.value, x.start_time, x.end_time, "庆典")),
            (self.campaign_free_gacha, lambda x: CampaignFreegacha(x.campaign_id, x.start_time, x.end_time, "免费十连")),
            (self.hatsune_schedule, lambda x: HatsuneSchedule(x.event_id, x.start_time, x.end_time, "活动")),
            (self.seven_schedule, lambda x: HatsuneSchedule(x.event_id, x.start_time, x.end_time, "活动")),
            (self.tower_schedule, lambda x: TowerSchedule(x.start_time, x.end_time, "露娜塔")),
            (self.tdf_schedule, lambda x: TdfSchedule(x.start_time, x.end_time, "次元断层")),
            (self.chara_fortune_schedule, lambda x: CharaFortuneSchedule(x.name, x.start_time, x.end_time, "赛马")),
            (self.login_bonus_data, lambda x: LoginBonusDatum(x.name, x.start_time, x.end_time, "登录奖励")),
            (self.colosseum_schedule_data, lambda x: ColosseumScheduleData(x.start_time, x.end_time, "斗技场")),
            (self.caravan_schedule, lambda x: CaravanSchedule(x.season_id, x.start_time, x.end_time, "驾车游")),
            (self.dome_schedule_data, lambda x: DomeScheduleData(x.start_time, x.end_time, "新斗技场")),
            (self.abyss_schedule, lambda x: AbyssSchedule(x.talent_id, x.start_time, x.end_time, "深渊讨伐战")),
        ]

        entries: List[dict] = []
        counters: Counter = Counter()
        order = 0
        for table, factory in sources:
            # key 生成必须在 enabled 过滤之前：行从 enabled 转 disabled 时，后续行 #n 不得漂移
            for row_key, row in table.items():
                schedule = factory(row)
                # key = 语义类别 + 行主键（dict 键即行主键，不取 name 等文本列——防改名/含分隔符导致 key 漂移）
                base_key = ':'.join([schedule.description, str(row_key)])
                counters[base_key] += 1
                stable_key = base_key if counters[base_key] == 1 else base_key + '#' + str(counters[base_key])
                if not schedule.enabled:
                    continue
                desc = schedule.get_description()
                # 扭蛋条目：官方池名 gacha_name 含 フェス/FES 判定为 fes 池，织入标记供通知侧折叠（只留第一人 + fes扭蛋）；
                # 渲染侧（half_schedule.do_task）负责剥离前缀，保证半月刊输出 parity
                if schedule.description == "扭蛋":
                    gacha_name = row.gacha_name or ''
                    if ('フェス' in gacha_name) or ('FES' in gacha_name.upper()):  # 宽松子串匹配是有意的
                        desc = 'fes|' + desc
                entries.append({
                    'key': stable_key,
                    'category': schedule.description,
                    'start_time': self.format_date(self.parse_time(schedule.start_time)),
                    'end_time': self.format_date(self.parse_time(schedule.end_time)),
                    'description': desc,
                    '_order': order,
                })
                order += 1
        # 排序与半月刊旧实现一致：(start, end, 源清单顺序)——不得用 key 码点序，否则组内顺序漂移破坏 parity
        entries.sort(key=lambda e: (e['start_time'], e['end_time'], e['_order']))
        for e in entries:
            e.pop('_order')
        return entries

    def is_clan_battle_time(self, now: Union[None, datetime.datetime] = None) -> bool:
        schedule = [(db.parse_time(schedule.start_time), db.parse_time(schedule.end_time)) 
                    for schedule in self.clan_battle_period.values()]
        return self.is_target_time(schedule, now)

    def is_cf_time(self, now: Union[None, datetime.datetime] = None) -> bool:
        schedule = [(db.parse_time(schedule.start_time), db.parse_time(schedule.end_time)) 
                    for schedule in self.chara_fortune_schedule.values()]
        return self.is_target_time(schedule, now)

    def is_secret_dungeon_time(self) -> bool:
        schedule = [(db.parse_time(schedule.start_time), db.parse_time(schedule.end_time)) 
                    for schedule in self.secret_dungeon_schedule.values()]
        return self.is_target_time(schedule)

    def get_open_secret_dungeon_area(self) -> int:
        schedule = [schedule.dungeon_area_id 
                    for schedule in self.secret_dungeon_schedule.values() if self.is_target_time([(db.parse_time(schedule.start_time), db.parse_time(schedule.end_time))])]
        assert len(schedule) == 1
        return schedule[0]

    def parse_time(self, time: Union[int, str]) -> datetime.datetime:
        try:
            return datetime.datetime.fromtimestamp(int(time))
        except:
            pass

        for timeformat in ['%Y/%m/%d %H:%M:%S', '%Y/%m/%d %H:%M', '%Y/%m/%d', '%Y-%m-%dT%H:%M:%S.%fZ', '%Y-%m-%dT%H:%M:%SZ', '%Y%m%d%H%M%S']:
            try:
                return datetime.datetime.strptime(str(time), timeformat)
            except:
                pass
        raise ValueError(f"无法解析时间：{time}")

    def format_time(self, time: datetime.datetime) -> str:
        return time.strftime("%Y/%m/%d %H:%M:%S")

    def format_date(self, time: datetime.datetime) -> str:
        return time.strftime("%Y/%m/%d")

    def format_time_safe(self, time: datetime.datetime) -> str:
        return time.strftime("%Y%m%d%H%M%S")

    def format_second(self, total_seconds: int) -> str:
        time_delta = datetime.timedelta(seconds=total_seconds)
        hours, remainder = divmod(time_delta.total_seconds(), 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{int(hours)}:{int(minutes):02}:{int(seconds):02}"

    def get_start_time(self, time: datetime.datetime) -> datetime.datetime:
        shift_time = datetime.timedelta(hours = 5);

        time -= shift_time
        time -= datetime.timedelta(hours = time.hour, minutes = time.minute, seconds = time.second, microseconds = time.microsecond)
        time += shift_time

        return time

    def is_today(self, time: datetime.datetime) -> bool:
        now = apiclient.datetime
        today = self.get_start_time(time)
        tomorrow = today + datetime.timedelta(days = 1)
        return today <= now and now < tomorrow

    def get_today_start_time(self) -> datetime.datetime:
        return self.get_start_time(apiclient.datetime)

    def get_rarity_memory_demand(self, unit_id: int, start_rarity: int, target_rarity: int, token: ItemType) -> int:
        return (
            flow(self.rarity_up_required[unit_id].items())
            .where(lambda x: x[0] > start_rarity and x[0] <= target_rarity)
            .select(lambda x: x[1][token])
            .sum()
        )

    def get_unique_equip_material_demand(self, unit_id: int, slot_id:int, start_rank:int, target_rank: int) -> typing.Counter[ItemType]: 
        if unit_id not in db.unit_unique_equip[slot_id]:
            return Counter() 
        equip_id = db.unit_unique_equip[slot_id][unit_id].equip_id
        return (
            flow(db.unique_equip_required[equip_id].items())
            .where(lambda x: x[0] >= start_rank and x[0] < target_rank)
            .select(lambda x: x[1])
            .sum(seed = Counter())
        )

    def get_rank_promote_equip_demand(self, unit_id: int, start_rank: int, start_rank_equip_slot: List[bool], target_rank, target_rank_equip_slot: List[bool]) -> typing.Counter[ItemType]: # 都是整装
        ret = (
            (flow(self.unit_promotion_equip_count[unit_id].items())
            .where(lambda x: x[0] >= start_rank and x[0] < target_rank)
            .select(lambda x: x[1])
            .sum(seed=Counter())) +
            Counter((eInventoryType(eInventoryType.Equip), int(getattr(self.unit_promotion[unit_id][target_rank], f"equip_slot_{i}"))) for i in range(1, 7) if target_rank_equip_slot[i - 1]) -
            Counter((eInventoryType(eInventoryType.Equip), int(getattr(self.unit_promotion[unit_id][start_rank], f"equip_slot_{i}"))) for i in range(1, 7) if start_rank_equip_slot[i - 1])
            )
        return ret

    def craft_equip(self, source: typing.Counter[ItemType]) -> Tuple[typing.Counter[ItemType], int]: # 返回剩余的材料和消耗的mana
        result: typing.Counter[ItemType] = Counter()
        mana = 0

        queue = SimpleQueue()
        for key, value in source.items():
            queue.put((key, value)) # ItemType, count
        
        while not queue.empty():
            key, value = queue.get()
            if key in self.equip_craft:
                for token in self.equip_craft[key]:
                    queue.put((token[0], token[1] * value))
                mana += self.equip_craft_mana[key] * value
            else:
                result[key] += value

        return result, mana

    def get_redeem_unit_slot_info(self, unit_id: int, slot_id: int) -> RedeemUnit:
        return self.redeem_unit[unit_id][slot_id]

    def get_promotion_demand_level(self, unit_id: int, traget_rank: int) -> int:
        equips = self.get_rank_promote_equip_demand(unit_id, 1, [False] * 6, traget_rank, [False] * 6)
        return max(self.equip_data[id].require_level for (_, id) in equips.keys())

    def get_skill_up_cost(self, start_level: int, target_level: int) -> int:
        return sum(self.skill_cost[i] for i in range(start_level + 1, target_level + 1))

    def get_level_up_total_exp(self, target_level: int) -> int:
        return self.experience_unit[target_level]

    def query_knight_exp_rank(self, target_value: int) -> int:
        target_rank = max(  
            (rank for rank, exp in self.experience_knight_rank.items() if target_value >= exp),  
            default=1  
        )  

        return target_rank

    def get_gacha_temp_ticket(self) -> List[int]:
        now = apiclient.datetime
        return flow(self.gacha_temp_ticket) \
            .where(lambda x: self.parse_time(x.start_time) <= now and now <= self.parse_time(x.end_time)) \
            .select(lambda x: x.item_id) \
            .to_list()

    def get_cur_gacha(self) -> List[str]:
        now = apiclient.datetime
        return flow(self.gacha_data.values()) \
        .where(lambda x: self.parse_time(x.start_time) <= now and now <= self.parse_time(x.end_time)) \
        .select(lambda x: f"{x.gacha_id}: {x.gacha_name}-{x.pick_up_chara_text}") \
        .to_list()

    def get_mirai_gacha(self) -> List[str]:
        now = apiclient.datetime
        return flow(self.gacha_data.values()) \
        .where(lambda x: now <= self.parse_time(x.end_time)) \
        .select(lambda x: f"{x.gacha_id}: {x.gacha_name}-{x.pick_up_chara_text}") \
        .to_list()

    def get_raw_ore_of_equip(self, equip: typing.Counter[ItemType]) -> typing.Counter[ItemType]:
        ore_cnt = Counter()
        for e, cnt in equip.items():
            raw_ore = self.get_equip_raw_ore(e[1])
            ore_cnt[raw_ore] += cnt
        return ore_cnt

    def get_equip_raw_ore(self, equip_id: int) -> ItemType:
        promote_level = self.get_equip_promotion(equip_id)
        return self.equip_promotion_to_raw_ore[promote_level] if promote_level in self.equip_promotion_to_raw_ore else (eInventoryType.Equip, equip_id)

    def get_equip_promotion(self, equip_id: int) -> int:
        return self.equip_data[equip_id].promotion_level

    def get_equip_max_star(self, equip_id: int) -> int:
        return max(self.equipment_enhance_data[self.equip_data[equip_id].promotion_level].keys()) if self.equip_data[equip_id].promotion_level in self.equipment_enhance_data else 0

    def get_equip_star_pt(self, equip_id: int, star: int) -> int:
        equip = self.equip_data[equip_id]
        return self.equipment_enhance_data[equip.promotion_level][star].total_point

    def get_equip_star_from_pt(self, equip_id: int, enhancement_pt: int) -> int:
        equip = self.equip_data[equip_id]
        history_star = [star for star, enhancement_data in self.equipment_enhance_data[equip.promotion_level].items() if enhancement_data.total_point <= enhancement_pt]
        star = max([0] + history_star)
        return star

    def get_unique_equip_level_from_pt(self, equip_slot: int, enhancement_pt: int) -> int:
        histort_level = [star for star, enhancement_data in self.unique_equipment_enhance_data[equip_slot].items() if enhancement_data.total_point <= enhancement_pt]
        level = max(histort_level) if histort_level else 1
        return level

    def get_unique_equip_max_level_from_rank(self, equip_slot: int, rank: int) -> int:
        return self.unique_equip_rank[equip_slot][rank].enhance_level

    def get_unique_equip_rank_from_level(self, equip_slot: int, level: int) -> int:
        rank = self.unique_equipment_enhance_data[equip_slot][level].rank if level in self.unique_equipment_enhance_data[equip_slot] else 1
        return rank

    def get_unique_equip_rank_required_level(self, slot_id: int, unit_id: int, rank: int) -> int:
        rank -= 1 # db是从当前rank升下一级的花费限制，因此升到rank的限制来自于rank-1
        equip_id = db.unit_unique_equip[slot_id][unit_id].equip_id
        level = self.unique_equipment_rank_up[equip_id][rank].unit_level if rank > 0 else 1
        return level

    def get_unique_equip_enhance_mana(self, equip_slot:int, st_pt: int, ed_pt: int) -> int:
        middle = flow(self.unique_equipment_enhance_data[equip_slot].values()) \
            .where(lambda x: st_pt <= x.total_point < ed_pt) \
            .select(lambda x: x.needed_mana * x.needed_point) \
            .sum()
        prefix = flow(self.unique_equipment_enhance_data[equip_slot].values()) \
            .where(lambda x: x.total_point < st_pt) \
            .max(lambda x: x.total_point)
        if prefix:
            prefix = prefix.needed_mana * (st_pt - prefix.total_point)
        else:
            prefix = 0
        suffix = flow(self.unique_equipment_enhance_data[equip_slot].values()) \
            .where(lambda x: x.total_point >= ed_pt) \
            .min(lambda x: x.total_point)
        if suffix:
            suffix = suffix.needed_mana * (suffix.total_point - ed_pt)
        else:
            suffix = 0
        return prefix + middle + suffix

    def get_unique_equip_pt_from_level(self, equip_slot: int, level: int) -> int:
        pt = self.unique_equipment_enhance_data[equip_slot][level].total_point if level in self.unique_equipment_enhance_data[equip_slot] else 0
        return pt

    def get_open_travel_area(self) -> List[int]:
        return (flow(self.travel_area_data.values())
                .where(lambda x: self.is_target_time([(db.parse_time(x.start_time), db.parse_time(x.end_time))]))
                .select(lambda x: x.travel_area_id)
                .to_list()
        )

    def get_shop_item_buy_total_price(self, price_group_id: int, bought_cnt: int, buy_cnt: int) -> int:
        cost = 0
        while buy_cnt > 0:
            info = self.get_shop_item_price_info(price_group_id, bought_cnt)
            cnt = buy_cnt if info.buy_count_to == -1 else min(buy_cnt, info.buy_count_to - bought_cnt)
            cost += cnt * info.count
            buy_cnt -= cnt
        return cost

    def get_shop_item_price_info(self, price_group_id: int, bought_cnt: int) -> ShopStaticPriceGroup:
        buy_cnt = bought_cnt + 1
        item = flow(self.shop_static_price_group[price_group_id]) \
            .first(lambda x: x.buy_count_from <= buy_cnt and (buy_cnt <= x.buy_count_to or x.buy_count_to == -1)) 
        return item

    def get_talent_level(self, point: int) -> int:
        exp_data = flow(self.experience_talent_level.values()) \
            .where(lambda x: x.total_point <= point) \
            .to_list()
        if not exp_data:
            return 1
        return max(exp_data, key=lambda x: x.total_point).talent_level

    def get_talent_id_from_quest_id(self, quest: int) -> int:
        if not self.is_talent_quest(quest):
            return 0
        area_id = db.quest_info[quest].area_id
        talent_id = db.talent_quest_area_data[area_id].talent_id
        return talent_id

    def equip_candidate(self) -> List[int]:
        return [p for p in self.equip_data if self.is_equip((eInventoryType.Equip, p))]

    def talent_candidate(self) -> List[str]:
        return [f"{talent_id}: {self.talents[talent_id].talent_name}" for talent_id in self.talents]

    def deck_sort_unit(self, units: List[int]) -> List[int]:
        return sorted(units, key=lambda x: self.unit_data[x].search_area_width if x in self.unit_data else 9999)

    def is_stamina_type(self, type_id: int) -> bool:
        return type_id in [eInventoryType.Stamina, eInventoryType.SeasonPassStamina]

    def chara_love2love_level(self, chara_love: int):
        return max([0] + [love[0] for love in self.love_char.values() if love[1] <= chara_love])

    def is_gacha_today_end(self, gacha_id: int) -> bool:
        gacha_data = self.gacha_data[gacha_id]
        end_time = self.parse_time(gacha_data.end_time)
        return self.is_today(end_time)

    def is_gacha_today_start(self, gacha_id: int) -> bool:
        gacha_data = self.gacha_data[gacha_id]
        start_time = self.parse_time(gacha_data.start_time)
        return self.is_today(start_time)

    def is_dungeon_id(self, dungeon_id: int) -> bool:
        return dungeon_id // 1000 == 31

    def is_secret_dungeon_id(self, dungeon_id: int) -> bool:
        return dungeon_id // 1000 == 32

    def unit_rank_candidate(self) -> List[int]:
        return list(range(1, self.equip_max_rank + 1))

    def unit_level_candidate(self) -> List[int]:
        return list(range(1, self.team_max_level + 1 + 10))

    def unit_unique_equip_level_candidate(self, equip_slot: int) -> List[int]:
        st = 0 if equip_slot == 1 else -1
        return list(range(st, self.unique_equipment_max_level[equip_slot] + 1))

    def last_normal_quest(self) -> List[int]:
        quest_ids = sorted([k for k, v in self.normal_quest_data.items() if self.parse_time(v.start_time) <= apiclient.datetime] , reverse=True)
        return quest_ids[:5]
        last_start_time = flow(self.normal_quest_data.values()) \
                .where(lambda x: db.parse_time(x.start_time) <= apiclient.datetime) \
                .max(lambda x: x.start_time).start_time
        return flow(self.normal_quest_data.values()) \
                .where(lambda x: x.start_time == last_start_time) \
                .select(lambda x: x.quest_id) \
                .to_list()

    def last_normal_quest_candidate(self) -> List[str]:
        quest = self.last_normal_quest()
        return [f"{x}: {self.quest_name[x].split(' ')[1]}" for x in quest]

    def travel_quest_candidate(self) -> List[str]:
        return flow(self.travel_quest_data.values()) \
                .select(lambda x: f"{x.travel_area_id % 10}-{x.travel_quest_id % 10}") \
                .to_list()

    def get_travel_quest_id_from_candidate(self, candidate: str) -> int:
        area, quest = candidate.split('-')
        ret = next(x.travel_quest_id for x in self.travel_quest_data.values() if x.travel_area_id % 10 == int(area) and x.travel_quest_id % 10 == int(quest))
        return ret

    def get_gacha_prize_name(self, gacha_id: int, prize_rarity: int) -> str:
        if gacha_id in self.prizegacha_sp_data:
            prize_rarity = self.prizegacha_sp_data[gacha_id][prize_rarity].disp_rarity
            if prize_rarity in self.prizegacha_sp_detail:
                return self.prizegacha_sp_detail[prize_rarity].name 
        return f"{prize_rarity}等奖"

    def is_unit_rank_bonus(self, unit_id: int, promotion_level: int) -> bool:
        return unit_id in self.promote_bonus and promotion_level in self.promote_bonus[unit_id]

    def calc_unit_attribute(self, unit_data: UnitData, read_story: Set[int], ex_equips: Dict[int, ExtraEquipInfo], exclude_ex_equip: bool = False) -> UnitAttribute:
        unit_id = unit_data.id
        promotion_level = unit_data.promotion_level.value
        rarity = unit_data.battle_rarity if unit_data.battle_rarity else unit_data.unit_rarity

        base_attribute = UnitAttribute()
        # 基础属性
        base_attribute += self.unit_rarity[unit_id][rarity].get_unit_attribute()

        # 等级属性
        base_attribute += self.unit_rarity[unit_id][rarity].get_unit_attribute_growth(unit_data.unit_level + promotion_level)

        #品级属性
        if promotion_level > 1:
            base_attribute += self.unit_promotion_status[unit_id][promotion_level].get_unit_attribute()

        rb_attribute = UnitAttribute()
        if self.is_unit_rank_bonus(unit_id, promotion_level):
            rb_attribute += self.promote_bonus[unit_id][promotion_level].get_unit_attribute()

        equip_attribute = UnitAttribute()
        # 装备属性
        for equip in unit_data.equip_slot:
            if equip.is_slot:
                equip_attribute += (self.equip_data[equip.id].get_unit_attribute() + self.equipment_enhance_rate[equip.id].get_unit_attribute(equip.enhancement_level)).ceil()

        unique_equip_attribute = UnitAttribute()
        # 专武属性
        for unique_equip in unit_data.unique_equip_slot:
            if unique_equip.is_slot:
                unique_equip_attribute += self.unique_equipment_data[unique_equip.id].get_unit_attribute()
                for enhance_rate in self.unique_equip_enhance_rate[unique_equip.id]:
                    unique_equip_attribute += enhance_rate.get_unit_attribute(unique_equip.enhancement_level)

        kizuna_attribute = UnitAttribute()
        # 羁绊属性
        for story in self.chara2story[unit_id]:
            if story.story_id in read_story:
                kizuna_attribute += story.get_unit_attribute()

        unit_attribute = base_attribute.round() + rb_attribute.round() + equip_attribute.round() + unique_equip_attribute.ceil() + kizuna_attribute.round()

        # EX装备
        if not exclude_ex_equip:
            ex_attribute = UnitAttribute()
            for ex_equip in unit_data.ex_equip_slot:
                if ex_equip.serial_id:
                    ex_equip_data = ex_equips[ex_equip.serial_id]
                    star = self.get_ex_equip_star_from_pt(ex_equip_data.ex_equipment_id, ex_equip_data.enhancement_pt)
                    attr = self.ex_equipment_data[ex_equip_data.ex_equipment_id].get_unit_attribute(star, ex_equip_data.sub_status)
                    bonus = unit_attribute.ex_equipment_mul(attr).ceil()
                    ex_attribute += bonus
            unit_attribute += ex_attribute

        return unit_attribute

    def calc_unit_attribute_power(self, unit_data: UnitData, read_story: Set[int], ex_equips: Dict[int, ExtraEquipInfo], coefficient: UnitStatusCoefficient) -> float:
        unit_attribute = self.calc_unit_attribute(unit_data, read_story, ex_equips)
        return unit_attribute.get_power(coefficient)

    def calc_skill_power(self, unit_data: UnitData, coefficient: UnitStatusCoefficient) -> float:
        unit_rarity = unit_data.unit_rarity if not unit_data.battle_rarity else unit_data.battle_rarity
        skill_power = 0
        for ub in unit_data.union_burst:
            evolution = unit_rarity >= 6
            base = ub.skill_level
            coef = coefficient.ub_evolution_slv_coefficient if evolution else 1
            extra = coefficient.ub_evolution_coefficient if evolution else 0
            skill_power += base * coef + extra

        for id, skill in enumerate(unit_data.main_skill):
            evolution = len(unit_data.unique_equip_slot) > id and unit_data.unique_equip_slot[id].is_slot
            base = skill.skill_level
            coef = getattr(coefficient, f"skill{id+1}_evolution_slv_coefficient") if evolution else 1
            extra = getattr(coefficient, f"skill{id+1}_evolution_coefficient") if evolution else 0
            skill_power += base * coef + extra

        for ex in unit_data.ex_skill:
            evolution = unit_rarity >= 5
            base = ex.skill_level
            coef = 1
            extra = coefficient.exskill_evolution_coefficient if evolution else 0
            skill_power += base * coef + extra

        return skill_power * coefficient.skill_lv_coefficient

    def calc_unit_power(self, unit_data: UnitData, read_story: Set[int], ex_equips: Dict[int, ExtraEquipInfo]) -> float:
        coefficient = self.unit_status_coefficient[1]
        attribute_power = self.calc_unit_attribute_power(unit_data, read_story, ex_equips, coefficient)
        skill_power = self.calc_skill_power(unit_data, coefficient)
        return attribute_power + skill_power

    def calc_travel_once_time(self, quest_id: int, power: int, coeff: float = 0.015) -> int:
        quest = self.travel_quest_data[quest_id]
        return quest.travel_time - min(
            quest.travel_time_decrease_limit,
            int(max(0, power - quest.need_power) * coeff)
        )

    def unlock_unit_condition_candidate(self) -> List[int]:
        return self.unlock_unit_condition

    def limit_unit_condition_candidate(self) -> List[int]:
        return [x for x in self.unlock_unit_condition if self.unit_data[x].is_limited]

    def free_gacha_ids_candidate(self):
        free_gacha_campaigns = flow(self.campaign_free_gacha.values()) \
            .where(lambda x: apiclient.datetime < self.parse_time(x.end_time)) \
            .select(lambda x: x.campaign_id) \
            .to_list()
        if not free_gacha_campaigns:
            return []
        free_gacha_campaign = min(free_gacha_campaigns)
        return [gacha.gacha_id for gacha in self.campaign_free_gacha_data[free_gacha_campaign]]

    # 通用炼成属性（-1/-2/-3）与物↔魔互补表：前端只暴露统一口径，执行前按装备分组解析
    EX_EQUIP_GENERIC_SUB_STATUS = {-1: eParamType.ATK, -2: eParamType.PHYSICAL_PENETRATE, -3: eParamType.PHYSICAL_CRITICAL}
    EX_EQUIP_SUB_STATUS_PARTNER = {
        eParamType.ATK: eParamType.MAGIC_ATK,
        eParamType.MAGIC_ATK: eParamType.ATK,
        eParamType.PHYSICAL_CRITICAL: eParamType.MAGIC_CRITICAL,
        eParamType.MAGIC_CRITICAL: eParamType.PHYSICAL_CRITICAL,
        eParamType.PHYSICAL_PENETRATE: eParamType.MAGIC_PENETRATE,
        eParamType.MAGIC_PENETRATE: eParamType.PHYSICAL_PENETRATE,
    }
    EX_EQUIP_GENERIC_SUB_STATUS_NAME = {-1: "攻击", -2: "贯通", -3: "暴击"}
    EX_EQUIP_LEGACY_SUB_STATUS = {2: -1, 4: -1, 6: -3, 7: -3, 12: -2, 13: -2}

    def resolve_ex_equip_sub_status(self, ex_equip_id: int, status: int) -> int:
        """通用属性、或非本系的物/魔属性，都解析成该装备实际支持的属性；都不支持则报错。"""
        real = self.EX_EQUIP_GENERIC_SUB_STATUS.get(status, status)
        group = self.ex_equipment_sub_status_group[ex_equip_id]
        supported = self.ex_equipment_sub_status[group.group_id]
        if real in supported:
            return int(real)
        partner = self.EX_EQUIP_SUB_STATUS_PARTNER.get(real, real)
        if partner in supported:
            return int(partner)
        raise ValueError(self.EX_EQUIP_GENERIC_SUB_STATUS_NAME.get(status, status))

    def ex_equip_sub_status_candidate(self) -> List[int]:
        # 只给前端保留统一口径：任意/攻击/贯通/暴击 + 通用防御词条
        return [0, -1, -2, -3, int(eParamType.HP), int(eParamType.DEF), int(eParamType.MAGIC_DEF)]

db = database()
