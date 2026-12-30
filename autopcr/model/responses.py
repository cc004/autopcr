from typing import List, Dict, Union
from .modelbase import ResponseBase
from .common import *
from .enums import *
from pydantic import Field

class AcceptAgreementResponse(ResponseBase):
    pass
class AccountDeleteCancelResponse(ResponseBase):
    pass
class AccountDeleteRequestResponse(ResponseBase):
    pass
class AddUserTipsResponse(ResponseBase):
    pass
class ArcadeBuyResponse(ResponseBase):
    item_data: List[InventoryInfo] = None
class ArcadeReadStoryResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class ArcadeStoryListResponse(ResponseBase):
    story_id_list: List[int] = None
class ArcadeSyncStoryListResponse(ResponseBase):
    story_id_list: List[int] = None
class ArcadeTopResponse(ResponseBase):
    arcade_id_list: List[int] = None
class ArenaApplyResponse(ResponseBase):
    battle_viewer_id: int = None
    true_rank: int = None
class ArenaCancelResponse(ResponseBase):
    search_opponent: List[SearchOpponent] = None
    arena_info: ArenaInfo = None
class ArenaFinishResponse(ResponseBase):
    old_record: int = None
    new_record: int = None
    arena_info: ArenaInfo = None
    highest_rank_reward: InventoryInfo = None
class ArenaHistoryDamageRankingResponse(ResponseBase):
    user_unit_list: List[UnitDataForView] = None
    opponent_unit_list: List[UnitDataForView] = None
    damage_list: List[UnitDamageInfo] = None
class ArenaHistoryDetailResponse(ResponseBase):
    versus_result_detail: VersusResultDetail = None
class ArenaHistoryResponse(ResponseBase):
    versus_result_list: List[VersusResult] = None
class ArenaInfoResponse(ResponseBase):
    arena_info: ArenaInfo = None
    attack_deck: DeckData = None
    defend_deck: DeckData = None
    search_opponent: List[SearchOpponent] = None
    reward_info: InventoryInfo = None
    reward_hour_num: int = None
    is_time_reward_max: bool = None
    update_deck_times_limit: ArenaDefendInfo = None
class ArenaIntervalCancelResponse(ResponseBase):
    arena_info: ArenaInfo = None
    user_jewel: UserJewel = None
class ArenaMoveGroupResponse(ResponseBase):
    arena_info: ArenaInfo = None
class ArenaRankingResponse(ResponseBase):
    ranking: List[RankingSearchOpponent] = None
class ArenaReplayResponse(ResponseBase):
    seed: int = None
    is_challenge: int = None
    user_unit_list: List[UnitData] = None
    opponent_unit_list: List[UnitData] = None
    team_level: int = None
    opponent_team_level: int = None
    my_princess_knight_info: PrincessKnightInfo = None
    my_unit_role_list: List[UnitRoleInfo] = None
    versus_princess_knight_info: PrincessKnightInfo = None
    versus_unit_role_list: List[UnitRoleInfo] = None
class ArenaResetBattleNumberResponse(ResponseBase):
    arena_info: ArenaInfo = None
    user_jewel: UserJewel = None
class ArenaSearchResponse(ResponseBase):
    search_opponent: List[SearchOpponent] = None
    arena_info: ArenaInfo = None
class ArenaStartResponse(ResponseBase):
    my_viewer_id: int = None
    battle_viewer_id: int = None
    battle_id: int = None
    battle_speed: int = None
    wave_info_list: List[ArenaWaveInfo] = None
    versus_princess_knight_info: PrincessKnightInfo = None
    versus_unit_role_list: List[UnitRoleInfo] = None
class ArenaSuspendFinishResponse(ResponseBase):
    old_record: int = None
    new_record: int = None
    arena_info: ArenaInfo = None
    highest_rank_reward: InventoryInfo = None
class ArenaTimeRewardAcceptResponse(ResponseBase):
    reward_info: InventoryInfo = None
    add_present_count: int = None
class AutomaticEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class AutomaticEquipEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class AutomaticEquipEnhanceUniqueResponse(ResponseBase):
    unit_data: UnitData = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class BroadcastResponse(ResponseBase):
    pass
class CggDeleteNewFlagResponse(ResponseBase):
    pass
class CggExchangeLuppiResponse(ResponseBase):
    exchanged_cgg_currency: InventoryInfo = None
class CggGachaExecResponse(ResponseBase):
    gacha_result_goods_list: List[int] = None
    completion_info_list: CggCompletionInfoList = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class CggGachaResetResponse(ResponseBase):
    pass
class CggGetUserInfoResponse(ResponseBase):
    goods_list: List[CggGoodsInfo] = None
    completion_id_list: List[int] = None
class CggTopResponse(ResponseBase):
    cgg_gacha_status: List[CggGachaStatus] = None
    goods_list: List[CggGoodsInfo] = None
    completion_id_list: List[int] = None
    cgg_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class ChangeRarityResponse(ResponseBase):
    unit_data_list: List[UnitData] = None
class ChangeRoleResponse(ResponseBase):
    members: List[ClanMemberInfo] = None
class ChangeSkinResponse(ResponseBase):
    pass
class CharaETicketExchangeResponse(ResponseBase):
    reward_info_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
class CharaETicketRewardsResponse(ResponseBase):
    rewards: List[CharaExchangeTicketReward] = None
class CheckAgreementResponse(ResponseBase):
    agreement: AgreementStatus = None
    policy: AgreementStatus = None
    account_delete_cancel_limit: int = None
class CheckExistClanResponse(ResponseBase):
    pass
class ClanBattleBattleLogListResponse(ResponseBase):
    clan_battle_mode: int = None
    max_page: int = None
    battle_list: List[ClanBattleBattleLog] = None
class ClanBattleBossHistoryResponse(ResponseBase):
    boss_history: List[BossHistory] = None
class ClanBattleBossInfoResponse(ResponseBase):
    damage_history: List[DamageHistory] = None
    current_hp: int = None
    attack_count: int = None
    fighter_num: int = None
class ClanBattleBossRankingInClanResponse(ResponseBase):
    bosses: List[BossRankingInClan] = None
    summary: BossRankingInClanSummary = None
class ClanBattleConfirmRehearsalMyLogResponse(ResponseBase):
    is_full: int = None
    mylogs: List[MyLog] = None
class ClanBattleConfirmTrainingMyLogResponse(ResponseBase):
    is_full: int = None
    mylogs: List[MyLog] = None
class ClanBattleDamageReportResponse(ResponseBase):
    damage_report: List[DamageReport] = None
    max_hp: int = None
class ClanBattleDeletedFavoriteIdsResponse(ResponseBase):
    deleted_list: List[ClanBattleBattleLogFavoriteDeleted] = None
class ClanBattleDeleteRehearsalMyLogResponse(ResponseBase):
    mylog_count: int = None
class ClanBattleDeleteTrainingMyLogResponse(ResponseBase):
    mylog_count: int = None
class ClanBattleFinishResponse(ResponseBase):
    acquired_gold: int = None
    user_gold: UserGold = None
    damage_result: int = None
    dead: int = None
    carry_over_time: int = None
    is_over_kill: int = None
    attack_count: int = None
    challenge_reward: List[InventoryInfo] = None
    add_present_count: int = None
class ClanBattleHistoryReportResponse(ResponseBase):
    history_report: List[HistoryReport] = None
class ClanBattleMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    daily_reset_time: int = None
class ClanBattleMyLogDetailResponse(ResponseBase):
    lap_num: int = None
    phase: int = None
class ClanBattleMyLogResponse(ResponseBase):
    actual_logs: List[MyLog] = None
    rehearsal_logs: List[MyLog] = None
    training_logs: List[MyLog] = None
class ClanBattlePeriodRankingResponse(ResponseBase):
    period_ranking: List[PeriodRanking] = None
    my_clan_data: PeriodRanking = None
    clan_battle_id: int = None
    period: int = None
    clan_battle_mode: int = None
class ClanBattleRehearsalFinishResponse(ResponseBase):
    damage_result: int = None
    carry_over_time: int = None
class ClanBattleRehearsalStartResponse(ResponseBase):
    limit_time: int = None
    enemy_data: UnitData = None
    battle_log_id: int = None
    seed: int = None
    current_hp: int = None
class ClanBattleReloadDetailInfoResponse(ResponseBase):
    fighter_num: int = None
    current_hp: int = None
class ClanBattleResetHpResponse(ResponseBase):
    user_jewel: UserJewel = None
    used_unit: List[int] = None
class ClanBattleSaveRehearsalMyLogResponse(ResponseBase):
    mylog_count: int = None
class ClanBattleSaveTrainingMyLogResponse(ResponseBase):
    mylog_count: int = None
class ClanBattleScoreArchiveTopResponse(ResponseBase):
    current_clan_id: int = None
    current_clan_name: str = None
    current_clan_grade_rank: int = None
    clan_battle_mode: int = None
    best_clan_status: int = None
    best_clan_rank: int = None
    best_clan_rank_id: int = None
    best_clan_score: int = None
    best_clan_score_id: int = None
    best_own_status: int = None
    best_own_rank: int = None
    best_own_rank_id: int = None
    best_own_score: int = None
    best_own_score_id: int = None
    clan_battle_id: int = None
    clan_status: int = None
    clan_rank: int = None
    clan_score: int = None
    own_rank: int = None
    own_score: int = None
    season_list: List[ClanBattleRecord] = None
class ClanBattleStartResponse(ResponseBase):
    limit_time: int = None
    enemy_data: UnitData = None
    battle_log_id: int = None
    current_hp: int = None
    user_gold: UserGold = None
    seed: int = None
class ClanBattleSuggestDeckListResponse(ResponseBase):
    suggest_deck_list: List[ClanBattleSuggestDeck] = None
class ClanBattleSuggestDeckReplayResponse(ResponseBase):
    limit_time: int = None
    user_unit_list: List[UnitData] = None
    enemy_data: UnitData = None
    current_hp: int = None
    seed: int = None
    report_key: str = None
    team_level: int = None
    manual_clear_flags: int = None
    princess_knight_info: PrincessKnightInfo = None
    unit_role_list: List[UnitRoleInfo] = None
class ClanBattleSuggestDeckReplayReportResponse(ResponseBase):
    pass
class ClanBattleSupportUnitList2Response(ResponseBase):
    support_unit_list: List[ClanBattleSupportUnitLight] = None
class ClanBattleSupportUnitListResponse(ResponseBase):
    support_unit_list: List[ClanBattleSupportUnit] = None
class ClanBattleTimelineReportResponse(ResponseBase):
    target_viewer_id: int = None
    order_num: int = None
    lap_num: int = None
    total_damage: int = None
    start_remain_time: int = None
    battle_time: int = None
    battle_end_time: int = None
    units: List[BattleTimelineUnitData] = None
    timeline: List[UnitUnionBurstTimeline] = None
    phase: int = None
class ClanBattleTopResponse(ResponseBase):
    clan_battle_id: int = None
    period: int = None
    lap_num: int = None
    boss_info: List[BossInfo] = None
    damage_history: List[DamageHistory] = None
    period_rank: int = None
    own_rank: int = None
    remaining_count: int = None
    used_unit: List[int] = None
    point: int = None
    hp_reset_count: int = None
    boss_reward: List[BossReward] = None
    last_rank_result: List[RankResult] = None
    change_period: int = None
    change_season: int = None
    add_present_count: int = None
    carry_over: List[ClanBattleCarryOverInfo] = None
    clan_battle_mode: int = None
    next_clan_battle_mode: int = None
    user_clan: ClanBattleTopUserClanInformation = None
    missions: List[UserMissionInfo] = None
    challenge_reward: List[ClanBattleExtraBattleChallengeRewardInfo] = None
class ClanBattleTrainingFinishResponse(ResponseBase):
    damage_result: int = None
    carry_over_time: int = None
class ClanBattleTrainingStartResponse(ResponseBase):
    limit_time: int = None
    enemy_data: UnitData = None
    battle_log_id: int = None
    seed: int = None
    current_hp: int = None
class ClanBlockListResponse(ResponseBase):
    list: List[BlockUserDetail] = None
class ClanBreakUpResponse(ResponseBase):
    add_present_count: int = None
class ClanChatInfoListResponse(ResponseBase):
    clan_chat_message: List[ChatMessageInfo] = None
    users: List[ChatMemberInfo] = None
    equip_requests: List[EquipRequests] = None
    user_equip_data: List[UserEquipParameter] = None
    latest_comment_id: int = None
    expired_message_ids: List[int] = None
    next_search_date: str = None
    wait_interval: int = None
class ClanChatResponse(ResponseBase):
    pass
class ClanCreateResponse(ResponseBase):
    clan_id: int = None
    clan_status: eUserClanJoinStatus = None
class ClanDamageReportResponse(ResponseBase):
    damage_report: List[HistoryReport] = None
class ClanDetailResponse(ResponseBase):
    member: List[ClanMemberInfo] = None
    owner_viewer_id: int = None
    invite_id: int = None
    block_id: int = None
class ClanInfoResponse(ResponseBase):
    clan: ClanData = None
    clan_status: eUserClanJoinStatus = None
    user_equip: List[InventoryInfoShort] = None
    have_join_request: int = None
    unread_liked_count: int = None
    is_equip_request_finish_checked: int = None
    add_present_count: int = None
    user_gold: UserGold = None
    latest_request_time: int = None
    current_period_ranking: int = None
    last_total_ranking: int = None
    current_clan_battle_mode: int = None
    current_battle_joined: int = None
    last_clan_battle_mode: int = None
    last_battle_joined: int = None
    grade_rank: int = None
    clan_point: int = None
    remaining_count: int = None
class ClanInviteBlockResponse(ResponseBase):
    pass
class ClanInviteCancelResponse(ResponseBase):
    pass
class ClanInvitedUserListResponse(ResponseBase):
    list: List[InvitedUserDetail] = None
    oldest_time: int = None
class ClanInvitePermissionResponse(ResponseBase):
    pass
class ClanInviteResponse(ResponseBase):
    pass
class ClanInviteRejectResponse(ResponseBase):
    pass
class ClanInviteUnblockResponse(ResponseBase):
    pass
class ClanJoinResponse(ResponseBase):
    clan_status: eUserClanJoinStatus = None
class ClanJoinRequestAcceptResponse(ResponseBase):
    pass
class ClanJoinRequestCancelResponse(ResponseBase):
    pass
class ClanJoinRequestListResponse(ResponseBase):
    list: List[JoinRequestUserInfo] = None
    oldest_time: int = None
class ClanJoinRequestRejectResponse(ResponseBase):
    pass
class ClanLeaveResponse(ResponseBase):
    add_present_count: int = None
class ClanLikeResponse(ResponseBase):
    stamina_info: UserStaminaInfo = None
class ClanMemberBattleFinishResponse(ResponseBase):
    pass
class ClanMemberBattleStartResponse(ResponseBase):
    team_level: int = None
    battle_id: int = None
    wave_info_list: List[PracticeWaveInfo] = None
    versus_princess_knight_info: PrincessKnightInfo = None
    versus_unit_role_list: List[UnitRoleInfo] = None
class ClanRemoveResponse(ResponseBase):
    pass
class ClanSearchResponse(ResponseBase):
    list: List[ClanInfo] = None
class ClanSearchUserResponse(ResponseBase):
    search_user_list: List[ClanMemberInfo] = None
class ClanSetDispatchStatusResponse(ResponseBase):
    dispatch_units: List[UnitDataForClanMember] = None
    dispatch_time_bonus: InventoryInfo = None
    dispatch_count_bonus: InventoryInfo = None
    add_present_count: int = None
class ClanUpdateResponse(ResponseBase):
    clan: ClanInfo = None
class CloisterBattleSkipResponse(ResponseBase):
    quest_result_list: List[QuestResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    item_list: List[InventoryInfo] = None
    cloister_remain_clear_count: int = None
    add_present_count: int = None
class DailyTaskGetRewardsResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
class DailyTaskSaveRewardsResponse(ResponseBase):
    pass
class DailyTaskTopResponse(ResponseBase):
    task_list: List[DailyTaskData] = None
class DeckUpdateListResponse(ResponseBase):
    round_max_limited_times: int = None
    daily_max_limited_times: int = None
    round_times: int = None
    round_end_time: int = None
    daily_times: int = None
class DeckUpdateResponse(ResponseBase):
    round_max_limited_times: int = None
    daily_max_limited_times: int = None
    round_times: int = None
    round_end_time: int = None
    daily_times: int = None
class DimensionFaultBattleFinishResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    phase_reward_list: List[InventoryInfo] = None
    phase_add_present_count: int = None
class DimensionFaultBattleRetireResponse(ResponseBase):
    pass
class DimensionFaultBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    user_gold: UserGold = None
    versus_user_unit: List[UnitData] = None
    seed: int = None
class DimensionFaultRehearsalBattleFinishResponse(ResponseBase):
    pass
class DimensionFaultRehearsalBattleRetireResponse(ResponseBase):
    pass
class DimensionFaultRehearsalBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    versus_user_unit: List[UnitData] = None
    seed: int = None
class DimensionFaultResetResponse(ResponseBase):
    remain_reset_count: int = None
class DimensionFaultSupportUnitListResponse(ResponseBase):
    support_unit_list: List[DimensionFaultSupportUnit] = None
class DimensionFaultTopResponse(ResponseBase):
    user_unit: List[int] = None
    is_need_reset: bool = None
    current_phase_info: List[CurrentPhaseInfo] = None
    remain_reset_count: int = None
    treasure_quest_point: int = None
    treasure_quest_stock: int = None
class DimensionFaultTreasureBattleFinishResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
class DimensionFaultTreasureBattleRetireResponse(ResponseBase):
    pass
class DimensionFaultTreasureBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    user_gold: UserGold = None
    versus_user_unit: List[UnitData] = None
    seed: int = None
class DungeonBattleFinishResponse(ResponseBase):
    quest_id: int = None
    complete: bool = None
    area_quest_list: List[DungeonQuest] = None
    rest_challenge_count: List[RestChallengeInfo] = None
    reward_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    first_area_clear_flag: int = None
    current_battle_mission_list: List[DungeonBattleMission] = None
    pattern: int = None
class DungeonBattleRetireResponse(ResponseBase):
    pass
class DungeonBattleStartResponse(ResponseBase):
    user_unit: List[UnitData] = None
    versus_user_unit: List[UnitData] = None
    battle_log_id: int = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
    seed: int = None
    support_unit_hp: int = None
    opponent_team_level: int = None
class DungeonDispatchUnitList2Response(ResponseBase):
    dispatch_unit_list: List[ClanDispatchUnitLight] = None
class DungeonEnterAreaResponse(ResponseBase):
    quest_id: int = None
    complete: bool = None
    area_quest_list: List[DungeonQuest] = None
    dungeon_unit: List[DungeonUnit] = None
    rest_challenge_count: List[RestChallengeInfo] = None
    dungeon_cleared_area_id_list: List[int] = None
    season_pack_rate: int = None
    current_battle_mission_list: List[DungeonBattleMission] = None
    enter_reset_time: int = None
    mode: int = None
    pattern: int = None
class DungeonInfoResponse(ResponseBase):
    enter_area_id: int = None
    enter_area_info_list: List[DungeonEnterAreaInfo] = None
    rest_challenge_count: List[RestChallengeInfo] = None
    dungeon_cleared_area_id_list: List[int] = None
    season_pack_rate: int = None
class DungeonResetResponse(ResponseBase):
    rest_challenge_count: List[RestChallengeInfo] = None
    season_pack_rate: int = None
class DungeonSkipResponse(ResponseBase):
    start_quest_id: int = None
    rest_challenge_count: List[RestChallengeInfo] = None
    season_pack_rate: int = None
    skip_result_list: List[QuestResult] = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class DungeonSpecialBattleFinishResponse(ResponseBase):
    area_quest_list: List[DungeonQuest] = None
    complete: bool = None
    quest_id: int = None
    rest_challenge_count: List[RestChallengeInfo] = None
    reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    first_area_clear_flag: int = None
    current_battle_mission_list: List[DungeonBattleMission] = None
class DungeonSpecialBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    user_gold: UserGold = None
    user_unit: List[UnitData] = None
    support_unit_hp: int = None
    versus_user_unit: List[UnitData] = None
    enemy_info: List[DungeonEnemyInfo] = None
class EmblemChangeResponse(ResponseBase):
    pass
class EmblemTopResponse(ResponseBase):
    user_emblem_list: List[UserEmblem] = None
class EquipCraftResponse(ResponseBase):
    equip_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class EquipDonateResponse(ResponseBase):
    donation_num: int = None
    donate_equip: InventoryInfo = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class EquipEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
    item_list: List[InventoryInfo] = None
class EquipGetRequestResponse(ResponseBase):
    request: EquipRequests = None
    equip_list: List[InventoryInfo] = None
    receive_donation_sum: int = None
    add_present_count: int = None
class EquipmentEnhanceExResponse(ResponseBase):
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
class EquipmentFreeEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
class EquipmentFreeMultiEnhanceUniqueResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
class EquipmentProtectExResponse(ResponseBase):
    pass
class EquipmentRankupExResponse(ResponseBase):
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class EquipRequestResponse(ResponseBase):
    latest_request_time: int = None
class EventGachaExecResponse(ResponseBase):
    draw_result: List[EventBoxGachaHitRewardInfo] = None
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
    unlock_bosses: List[HatsuneEventBossStatus] = None
class EventGachaIndexResponse(ResponseBase):
    event_gacha_info: EventGachaInfo = None
class EventGachaLineupResponse(ResponseBase):
    event_gacha_lineup: List[EventBoxGachaSet] = None
class EventGachaResetResponse(ResponseBase):
    event_gacha_info: EventGachaInfo = None
class FkeFinishResponse(ResponseBase):
    total_fke_point: int = None
    add_present_count: int = None
class FkeStartResponse(ResponseBase):
    fke_play_id: int = None
class FkeSyncTopResponse(ResponseBase):
    total_fke_point: int = None
    best_fke_point: int = None
    happening_id_list: List[int] = None
class FkeTopResponse(ResponseBase):
    total_fke_point: int = None
    best_fke_point: int = None
    happening_id_list: List[int] = None
class FriendAcceptResponse(ResponseBase):
    pass
class FriendBattleFinishResponse(ResponseBase):
    pass
class FriendBattleStartResponse(ResponseBase):
    battle_id: int = None
    wave_info_list: List[PracticeWaveInfo] = None
    versus_princess_knight_info: PrincessKnightInfo = None
    versus_unit_role_list: List[UnitRoleInfo] = None
class FriendBattleTopResponse(ResponseBase):
    my_deck_list: List[PracticeDeckData] = None
    friend: List[FriendBattleInfo] = None
class FriendBattleUpdateDeckResponse(ResponseBase):
    pass
class FriendCancelResponse(ResponseBase):
    pass
class FriendFriendListResponse(ResponseBase):
    friend_list: List[FriendInfo] = None
    campaign_target_list: List[CampaignTarget] = None
class FriendGetMissionTargetFriendCountResponse(ResponseBase):
    target_friend_count: int = None
class FriendMissionAcceptResponse(ResponseBase):
    team_level: int = None
    team_exp: int = None
    stamina_info: UserStaminaInfo = None
    rewards: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
class FriendMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    campaign_target_flag: bool = None
class FriendPendingListResponse(ResponseBase):
    pending_list: List[FriendInfo] = None
    friend_num: int = None
    campaign_target_list: List[CampaignTarget] = None
class FriendRejectResponse(ResponseBase):
    pass
class FriendRemoveResponse(ResponseBase):
    pass
class FriendRequestListResponse(ResponseBase):
    request_list: List[FriendInfo] = None
    friend_num: int = None
    campaign_target_list: List[CampaignTarget] = None
class FriendRequestResponse(ResponseBase):
    favorite_unit: UnitDataForView = None
class FriendSearchResponse(ResponseBase):
    search_list: List[FriendInfo] = None
    friend_num: int = None
    campaign_target_list: List[CampaignTarget] = None
class GachaExchangePointResponse(ResponseBase):
    reward_info_list: List[InventoryInfo] = None
    gacha_point_info: GachaPointInfo = None
    sdfes_gacha_point_info: GachaPointInfo = None
    bonus_reward_info: GachaBonusResult = None
    growth_unit_info: GachaGrowthUnitInfo = None
    remain_limit_count_bonus_list: List[GachaBonusTargetUnitInfo] = None
    bonus_reward_info_list: GachaBonusResultList = None
    remain_limit_count_bonus_list_by_gacha: List[GachaBonusTargetUnitInfoList] = None
class GachaExecResponse(ResponseBase):
    reward_info_list: List[InventoryInfo] = None
    prize_reward_info: PrizeRewardInfo = None
    gacha_point_info: GachaPointInfo = None
    sdfes_gacha_point_info: GachaPointInfo = None
    add_present_count: int = None
    bonus_reward_info: GachaBonusResult = None
    growth_unit_info: GachaGrowthUnitInfo = None
    remain_limit_count_bonus_list: List[GachaBonusTargetUnitInfo] = None
    user_gold: UserGold = None
    bonus_reward_info_list: GachaBonusResultList = None
    remain_exec_gacha_bonus: int = None
    exec_bonus_reward_info_list: List[InventoryInfo] = None
    connect_coin_info: InventoryInfo = None
    exchange_point_bonus_reward_list: List[InventoryInfo] = None
class GachaIndexResponse(ResponseBase):
    gacha_info: List[GachaParameter] = None
    campaign_info: CampaignGachaInfo = None
    sdg_url_param: str = None
    gacha_point_reset_list: List[GachaPointReset] = None
    gacha_point_reset: GachaPointReset = None
    sdfes_gacha_point_reset: GachaPointReset = None
    return_fes_gacha_point_reset: GachaPointReset = None
    current_gacha_point: int = None
    ticket_gacha_info: List[TicketGachaParameter] = None
    resident_gacha_point_reset: GachaPointReset = None
    resident_fg1_exec_cnt: int = None
    resident_fg1_last_exec_time: int = None
    resident_fg10_exec_cnt: int = None
    resident_fg10_last_exec_time: int = None
    resident_exchange_num: int = None
    resident_max_exchange_num: int = None
    resident_need_exchange: bool = None
    resident_finished_info: MonthlyGachaInfo = None
class GachaPrizeHistoryResponse(ResponseBase):
    gacha_prize_history_list: List[GachaPrizeHistoryList] = None
class GachaPrizeRewardResponse(ResponseBase):
    gacha_prize_reward_list: List[GachaPrizeItemDetail] = None
class GachaSelectPickupResponse(ResponseBase):
    pass
class GachaSelectPrizeResponse(ResponseBase):
    pass
class GachaSpecialFesIndexResponse(ResponseBase):
    gacha_info: List[GachaParameter] = None
    ticket_gacha_info: List[TicketGachaParameter] = None
class GetFriendSupportUnitListResponse(ResponseBase):
    friend_support_unit_list: List[SupportUnitStatus] = None
    general_support_unit_list: List[SupportUnitStatus] = None
class GetWacReadStatusResponse(ResponseBase):
    read_status: List[int] = None
class GrandArenaApplyResponse(ResponseBase):
    battle_viewer_id: int = None
    true_rank: int = None
class GrandArenaCancelIntervalResponse(ResponseBase):
    grand_arena_info: GrandArenaInfo = None
    user_jewel: UserJewel = None
class GrandArenaCancelResponse(ResponseBase):
    search_opponent: List[GrandArenaSearchOpponent] = None
    grand_arena_info: GrandArenaInfo = None
class GrandArenaFinishResponse(ResponseBase):
    old_record: int = None
    new_record: int = None
    grand_arena_info: GrandArenaInfo = None
    highest_rank_reward: InventoryInfo = None
class GrandArenaGetDestinationGroupResponse(ResponseBase):
    group_list: List[RankingGroupInfo] = None
class GrandArenaHistoryDetailResponse(ResponseBase):
    grand_arena_history_detail: GrandArenaHistoryDetailInfo = None
class GrandArenaHistoryResponse(ResponseBase):
    grand_arena_history_list: List[GrandArenaHistoryInfo] = None
class GrandArenaInfoResponse(ResponseBase):
    grand_arena_info: GrandArenaInfo = None
    attack_deck_list: List[DeckData] = None
    defend_deck_list: List[DeckData] = None
    search_opponent: List[GrandArenaSearchOpponent] = None
    reward_info: InventoryInfo = None
    reward_hour_num: int = None
    is_time_reward_max: bool = None
    update_deck_times_limit: ArenaDefendInfo = None
class GrandArenaMoveGroupResponse(ResponseBase):
    grand_arena_info: GrandArenaInfo = None
class GrandArenaRankingResponse(ResponseBase):
    ranking: List[GrandArenaSearchOpponent] = None
class GrandArenaReplayResponse(ResponseBase):
    seed: int = None
    is_challenge: int = None
    user_unit_list: List[UnitData] = None
    vs_user_unit_list: List[UnitData] = None
    team_level: int = None
    opponent_team_level: int = None
    my_princess_knight_info: PrincessKnightInfo = None
    my_unit_role_list: List[UnitRoleInfo] = None
    versus_princess_knight_info: PrincessKnightInfo = None
    versus_unit_role_list: List[UnitRoleInfo] = None
class GrandArenaResetBattleNumberResponse(ResponseBase):
    grand_arena_info: GrandArenaInfo = None
    user_jewel: UserJewel = None
class GrandArenaSearchResponse(ResponseBase):
    search_opponent: List[GrandArenaSearchOpponent] = None
    grand_arena_info: GrandArenaInfo = None
class GrandArenaStartResponse(ResponseBase):
    battle_id: int = None
    my_viewer_id: int = None
    battle_viewer_id: int = None
    battle_speed: int = None
    wave_info_list: List[ArenaWaveInfo] = None
    opponent_team_level: int = None
    versus_princess_knight_info: PrincessKnightInfo = None
    versus_unit_role_list: List[UnitRoleInfo] = None
class GrandArenaSuspendFinishResponse(ResponseBase):
    old_record: int = None
    new_record: int = None
    grand_arena_info: GrandArenaInfo = None
    highest_rank_reward: InventoryInfo = None
class GrandArenaTimeRewardAcceptResponse(ResponseBase):
    reward_info: InventoryInfo = None
    add_present_count: int = None
class HatsuneBossBattleFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    result_type: int = None
    unlock_quest_list: List[int] = None
    unlock_story_id: int = None
    unlock_story_id_list: List[int] = None
    quest_rewards: List[InventoryInfo] = None
    first_clear_rewards: List[InventoryInfo] = None
    acquired_gold: int = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    treasure_rewards: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    unlock_unit: UnitData = None
    event_present_list: List[int] = None
    unlock_dear_story_id: int = None
    release_diary_ids: List[int] = None
    new_omp_story_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    next_boss: HatsuneEventBossStatus = None
    damage_result: int = None
    unlock_bosses: List[HatsuneEventBossStatus] = None
    unlock_boss_id_list: List[int] = None
    add_topic_ticket: InventoryInfo = None
class HatsuneBossBattleRetireResponse(ResponseBase):
    pass
class HatsuneBossBattleSkipResponse(ResponseBase):
    quest_result_list: List[QuestResult] = None
    crush_reward_list: List[QuestResult] = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    item_list: List[InventoryInfo] = None
    unlock_dear_story_id: int = None
    release_diary_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    add_topic_ticket: InventoryInfo = None
class HatsuneBossBattleStartResponse(ResponseBase):
    limit_time: int = None
    battle_log_id: int = None
    seed: int = None
    boss_unit_data: UnitData = None
    hit_treasure_nums: List[int] = None
    hit_treasure_list: List[EventHitTreasureInfo] = None
class HatsuneChangeNyxItemColorResponse(ResponseBase):
    pass
class HatsuneDearFinishResponse(ResponseBase):
    before_dear_point_info: DearPointInfo = None
    after_dear_point_info: DearPointInfo = None
    add_present_count: int = None
class HatsuneDearTopResponse(ResponseBase):
    unlock_dear_story_info_list: List[DearStoryInfo] = None
    dear_point_info_list: List[DearPointInfo] = None
class HatsuneMissionAcceptResponse(ResponseBase):
    team_level: int = None
    team_exp: int = None
    stamina_info: UserStaminaInfo = None
    rewards: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
    release_contents: List[ReleaseContentData] = None
class HatsuneMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    season_pack: List[UserSeasonPackInfo] = None
    daily_reset_time: int = None
    series_info_list: List[HatsuneSeriesInfo] = None
class HatsuneQuestFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    reward_list: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    unlock_quest_list: List[int] = None
    unlock_story_id: int = None
    quest_id: int = None
    clear_flag: int = None
    result_type: int = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    daily_clear_count: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    has_drop: int = None
    clan_point: ClanPoint = None
    drop_rewards: List[InventoryInfo] = None
    event_present_list: List[int] = None
    unlock_quiz: List[int] = None
    state_exchange_stamina: eExchangeStaminaState = None
    unlock_dear_story_id: int = None
    release_diary_ids: List[int] = None
    new_relay_story_ids: List[int] = None
    new_omp_story_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    user_gold: UserGold = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    unlock_bosses: List[HatsuneEventBossStatus] = None
    unlock_boss_id_list: List[int] = None
    caravan_dice_point: int = None
    add_topic_ticket: InventoryInfo = None
    stamina_point: InventoryInfo = None
class HatsuneQuestRetireResponse(ResponseBase):
    pass
class HatsuneQuestSkipResponse(ResponseBase):
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    quest_result_list: List[QuestResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    item_list: List[InventoryInfo] = None
    daily_clear_count: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    state_exchange_stamina: eExchangeStaminaState = None
    unlock_dear_story_id: int = None
    release_diary_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    caravan_dice_point: int = None
    add_topic_ticket: InventoryInfo = None
    stamina_point: InventoryInfo = None
class HatsuneQuestStartResponse(ResponseBase):
    quest_wave_info: List[WaveEnemyInfoList] = None
    user_info: UserStaminaInfo = None
    quest_id: int = None
    enemy_list: List[UnitData] = None
    battle_log_id: int = None
    seed: int = None
    user_gold: UserGold = None
    support_position: int = None
    sub_drop: List[InventoryInfo] = None
class HatsuneQuestTopResponse(ResponseBase):
    quest_list: List[HatsuneUserEventQuest] = None
    quiz: List[EventQuizInfo] = None
    release_diary_ids: List[int] = None
    bosses: List[HatsuneEventBossStatus] = None
    boss_battle_info: List[HatsuneEventBossStatus] = None
    boss_enemy_info: List[HatsuneEventBossEnemyInfo] = None
    multi_skip_setting: HatsuneQuestBulkSkipInfo = None
class HatsuneQuizAnswerResponse(ResponseBase):
    is_correct: int = None
    unlock_quest_list: List[int] = None
    unlock_quiz: List[int] = None
    add_present_count: int = None
class HatsuneReadDiaryResponse(ResponseBase):
    pass
class HatsuneReadNyxStoryResponse(ResponseBase):
    pass
class HatsuneReadOmpStoryResponse(ResponseBase):
    add_present_count: int = None
class HatsuneReadRelayStoryResponse(ResponseBase):
    pass
class HatsuneRecoverChallengeResponse(ResponseBase):
    user_jewel: UserJewel = None
    user_quest: QuestRecoverInfo = None
class HatsuneSpecialBattleExFinishResponse(ResponseBase):
    result_type: int = None
    chat_battle_log_flag: int = None
    damage_result: int = None
class HatsuneSpecialBattleExHistoryResponse(ResponseBase):
    total_attack_count: int = None
    clear_time: int = None
    history: List[EventSpecialBattleExHistory] = None
class HatsuneSpecialBattleExResetResponse(ResponseBase):
    special_battle_info: SpecialBattleInfo = None
class HatsuneSpecialBattleExRetireResponse(ResponseBase):
    pass
class HatsuneSpecialBattleExStartResponse(ResponseBase):
    limit_time: int = None
    battle_log_id: int = None
    enemy_info: List[EventEnemyInfo] = None
class HatsuneSpecialBattleFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    result_type: int = None
    unlock_story_id: int = None
    first_clear_rewards: List[InventoryInfo] = None
    quest_rewards: List[InventoryInfo] = None
    acquired_gold: int = None
    user_gold: UserGold = None
    item_list: List[InventoryInfo] = None
    treasure_rewards: List[InventoryInfo] = None
    unlock_unit: UnitData = None
    add_present_count: int = None
    chat_battle_log_flag: int = None
    unlock_dear_story_id: int = None
    release_nyx_story_ids: List[int] = None
    damage_result: int = None
    add_topic_ticket: InventoryInfo = None
class HatsuneSpecialBattleRetireResponse(ResponseBase):
    pass
class HatsuneSpecialBattleStartResponse(ResponseBase):
    limit_time: int = None
    battle_log_id: int = None
    enemy_info: List[EventEnemyInfo] = None
    hit_treasure_nums: List[int] = None
    hit_treasure_list: List[EventHitTreasureInfo] = None
class HatsuneTopResponse(ResponseBase):
    event_status: Union[List[HatsuneEventStatus], HatsuneEventStatus] = None
    additional_stories: List[HatsuneEventStoryState] = None
    boss_ticket_info: InventoryInfo = None
    event_decks: List[DeckData] = None
    login_bonus: HatsuneLoginBonusData = None
    add_present_count: int = None
    missions: List[UserMissionInfo] = None
    is_hard_quest_unlocked: bool = None
    special_battle_info: SpecialBattleInfo = None
    quiz: List[EventQuizInfo] = None
    unchoiced_dear_story_id_list: List[int] = None
    ex_mode_ranking: List[EventSpecialBattleExRankingInfo] = None
    release_minigame: List[int] = None
    release_diary_ids: List[int] = None
    series_info_list: List[HatsuneSeriesInfo] = None
    uek_mission_acceptable_flg: bool = None
    new_omp_story_ids: List[int] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    bosses: List[HatsuneEventBossStatus] = None
    boss_battle_info: List[HatsuneEventBossStatus] = None
    boss_enemy_info: List[HatsuneEventBossEnemyInfo] = None
    has_free_topic: bool = None
    ex_plus_info: ExPlusInfo = None
    ex_plus_ranking: List[EventSpecialBattleExRankingInfo] = None
class HomeIndexResponse(ResponseBase):
    unread_message_list: UnreadMessageList = None
    missions: List[UserMissionInfo] = None
    season_pack: List[UserSeasonPackInfo] = None
    daily_reset_time: int = None
    limited_shop: List[LimitedShop] = None
    daily_shop: DailyShop = None
    user_clan: UserClan = None
    have_clan_invitation: int = None
    new_equip_donation: EquipRequests = None
    have_join_request: int = None
    quest_list: List[UserQuestInfo] = None
    dungeon_info: DungeonInfo = None
    special_dungeon_unlock_area_clear_time: int = None
    training_quest_count: TrainingQuestCount = None
    training_quest_max_count: TrainingQuestCount = None
    training_quest_pack_end_time: int = None
    have_clan_battle_reward: int = None
    gold: List[int] = None
    paid_jewel: int = None
    free_jewel: int = None
    alchemy_reward_list: List[AlchemyReward] = None
    alchemy_reward_time: int = None
    season_pack_alert: int = None
    season_pack_end_time: int = None
    daily_jewel_pack_end: int = None
    last_friend_time: LastFriendTime = None
    clan_battle_remaining_count: int = None
    campaign_target_flag: bool = None
    everyday_jewel_pack_buy: bool = None
    chara_e_ticket_purchased_times: List[CharaExchangeTicketProductData] = None
    purchased_arcade_id_list: List[int] = None
    shiori_quest_info: ShioriQuestInfo = None
    srt_story_id_list: List[int] = None
    travel_notification: TravelNotificationInfo = None
    taq_banner_status: eTaqBuyStatus = None
    taq_coop_room_id: int = None
    acquired_release_coin: List[AcquiredReleaseCoin] = None
    cleared_byway_quest_id_list: List[int] = None
    beginner_chara_e_ticket_purchased_times: List[BeginnerCharaExchangeTicketProductData] = None
    season_ticket: SeasonPassData = None
    custom_season_pack_alert: List[int] = None
    custom_season_pack_end_time: List[int] = None
    story_bookmark: List[StoryBookmark] = None
    princess_knight_mission_receivable_count: int = None
    talent_quest_area_info: List[TalentQuestAreaInfo] = None
    cleared_talent_quest_id_list: List[int] = None
    receivable_dome_mission_flag: bool = None
    acn_new_flag: bool = None
    acn_unknown_battle_finish_flag: bool = None
    alces_appear_story_flag: int = None
    alces_receive_tutorial_item_flag: int = None
    is_pending_external_purchase: int = None
    is_pending_serial_code: int = None
    crown_quest_list: List[CrownHardQuestInfo] = None
    auto_gacha_exec_seven_schedule_id_list: List[int] = None
    season_pack_end_time_info_list: List[SeasonPackEndTimeInfo] = None
    season_pack_campaign_info_list: List[SeasonPackCampaignInfo] = None
    limited_mission_progress_list: List[UserMissionProgressInfo] = None
    limited_mission_category_list: List[UserLimitedMissionCategoryInfo] = None
    mirage_info: MirageInfoFromHomeIndex = None
    mre_schedule_id_list: List[int] = None
    battlepass_info_list: List[UserBattlepassInfo] = None
    is_battlepass_mission_receive_auto: bool = None
    is_battlepass_level_receive_auto: bool = None
    direct_reward_list: List[InventoryInfo] = None
    selected_sfc_schedule_id_list: List[int] = None
    limited_item_appeared_shop_list: List[int] = None
    is_display_limited_item_notice: bool = None
    empress_adv_read_flag: bool = None
class ItemETicketExchangeResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class ItemRecycleExtraEquipResponse(ResponseBase):
    item_list: List[InventoryInfo] = None
    add_present_count: int = None
class KaiserBattleGetMainBossInfoResponse(ResponseBase):
    main_boss_info: KaiserBossInfo = None
    deck_list: List[DeckData] = None
class KaiserBattleMainFinishResponse(ResponseBase):
    damage_result: int = None
    acquired_gold: int = None
    user_gold: UserGold = None
    boss_rewards: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    add_present_count: int = None
    attack_count: int = None
class KaiserBattleMainRetireResponse(ResponseBase):
    pass
class KaiserBattleMainStartResponse(ResponseBase):
    battle_log_id: int = None
    enemy_info: List[EventEnemyInfo] = None
    support_unit_info: List[UnitData] = None
    skin_data_for_request: List[SkinDataForRequest] = None
class KaiserBattleMySupportListResponse(ResponseBase):
    my_support_list: List[SupportUnitSetting] = None
class KaiserBattleSetSupportUnitResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    my_support_info: SupportUnitSetting = None
class KaiserBattleSubFinishResponse(ResponseBase):
    damage_result: int = None
    acquired_gold: int = None
    user_gold: UserGold = None
    boss_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class KaiserBattleSubStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    support_unit_info: List[UnitData] = None
    skin_data_for_request: List[SkinDataForRequest] = None
class KaiserBattleSupportListResponse(ResponseBase):
    friend_support_unit_list: List[SupportUnitStatus] = None
    general_support_unit_list: List[SupportUnitStatus] = None
class KaiserBattleTopResponse(ResponseBase):
    remaining_count: int = None
    sub_boss_list: List[KaiserBossInfo] = None
    sub_boss_reward: List[InventoryInfo] = None
    add_present_count: int = None
    extermination_boss_id_list: List[int] = None
    main_boss_info: KaiserBossInfo = None
    deck_list: List[DeckData] = None
    my_support_list: List[SupportUnitSetting] = None
class KaiserBattleUpdateDeckResponse(ResponseBase):
    pass
class KmkFinishResponse(ResponseBase):
    current_score: int = None
    total_score_all: int = None
    is_opened_extra_first: int = None
    special_reward_list: InventoryInfo = None
    kill_list: KmkKillList = None
    max_combo_count_score: int = None
    after_hp_score: int = None
    fever_score: int = None
    add_present_count: int = None
class KmkStartResponse(ResponseBase):
    play_id: int = None
    seed: int = None
class KmkTopResponse(ResponseBase):
    total_score_all: int = None
    normal_high_score: int = None
    hard_high_score: int = None
    extra_high_score: int = None
class LegionBattleAfterIndexResponse(ResponseBase):
    my_support_list: List[SupportUnitSetting] = None
    missions: List[UserMissionInfo] = None
class LegionBattleGetMainBossInfoResponse(ResponseBase):
    main_boss_info: LegionBossInfo = None
    deck_list: List[DeckData] = None
class LegionBattleMainFinishResponse(ResponseBase):
    damage_result: int = None
    attack_count: int = None
    boss_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class LegionBattleMainRetireResponse(ResponseBase):
    pass
class LegionBattleMainStartResponse(ResponseBase):
    battle_log_id: int = None
    mode_info: List[LegionMainModeInfo] = None
    enemy_unit_list: List[LegionMainEnemyUnit] = None
    support_unit_info: List[UnitData] = None
    skin_data_for_request: List[SkinDataForRequest] = None
class LegionBattleMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class LegionBattleMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
class LegionBattleSetSupportUnitResponse(ResponseBase):
    my_support_info: SupportUnitSetting = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class LegionBattleSubFinishResponse(ResponseBase):
    damage_result: int = None
    challenge_rewards: List[InventoryInfo] = None
    expel_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class LegionBattleSubStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    current_hp: int = None
    support_unit_info: List[UnitData] = None
    skin_data_for_request: List[SkinDataForRequest] = None
    bonus_start_time_list: List[int] = None
    target_time: int = None
    extermination_boss_id_list: List[int] = None
class LegionBattleSupportListResponse(ResponseBase):
    friend_support_unit_list: List[SupportUnitStatus] = None
    general_support_unit_list: List[SupportUnitStatus] = None
class LegionBattleTopResponse(ResponseBase):
    remaining_count: int = None
    sub_boss_list: List[LegionBossInfo] = None
    sub_boss_reward: List[InventoryInfo] = None
    extermination_boss_id_list: List[int] = None
    main_boss_info: LegionBossInfo = None
    deck_list: List[DeckData] = None
    battle_bonus_list: List[LegionBattleBonus] = None
    target_time: int = None
    my_support_list: List[SupportUnitSetting] = None
    add_present_count: int = None
    missions: List[UserMissionInfo] = None
class LegionBattleUpdateDeckResponse(ResponseBase):
    pass
class LoadIndexResponse(ResponseBase):
    user_info: UserInfo = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    user_gold_bank_info: UserBankGoldInfo = None
    unit_list: List[UnitData] = None
    user_chara_info: List[UserChara] = None
    deck_list: List[LoadDeckData] = None
    material_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_equip: List[InventoryInfo] = None
    user_ex_equip: List[ExtraEquipInfo] = None
    user_clan_battle_ex_equip_restriction: List[RestrictionExtraEquip] = None
    today_start_level: int = None
    shop: Shop = None
    tips_id_list: List[int] = None
    ini_setting: IniSetting = None
    daily_reset_time: int = None
    present_count: int = None
    login_bonus_list: LoginBonusList = None
    max_storage_num: int = None
    can_free_gacha: int = None
    can_receive_clan_battle_reward: int = None
    campaign_list: List[int] = None
    read_story_ids: List[int] = None
    clan_like_count: int = None
    dispatch_units: List[UnitDataForClanMember] = None
    clan_battle: ClanBattleData = None
    event_statuses: List[EventStatus] = None
    tower_status: TowerStatus = None
    bgm: List[MusicIdData] = None
    unlock_story_ids: List[int] = None
    can_campaign_gacha: int = None
    start_dash_fes_info_list: List[StartDashFesInfo] = None
    return_fes_info_list: List[ReturnFesInfo] = None
    growth_unit_list: List[GrowthInfo] = None
    pa: int = None
    sdg_start: int = None
    sdg_end: int = None
    cf: RaceLoginBonusInfo = None
    drj: CampaignDate = None
    gacha_point_info_list: List[GachaPointInfo] = None
    voice: UserBirthDayVoice = None
    maintenance_status: MaintenanceStatus = None
    user_my_party: List[UserMyParty] = None
    user_my_party_tab: List[UserMyPartyTab] = None
    user_my_quest: List[UserMyQuest] = None
    csc: CounterStopCoinExchange = None
    cgl: int = None
    ebm: int = None
    lsm: int = None
    last_login_bonus_time: int = None
    friend_support_units: List[SupportUnitSetting] = None
    my_page_exists: bool = None
    my_page: List[MyPage] = None
    limit_still_ids: List[int] = None
    frame_ids: List[int] = None
    read_diary_ids: List[int] = None
    unlock_diary_ids: List[int] = None
    read_relay_story_ids: List[int] = None
    unlock_relay_story_ids: List[int] = None
    read_omp_story_ids: List[int] = None
    unlock_omp_story_ids: List[int] = None
    read_nyx_story_ids: List[int] = None
    unlock_nyx_story_ids: List[int] = None
    nyx_color_id: int = None
    cbm: int = None
    csm: int = None
    tbm: int = None
    dbm: int = None
    force_release_chapter: int = None
    een_n: int = None
    een_r: int = None
    serialcode_restrict_release_time: int = None
    nls: int = None
    event_sub_story: List[EventSubStory] = None
    legion_term: int = None
    part_maintenance_status: List[PartMaintenanceStatus] = None
    bank_bought: int = None
    user_redeem_unit: List[RedeemUnitInfo] = None
    errm: int = None
    taq: TaqGameSetting = None
    sre_term: SreTermInfo = None
    wac_start_time: int = None
    wac_end_time: int = None
    giu: int = None
    recheck_dmm_jewel: str = None
    shmb: int = None
    tvq: int = None
    sar: int = None
    ags: int = None
    rug: int = None
    tpc: int = None
    wcst: int = None
    hapi: int = None
    sdgl: int = None
    sdgl_start: int = None
    sdgl_end: int = None
    unit_role_list: List[UnitRoleInfo] = None
    guarantee_gacha_counter_list: List[GuaranteeGachaCounter] = None
    evmb: int = None
    banner_linked_pack_list: List[BannerLinkedPackList] = None
    adc: int = None
    receive_caravan_dice_count: int = None
    receive_labyrinth_passport_count: int = None
    resident_info: MonthlyGachaInfo = None
    princess_knight_rank_exp: int = None
    princess_knight_info: PrincessKnightInfo = None
    unlocked_topic_talk_event_id_list: List[int] = None
    seven_story_list: List[SevenStory] = None
    gtm: int = None
    mre_story_list: List[MreStory] = None
    crcb: int = None
    tier_pack_info: TierPackInfo = None
class LoadNextDayIndexResponse(ResponseBase):
    daily_reset_time: int = None
    login_bonus_list: LoginBonusList = None
    can_free_gacha: int = None
    can_receive_clan_battle_reward: int = None
    campaign_list: List[int] = None
    present_count: int = None
    shop: Shop = None
    event_statuses: List[EventStatus] = None
    can_campaign_gacha: int = None
    dispatch_units: List[UnitDataForClanMember] = None
    cf: RaceLoginBonusInfo = None
    maintenance_status: MaintenanceStatus = None
    csc: CounterStopCoinExchange = None
    friend_support_units: List[SupportUnitSetting] = None
    start_dash_fes_info_list: List[StartDashFesInfo] = None
    return_fes_info_list: List[ReturnFesInfo] = None
    unlock_story_ids: List[int] = None
    legion_term: int = None
    part_maintenance_status: List[PartMaintenanceStatus] = None
    sre_term: SreTermInfo = None
    taq_banner_status: int = None
    taq_coop_room_id: int = None
    wac_start_time: int = None
    wac_end_time: int = None
    tvq: int = None
    sar: int = None
    mss: int = None
    ags: int = None
    rug: int = None
    ini_setting: IniSetting = None
    tpc: int = None
    wcst: int = None
    hapi: int = None
    event_sub_story: List[EventSubStory] = None
    banner_linked_pack_list: List[BannerLinkedPackList] = None
    adc: int = None
    receive_caravan_dice_count: int = None
    receive_labyrinth_passport_count: int = None
    hsm: int = None
    guarantee_gacha_counter_list: List[GuaranteeGachaCounter] = None
    resident_info: MonthlyGachaInfo = None
    cns: int = None
    gtm: int = None
    crcb: int = None
class MirokuBattleFinishResponse(ResponseBase):
    damage_result: int = None
    attack_count: int = None
    boss_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class MirokuBattleGetBossInfoResponse(ResponseBase):
    solo_boss_info: SreMainBossInfo = None
    deck_list: List[LoadDeckData] = None
class MirokuBattleRetireResponse(ResponseBase):
    pass
class MirokuBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    mode_info: List[SreMainModeInfo] = None
    enemy_unit_list: List[SreEnemyUnit] = None
    support_unit_info: List[UnitData] = None
    skin_data_for_request: List[SkinDataForRequest] = None
class MirokuBattleTopResponse(ResponseBase):
    is_first_event_access: bool = None
    solo_boss_info: SreMainBossInfo = None
    deck_list: List[DeckData] = None
    my_support_list: List[SupportUnitSetting] = None
    raid_boss_reward: List[InventoryInfo] = None
    extermination_boss_id_list: List[int] = None
    add_present_count: int = None
    missions: List[UserMissionInfo] = None
class MirokuBattleUpdateDeckResponse(ResponseBase):
    pass
class MissionAcceptResponse(ResponseBase):
    team_level: int = None
    team_exp: int = None
    stamina_info: UserStaminaInfo = None
    rewards: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
    release_contents: List[ReleaseContentData] = None
    room_item_level_mission: List[int] = None
    season_pack_mission_info_list: List[SeasonPackMissionInfo] = None
class MissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    season_pack: List[UserSeasonPackInfo] = None
    daily_reset_time: int = None
class MultiUnlockRaritySixSlotResponse(ResponseBase):
    unit_data: UnitData = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
class MusicBuyResponse(ResponseBase):
    music_id: int = None
    purchased_time: int = None
    item_data: List[InventoryInfo] = None
class MusicSetResponse(ResponseBase):
    pass
class MusicTopResponse(ResponseBase):
    bgm_keys: List[int] = None
    music_list_purchased: List[MusicPurchasedData] = None
class MyPageRegisterMyPageResponse(ResponseBase):
    pass
class OtherClanInfoResponse(ResponseBase):
    clan: OtherClanData = None
    current_clan_battle_mode: int = None
    current_battle_joined: int = None
class PctFinishResponse(ResponseBase):
    bonus_list: List[PctBonusInfo] = None
    final_pct_point: int = None
    after_pct_point: int = None
    after_pct_unit_point: PctUnitPointInfo = None
    add_present_count: int = None
class PctStartResponse(ResponseBase):
    seed: int = None
    pct_play_id: int = None
class PctTopResponse(ResponseBase):
    pct_point: int = None
    unit_pct_point_list: List[PctUnitPointInfo] = None
    cacao_list: List[PctCacaoInfo] = None
class PictureBookResponse(ResponseBase):
    item_list: List[InventoryInfoShort] = None
    user_equip: List[InventoryInfoShort] = None
    ex_equip_id_list: List[int] = None
class PkbFinishSoloResponse(ResponseBase):
    current_score: int = None
    total_score: int = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class PkbFinishVsResponse(ResponseBase):
    current_score: int = None
    total_score: int = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class PkbReadCatalogResponse(ResponseBase):
    pass
class PkbReadRankingResponse(ResponseBase):
    pass
class PkbStartSoloResponse(ResponseBase):
    play_id: int = None
    seed: int = None
class PkbStartVsResponse(ResponseBase):
    play_id: int = None
    seed: int = None
class PkbTopResponse(ResponseBase):
    total_score: int = None
    total_score_solo: int = None
    total_score_vs: int = None
    solo_high_score_info: PkbHighScoreInfo = None
    vs_high_score_info: PkbHighScoreInfo = None
    simple_solo_high_score_info: PkbHighScoreInfo = None
    simple_vs_high_score_info: PkbHighScoreInfo = None
    catalog_info: PkbCatalogInfo = None
    ranking_info: PkbRankingInfo = None
    simple_ranking_info: PkbRankingInfo = None
class PresentHistoryResponse(ResponseBase):
    present_history: List[PresentHistoryInfo] = None
class PresentIndexResponse(ResponseBase):
    present_info_list: List[PresentParameter] = None
    present_count: int = None
class PresentReceiveAllResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    stamina_info: UserStaminaInfo = None
    flag_over_limit: int = None
    flag_expiration: int = None
    present_info_list: List[PresentParameter] = None
    arena_count_info: ArenaCountInfo = None
    grand_arena_count_info: GrandArenaCountInfo = None
class PresentReceiveSingleResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    stamina_info: UserStaminaInfo = None
    flag_over_limit: int = None
    flag_expiration: int = None
    arena_count_info: ArenaCountInfo = None
    grand_arena_count_info: GrandArenaCountInfo = None
class ProfileFavoriteUnitResponse(ResponseBase):
    pass
class ProfileGetResponse(ResponseBase):
    user_info: ProfileUserInfo = None
    quest_info: ProfileQuestInfo = None
    favorite_unit: UnitDataForView = None
    clan_name: str = None
    own_clan_role: int = None
    clan_invite_result_code: int = None
    invite_enable_time: int = None
    friend_support_units: List[SupportUnitForProfile] = None
    clan_support_units: List[SupportUnitForProfile] = None
    campaign_target_list: List[CampaignTarget] = None
    clan_battle_id: int = None
    clan_battle_mode: int = None
    clan_battle_own_score: int = None
    rename_available_times: RenameAvailableTimes = None
class ProfileMakerGetClanProfileResponse(ResponseBase):
    profile: ClanProfileCardSetting = None
    clan: ClanProfileCardClanInfo = None
class ProfileMakerGetMyProfileResponse(ResponseBase):
    profile: MyProfileCardSetting = None
    score: MyProfileCardScore = None
class ProfileMakerSetClanProfileResponse(ResponseBase):
    pass
class ProfileMakerSetMyProfileResponse(ResponseBase):
    pass
class ProfileRenameResponse(ResponseBase):
    pass
class ProfileSetBirthDayResponse(ResponseBase):
    birthday: int = None
    birthday_period: int = None
class ProfileUpdateCommentResponse(ResponseBase):
    pass
class PsyExchangeResponse(ResponseBase):
    exchanged_material: InventoryInfo = None
class PsyGetPuddingResponse(ResponseBase):
    cooking_status: List[PsyCookingStatus] = None
    total_count: int = None
    pudding_note: List[PsyPuddingNote] = None
    pudding_type_num: int = None
    drama_list: List[PsyDramaList] = None
    complete_drama: int = None
    add_present_count: int = None
class PsyReadDramaResponse(ResponseBase):
    release_pudding_id_list: List[int] = None
class PsyReadPuddingNoteResponse(ResponseBase):
    pass
class PsyStartCookingResponse(ResponseBase):
    cooking_status: List[PsyCookingStatus] = None
    material_count: int = None
    total_count: int = None
    pudding_note: List[PsyPuddingNote] = None
    pudding_type_num: int = None
    drama_list: List[PsyDramaList] = None
    complete_drama: int = None
    add_present_count: int = None
class PsyTopResponse(ResponseBase):
    psy_setting: PsySetting = None
    cooking_status: List[PsyCookingStatus] = None
    total_count: int = None
    pudding_note: List[PsyPuddingNote] = None
    pudding_type_num: int = None
    drama_list: List[PsyDramaList] = None
    material_count: int = None
class QuestFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    reward_list: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    unlock_quest_list: List[int] = None
    unlock_dungeon_area_id: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    open_story_ids: List[UserStory] = None
    quest_id: int = None
    clear_flag: int = None
    result_type: int = None
    daily_clear_count: int = None
    add_present_count: int = None
    release_contents: List[ReleaseContentData] = None
    clan_point: ClanPoint = None
    state_exchange_stamina: eExchangeStaminaState = None
    user_gold: UserGold = None
    caravan_dice_point: int = None
    stamina_point: InventoryInfo = None
class QuestRecoverChallengeMultipleResponse(ResponseBase):
    user_jewel: UserJewel = None
    user_quest: List[QuestRecoverInfo] = None
    user_talent_quest: List[TalentQuestRecoverInfo] = None
class QuestRecoverChallengeResponse(ResponseBase):
    user_jewel: UserJewel = None
    user_quest: QuestRecoverInfo = None
class QuestReplayListResponse(ResponseBase):
    replay_list: List[QuestReplayData] = None
class QuestReplayResponse(ResponseBase):
    user_unit_list: List[UnitData] = None
    quest_wave_info: List[WaveEnemyInfoList] = None
    enemy_list: List[UnitData] = None
    team_level: int = None
    princess_knight_info: PrincessKnightInfo = None
    unit_role_list: List[UnitRoleInfo] = None
class QuestReplayReportResponse(ResponseBase):
    pass
class QuestRetireResponse(ResponseBase):
    pass
class QuestSkipMultipleResponse(ResponseBase):
    quest_result_list: List[QuestResultList] = None
    bonus_reward_list: List[InventoryInfo] = None
    level_info: LevelInfo = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_info: UserStaminaInfo = None
    daily_clear_count: int = None
    daily_challenge_count: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
    clan_point: ClanPoint = None
    state_exchange_stamina: eExchangeStaminaState = None
    caravan_dice_point: int = None
    talent_quest_area_info: List[TalentQuestAreaInfo] = None
    stamina_point: InventoryInfo = None
class QuestSkipResponse(ResponseBase):
    quest_result_list: List[QuestResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    level_info: LevelInfo = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_info: UserStaminaInfo = None
    daily_clear_count: int = None
    daily_challenge_count: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
    clan_point: ClanPoint = None
    state_exchange_stamina: eExchangeStaminaState = None
    caravan_dice_point: int = None
    stamina_point: InventoryInfo = None
class QuestStartResponse(ResponseBase):
    quest_wave_info: List[WaveEnemyInfoList] = None
    limit_time: int = None
    quest_id: int = None
    enemy_list: List[UnitData] = None
    user_info: UserStaminaInfo = None
    battle_log_id: int = None
    seed: int = None
    skin_data_for_request: List[SkinDataForRequest] = None
    user_gold: UserGold = None
    support_position: int = None
    sub_drop: List[InventoryInfo] = None
class RaceLoginBonusCharaSelectDataResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class RaritySixQuestFinishResponse(ResponseBase):
    quest_id: int = None
    clear_flag: int = None
    result_type: int = None
    add_present_count: int = None
class RaritySixQuestStartResponse(ResponseBase):
    limit_time: int = None
    quest_id: int = None
    enemy_list: List[UnitData] = None
    battle_log_id: int = None
    seed: int = None
    skin_data_for_request: List[SkinDataForRequest] = None
class RedeemUnitRegisterItemResponse(ResponseBase):
    register_num: int = None
class RedeemUnitUnlockResponse(ResponseBase):
    unit_data: UnitData = None
class RoomClanMemberResponse(ResponseBase):
    clan_members: List[RoomUserInfo] = None
class RoomExtendStorageResponse(ResponseBase):
    max_storage_num: int = None
    user_jewel: UserJewel = None
class RoomFreeGiftResponse(ResponseBase):
    level_info: LevelInfo = None
class RoomGiveGiftResponse(ResponseBase):
    level_info: LevelInfo = None
    user_gift_item_list: List[InventoryInfo] = None
class RoomItemBuyResponse(ResponseBase):
    user_room_item_list: List[RoomUserItem] = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
class RoomItemSellResponse(ResponseBase):
    user_room_item_list: List[RoomUserItem] = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
class RoomLevelUpShorteningResponse(ResponseBase):
    user_room_item: RoomUserItem = None
    user_jewel: UserJewel = None
    max_exec_num_list: MaxExecNumList = None
class RoomLikeHistoryResponse(ResponseBase):
    total_like: int = None
    total_be_liked: int = None
    today_like_count: int = None
    today_be_liked_count: int = None
    like_history: List[RoomUserInfo] = None
    unread_count: int = None
    be_liked_history: List[RoomUserInfo] = None
    reward_list: List[InventoryInfo] = None
class RoomLikeResponse(ResponseBase):
    total_like: int = None
    daily_like: int = None
    like_history: List[RoomUserInfo] = None
    reward_list: List[InventoryInfo] = None
    room_user_info: RoomUserInfo = None
class RoomMultiGiveGiftResponse(ResponseBase):
    level_info: LevelInfo = None
    user_gift_item_list: List[InventoryInfo] = None
class RoomMysetDeleteResponse(ResponseBase):
    pass
class RoomMysetListResponse(ResponseBase):
    myset_list: List[RoomMysetElement] = None
class RoomMysetRenameResponse(ResponseBase):
    pass
class RoomMysetSaveResponse(ResponseBase):
    myset_update_time: str = None
class RoomReceiveItemAllResponse(ResponseBase):
    user_room_item_list: List[RoomUserItem] = None
    reward_list: List[InventoryInfo] = None
    stamina_info: UserStaminaInfo = None
    add_present_count: int = None
class RoomReceiveItemResponse(ResponseBase):
    user_room_item: RoomUserItem = None
    reward_list: List[InventoryInfo] = None
    stamina_info: UserStaminaInfo = None
    add_present_count: int = None
class RoomStartResponse(ResponseBase):
    room_layout: RoomWholeLayout = None
    max_storage_num: int = None
    unread_count: int = None
    user_room_item_list: List[RoomUserItem] = None
    event_room_item_get_time_list: List[RoomItemGetTime] = None
    taq_is_new: bool = None
    wac_id: int = None
    start_date_id_list: List[int] = None
    wac_unread_today: bool = None
    add_present_count: int = None
class RoomUpdateResponse(ResponseBase):
    user_room_item_list: List[RoomUserItem] = None
class RoomVisitResponse(ResponseBase):
    room_layout: RoomWholeLayout = None
    user_room_item_list: List[RoomUserItem] = None
    room_user_info: RoomUserInfo = None
    deck_list: List[DeckListDataForView] = None
    unread_count: int = None
    extension_key: RoomExtensionItem = None
    user_gold_bank_info: UserBankGoldInfo = None
class SekaiFinishResponse(ResponseBase):
    pass
class SekaiHistoryReportResponse(ResponseBase):
    history_report: List[HistoryReport] = None
class SekaiRankingInClanResponse(ResponseBase):
    sekai_id: int = None
    my_rank: int = None
    my_damage: int = None
    ranking: List[SekaiRanking] = None
class SekaiRankingResponse(ResponseBase):
    sekai_id: int = None
    my_rank: int = None
    my_damage: int = None
    ranking: List[SekaiRanking] = None
class SekaiRetireResponse(ResponseBase):
    sekai_id: int = None
    my_rank: int = None
    my_damage: int = None
    ranking: List[SekaiRanking] = None
class SekaiStartResponse(ResponseBase):
    enemy_data: UnitData = None
    battle_log_id: int = None
    current_hp: int = None
    user_unit: List[UnitData] = None
    seed: int = None
class SekaiSupportUnitList2Response(ResponseBase):
    support_unit_list: List[ClanBattleSupportUnitLight] = None
class SekaiTopResponse(ResponseBase):
    sekai_id: int = None
    current_hp: int = None
    damage_history: List[DamageHistory] = None
    rank: int = None
    remaining_count: int = None
class SellItemResponse(ResponseBase):
    item_list: List[InventoryInfo] = None
    material_list: List[InventoryInfo] = None
    user_equip: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
class SendBattleLogCsvResponse(ResponseBase):
    pass
class SerialCodeRegisterResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    serial_campaign_id: int = None
    group_reward_list: List[InventoryInfo] = None
    serial_group_id: int = None
    add_present_count: int = None
class SetMyPartyResponse(ResponseBase):
    pass
class SetMyPartyTabResponse(ResponseBase):
    pass
class SetWacReadStatusResponse(ResponseBase):
    add_present_count: int = None
class ShioriBossBattleFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    result_type: int = None
    unlock_quest_list: List[int] = None
    unlock_story_id: int = None
    unlock_story_id_list: List[int] = None
    quest_rewards: List[InventoryInfo] = None
    first_clear_rewards: List[InventoryInfo] = None
    acquired_gold: int = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    treasure_rewards: List[InventoryInfo] = None
    next_boss: HatsuneEventBossStatus = None
    item_list: List[InventoryInfo] = None
    unlock_unit: UnitData = None
    event_present_list: List[int] = None
    new_dear_story_id_list: List[int] = None
    release_diary_ids: List[int] = None
    new_omp_story_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    damage_result: int = None
    unlock_bosses: List[HatsuneEventBossStatus] = None
    unlock_boss_id_list: List[int] = None
class ShioriBossBattleRetireResponse(ResponseBase):
    pass
class ShioriBossBattleStartResponse(ResponseBase):
    limit_time: int = None
    hit_treasure_nums: List[int] = None
    battle_log_id: int = None
    seed: int = None
    boss_unit_data: UnitData = None
class ShioriDearFinishResponse(ResponseBase):
    before_dear_point_info: DearPointInfo = None
    after_dear_point_info: DearPointInfo = None
    add_present_count: int = None
class ShioriDearTopResponse(ResponseBase):
    unlock_dear_story_info_list: List[DearStoryInfo] = None
    dear_point_info_list: List[DearPointInfo] = None
class ShioriEventTopResponse(ResponseBase):
    event_decks: List[DeckData] = None
    login_count: int = None
    missions: List[UserMissionInfo] = None
    quest_list: List[UserQuestInfo] = None
    quiz: List[EventQuizInfo] = None
    unchoiced_dear_story_id_list: List[int] = None
    release_diary_ids: List[int] = None
    series_info_list: List[HatsuneSeriesInfo] = None
    bosses: List[HatsuneEventBossStatus] = None
    boss_battle_info: List[HatsuneEventBossStatus] = None
    boss_enemy_info: List[HatsuneEventBossEnemyInfo] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
class ShioriFavoriteResponse(ResponseBase):
    pass
class ShioriMissionAcceptResponse(ResponseBase):
    team_level: int = None
    team_exp: int = None
    stamina_info: UserStaminaInfo = None
    rewards: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
    release_contents: List[ReleaseContentData] = None
class ShioriMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    season_pack: List[UserSeasonPackInfo] = None
    daily_reset_time: int = None
    series_info_list: List[HatsuneSeriesInfo] = None
class ShioriQuestFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    reward_list: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    unlock_quest_list: List[int] = None
    unlock_story_id: int = None
    quest_id: int = None
    clear_flag: int = None
    result_type: int = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    daily_clear_count: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    has_drop: int = None
    clan_point: ClanPoint = None
    drop_rewards: List[InventoryInfo] = None
    event_present_list: List[int] = None
    unlock_quiz: List[int] = None
    state_exchange_stamina: eExchangeStaminaState = None
    release_diary_ids: List[int] = None
    new_relay_story_ids: List[int] = None
    new_omp_story_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    user_gold: UserGold = None
    unlock_bosses: List[HatsuneEventBossStatus] = None
    unlock_boss_id_list: List[int] = None
    caravan_dice_point: int = None
    stamina_point: InventoryInfo = None
class ShioriQuestRetireResponse(ResponseBase):
    pass
class ShioriQuestSkipResponse(ResponseBase):
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    quest_result_list: List[QuestResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    item_list: List[InventoryInfo] = None
    daily_clear_count: int = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    state_exchange_stamina: eExchangeStaminaState = None
    release_diary_ids: List[int] = None
    release_nyx_story_ids: List[int] = None
    caravan_dice_point: int = None
    stamina_point: InventoryInfo = None
class ShioriQuestStartResponse(ResponseBase):
    quest_wave_info: List[WaveEnemyInfoList] = None
    user_info: UserStaminaInfo = None
    quest_id: int = None
    battle_log_id: int = None
    seed: int = None
    user_gold: UserGold = None
    support_position: int = None
class ShioriQuizAnswerResponse(ResponseBase):
    is_correct: int = None
    unlock_quest_list: List[int] = None
    unlock_quiz: List[int] = None
    add_present_count: int = None
class ShioriReadDiaryResponse(ResponseBase):
    pass
class ShioriReadNyxStoryResponse(ResponseBase):
    pass
class ShioriReadRelayStoryResponse(ResponseBase):
    pass
class ShioriTopResponse(ResponseBase):
    new_event_list: List[int] = None
    clear_event_list: List[int] = None
    my_select_list: List[int] = None
class ShopAlchemyResponse(ResponseBase):
    team_level: int = None
    gold: List[int] = None
    alchemy_reward_list: List[AlchemyReward] = None
    paid_jewel: int = None
    free_jewel: int = None
    paid_gold: int = None
    free_gold: int = None
    alchemy: Alchemy = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    alchemy_reward_time: int = None
    add_present_count: int = None
class ShopBuyResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
    user_jewel: UserJewel = None
class ShopCloseDailyShopResponse(ResponseBase):
    pass
class ShopCloseLimitedShopResponse(ResponseBase):
    pass
class ShopComebackTutorialDailyShopResponse(ResponseBase):
    daily_shop: DailyShop = None
class ShopDetailGoldResponse(ResponseBase):
    detail: List[PaymentGoldDetail] = None
class ShopDetailJewelResponse(ResponseBase):
    detail: List[PaymentJewelDetail] = None
class ShopItemListResponse(ResponseBase):
    shop_list: List[ShopInfo] = None
    is_got_csc: int = None
class ShopRecoverStaminaResponse(ResponseBase):
    recover_stamina: RecoverStamina = None
    user_jewel: UserJewel = None
    user_info: UserStaminaInfo = None
class ShopResetResponse(ResponseBase):
    shop: ShopInfo = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
    user_jewel: UserJewel = None
class ShopWithdrawGoldFromBankResponse(ResponseBase):
    user_gold: UserGold = None
    user_bank_gold_info: UserBankGoldInfo = None
class SjrFinishResponse(ResponseBase):
    current_score: int = None
    total_score: int = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class SjrStartResponse(ResponseBase):
    play_id: int = None
    seed_list: List[int] = None
    course_id_list: List[int] = None
    npc_chara_id_list: List[int] = None
class SjrTopResponse(ResponseBase):
    total_score: int = None
    high_score_info: List[SjrHighScoreInfo] = None
    acquired_sjr_emblem_id_list: List[int] = None
class SkillLevelUpResponse(ResponseBase):
    unit_data: UnitData = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
class SkillRemoveFreeResponse(ResponseBase):
    unit_data: UnitData = None
class SkillSetFreeResponse(ResponseBase):
    unit_data: UnitData = None
class SpaceFinishResponse(ResponseBase):
    damage_result: int = None
    rewards: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
class SpaceRetireResponse(ResponseBase):
    pass
class SpaceStartResponse(ResponseBase):
    boss_unit_data: UnitData = None
    limit_time: int = None
    battle_log_id: int = None
    seed: int = None
class SpaceStoryCheckResponse(ResponseBase):
    pass
class SpaceStoryStartResponse(ResponseBase):
    pass
class SpaceSupportUnitList2Response(ResponseBase):
    support_unit_list: List[ClanBattleSupportUnitLight] = None
class SpaceTopResponse(ResponseBase):
    space_id: int = None
    progress: int = None
    space_battle_id: int = None
    boss_hp: int = None
class SpecialDungeonBattleFinishResponse(ResponseBase):
    quest_id: int = None
    complete: bool = None
    area_quest_list: List[DungeonQuest] = None
    rest_challenge_count: List[RestChallengeInfo] = None
    reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    first_area_clear_flag: int = None
    difficulty: int = None
    total_floor: int = None
    mission_reward_info: List[InventoryInfo] = None
    total_floor_reward_info: List[InventoryInfo] = None
    missions: List[UserMissionInfo] = None
class SpecialDungeonBattleRetireResponse(ResponseBase):
    pass
class SpecialDungeonBattleStartResponse(ResponseBase):
    user_unit: List[UnitData] = None
    versus_user_unit: List[UnitData] = None
    battle_log_id: int = None
    user_gold: UserGold = None
    seed: int = None
    support_unit_hp: int = None
    team_level: int = None
    opponent_team_level: int = None
class SpecialDungeonEnterAreaResponse(ResponseBase):
    difficulty: int = None
    total_floor: int = None
    quest_id: int = None
    mode: int = None
    area_quest_list: List[DungeonQuest] = None
    dungeon_unit: List[DungeonUnit] = None
    rest_challenge_count: List[RestChallengeInfo] = None
    skip_result_list: List[QuestResult] = None
    user_gold: UserGold = None
    add_present_count: int = None
    mission_reward_info: List[InventoryInfo] = None
    total_floor_reward_info: List[InventoryInfo] = None
    is_first: int = None
class SpecialDungeonMylogResponse(ResponseBase):
    actual_logs: List[DungeonMylog] = None
class SpecialDungeonResetResponse(ResponseBase):
    rest_challenge_count: List[RestChallengeInfo] = None
    season_pack_rate: int = None
class SpecialDungeonSpecialBattleFinishResponse(ResponseBase):
    area_quest_list: List[DungeonQuest] = None
    complete: bool = None
    quest_id: int = None
    rest_challenge_count: List[RestChallengeInfo] = None
    reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    first_area_clear_flag: int = None
    difficulty: int = None
    total_floor: int = None
    mission_reward_info: List[InventoryInfo] = None
    total_floor_reward_info: List[InventoryInfo] = None
    missions: List[UserMissionInfo] = None
class SpecialDungeonSpecialBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    user_gold: UserGold = None
    user_unit: List[UnitData] = None
    support_unit_hp: int = None
    versus_user_unit: List[UnitData] = None
    enemy_info: List[DungeonEnemyInfo] = None
class SpecialDungeonSupportUnitListResponse(ResponseBase):
    support_unit_list: List[ClanDispatchUnitLight] = None
class SpecialDungeonTopResponse(ResponseBase):
    difficulty: int = None
    total_floor: int = None
    season_pack_rate: int = None
    clear_num: int = None
    missions: List[UserMissionInfo] = None
class SreAfterindexResponse(ResponseBase):
    my_support_list: List[SupportUnitSetting] = None
    missions: List[UserMissionInfo] = None
class SreBattleFinishResponse(ResponseBase):
    damage_result: int = None
    challenge_rewards: List[InventoryInfo] = None
    expel_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class SreBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    current_raid_hp: int = None
    enemy_unit_list: List[SreEnemyUnit] = None
    support_unit_info: List[UnitData] = None
    skin_data_for_request: List[SkinDataForRequest] = None
    bonus_start_time_list: List[int] = None
    ex_bonus_start_time_list: List[int] = None
    target_time: int = None
    extermination_boss_id_list: List[int] = None
class SreEventTopResponse(ResponseBase):
    last_phase: int = None
    phase: int = None
    remaining_count: int = None
    raid_boss_list: List[SreRaidBossInfo] = None
    raid_boss_reward: List[InventoryInfo] = None
    extermination_boss_id_list: List[int] = None
    deck_list: List[LoadDeckData] = None
    battle_bonus_list: List[SreBonus] = None
    my_support_list: List[SupportUnitSetting] = None
    target_time: int = None
    add_present_count: int = None
    missions: List[UserMissionInfo] = None
    sre_boss_destroyed_list: List[int] = None
    adv_id_list: List[int] = None
class SreEventUpdateDeckResponse(ResponseBase):
    pass
class SreMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class SreMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
class SreSetSupportUnitResponse(ResponseBase):
    my_support_info: SupportUnitSetting = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class SreSupportListResponse(ResponseBase):
    friend_support_unit_list: List[SupportUnitStatus] = None
    general_support_unit_list: List[SupportUnitStatus] = None
class SrtFinishResponse(ResponseBase):
    turn_num_bonus: int = None
    answer_time_bonus: int = None
    wrong_num_bonus: int = None
    current_score: int = None
    total_score_all: int = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class SrtReadCatalogResponse(ResponseBase):
    pass
class SrtStartResponse(ResponseBase):
    play_id: int = None
    seed: int = None
    answer_limit_time: int = None
class SrtTopResponse(ResponseBase):
    total_score_all: int = None
    high_score_info: SrtHighScoreInfo = None
    catalog_info: List[SrtCatalogInfo] = None
class StoryBulkSkipResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class StoryForceReleaseResponse(ResponseBase):
    pass
class StoryMaintenanceCheckResponse(ResponseBase):
    pass
class StoryQuestStartResponse(ResponseBase):
    quest_wave_info: List[WaveEnemyInfoList] = None
    limit_time: int = None
    quest_id: int = None
    enemy_list: List[UnitData] = None
    user_info: UserStaminaInfo = None
    guest_data: List[UnitData] = None
class StoryViewingResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    release_contents: List[ReleaseContentData] = None
    add_present_count: int = None
    unlock_story_ids: List[int] = None
    event_id: int = None
    unlocked_sub_story_list: List[int] = None
    unlock_sub_story_info_list: List[EventSubStoryInfo] = None
    new_dear_story_id_list: List[int] = None
    unlock_quest_ids: List[int] = None
class SubStoryDsbReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryLsvReadStoryResponse(ResponseBase):
    special_reward_list: List[InventoryInfo] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
class SubStoryLtoReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
class SubStoryMhpReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
class SubStoryMmePutPieceResponse(ResponseBase):
    new_sub_story_info_list: List[EventSubStoryInfo] = None
class SubStoryMmeReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
class SubStoryNopReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SubStorySkeConfirmResponse(ResponseBase):
    pass
class SubStorySkeReadStoryResponse(ResponseBase):
    new_sub_story_info: EventSubStoryInfo = None
class SubStorySspReadSspStoryResponse(ResponseBase):
    pass
class SubStorySvdReadStoryResponse(ResponseBase):
    special_reward_list: List[InventoryInfo] = None
class SubStoryXehReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryYsnReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SupportUnitChangeSettingResponse(ResponseBase):
    support_units: SupportUnitSetting = None
    support_time_bonus: List[InventoryInfo] = None
    support_count_bonus: List[InventoryInfo] = None
    add_present_count: int = None
class SupportUnitGetSettingResponse(ResponseBase):
    friend_support_units: List[SupportUnitSetting] = None
    clan_support_units: List[SupportUnitSetting] = None
    clan_support_available_status: int = None
class TaqCoopAnswerNpcResponse(ResponseBase):
    pass
class TaqCoopAnswerResponse(ResponseBase):
    is_answered: bool = None
class TaqCoopCancelRoomResponse(ResponseBase):
    pass
class TaqCoopChangeEntryTypeResponse(ResponseBase):
    pass
class TaqCoopCloseRetrySameMemberResponse(ResponseBase):
    pass
class TaqCoopCreateRoomResponse(ResponseBase):
    room_id: int = None
    seed: int = None
    entry_end_time: str = None
    polling_start_time: str = None
    polling_interval: int = None
class TaqCoopEnterRoomAutoResponse(ResponseBase):
    room_id: int = None
    seed: int = None
    entry_end_time: str = None
    polling_start_time: str = None
    polling_interval: int = None
class TaqCoopEnterRoomByIdResponse(ResponseBase):
    room_id: int = None
    seed: int = None
    entry_end_time: str = None
    polling_start_time: str = None
    polling_interval: int = None
class TaqCoopLeaveRoomResponse(ResponseBase):
    pass
class TaqCoopNextQuizResponse(ResponseBase):
    pass
class TaqCoopQuizFinishResponse(ResponseBase):
    pass
class TaqCoopQuizFirstIntervalResponse(ResponseBase):
    pass
class TaqCoopQuizPollingResponse(ResponseBase):
    room_info: TaqRoomInfo = None
    user_list: List[TaqQuizUserInfo] = None
    answer_list: List[TaqAnswerInfo] = None
    checked_quiz_list: List[int] = None
    wave_end_time: str = None
    interval_end_time: str = None
    polling_start_time: str = None
    polling_interval: int = None
    hint_used_count: int = None
class TaqCoopQuizStartResponse(ResponseBase):
    pass
class TaqCoopResultResponse(ResponseBase):
    score_result: TaqScoreResult = None
    reward_list: List[TaqRewardInfo] = None
    emblem_ids: List[int] = None
    completion_emblem_ids: List[int] = None
    add_present_count: int = None
class TaqCoopRetrySameMemberResponse(ResponseBase):
    room_id: int = None
    seed: int = None
    entry_end_time: str = None
    polling_start_time: str = None
    polling_interval: int = None
class TaqCoopRoomListResponse(ResponseBase):
    room_list: List[TaqSearchRoomInfo] = None
class TaqCoopRoomPollingResponse(ResponseBase):
    room_info: TaqRoomInfo = None
    user_list: List[TaqRoomUserInfo] = None
    entry_end_time: str = None
    polling_start_time: str = None
    polling_interval: int = None
class TaqCoopStartIntervalResponse(ResponseBase):
    pass
class TaqCoopUserHintResponse(ResponseBase):
    hint_used_count: int = None
class TaqReadQuizStatusResponse(ResponseBase):
    checked_quiz_list: List[TaqQuizBookStatus] = None
class TaqSoloFinishResponse(ResponseBase):
    score_result: TaqScoreResult = None
    reward_list: List[TaqRewardInfo] = None
    emblem_ids: List[int] = None
    completion_emblem_ids: List[int] = None
    add_present_count: int = None
class TaqSoloStartResponse(ResponseBase):
    seed: int = None
    play_id: int = None
class TaqTopResponse(ResponseBase):
    difficulty_level: int = None
    total_score: int = None
    add_present_count: int = None
    checked_quiz_list: List[TaqQuizBookStatus] = None
class TowerBattleFinishResponse(ResponseBase):
    quest_id: int = None
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    user_gold: UserGold = None
    flag_exchange_team_exp: bool = None
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    clan_point: ClanPoint = None
    clan_member_info: List[TowerClanMemberInfo] = None
    is_joined_clan: int = None
class TowerBattleRetireResponse(ResponseBase):
    clan_member_info: List[TowerClanMemberInfo] = None
    is_joined_clan: int = None
class TowerBattleSkipResponse(ResponseBase):
    user_gold: UserGold = None
    add_present_count: int = None
class TowerBattleStartResponse(ResponseBase):
    user_unit: List[UnitData] = None
    versus_user_unit: List[UnitData] = None
    user_info: UserStaminaInfo = None
    user_gold: UserGold = None
    battle_log_id: int = None
    seed: int = None
    support_unit_hp: int = None
class TowerCloisterBattleFinishResponse(ResponseBase):
    quest_id: int = None
    user_gold: UserGold = None
    add_present_count: int = None
    clan_member_info: List[TowerClanMemberInfo] = None
    cloister_remain_clear_count: int = None
    is_joined_clan: int = None
class TowerCloisterBattleRetireResponse(ResponseBase):
    clan_member_info: List[TowerClanMemberInfo] = None
    is_joined_clan: int = None
class TowerCloisterBattleStartResponse(ResponseBase):
    user_unit: List[UnitData] = None
    versus_user_unit_1: List[UnitData] = None
    versus_user_unit_2: List[UnitData] = None
    versus_user_unit_3: List[UnitData] = None
    user_gold: UserGold = None
    battle_log_id: int = None
    seed: int = None
    reward_list: List[InventoryInfo] = None
    support_unit_hp: int = None
class TowerExBattleFinishResponse(ResponseBase):
    quest_id: int = None
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    user_gold: UserGold = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
    clan_point: ClanPoint = None
    clan_member_info: List[TowerClanMemberInfo] = None
    is_joined_clan: int = None
    reward_list: List[InventoryInfo] = None
class TowerExBattleRetireResponse(ResponseBase):
    pass
class TowerExBattleStartResponse(ResponseBase):
    battle_log_ids: List[int] = None
    seed_list: List[int] = None
    user_party_list: TowerExPartyInfo = None
    versus_user_unit: List[UnitData] = None
    user_info: UserStaminaInfo = None
    user_gold: UserGold = None
class TowerExSupportUnitList2Response(ResponseBase):
    support_unit_list: List[TowerExDispatchUnitLight] = None
class TowerExSupportUnitListResponse(ResponseBase):
    support_unit_list: List[TowerExDispatchUnit] = None
class TowerRehearsalFinishResponse(ResponseBase):
    clan_member_info: List[TowerClanMemberInfo] = None
    is_joined_clan: int = None
class TowerRehearsalStartResponse(ResponseBase):
    user_unit: List[UnitData] = None
    versus_user_unit: List[UnitData] = None
    battle_log_id: int = None
    seed: int = None
    support_unit_hp: int = None
class TowerReplayListResponse(ResponseBase):
    replay_list: List[TowerReplaySummary] = None
class TowerReplayResponse(ResponseBase):
    seed_list: List[int] = None
    party_status_list: TowerReplayPartyStatusList = None
    party_list: TowerReplayPartyList = None
    versus_user_unit: List[UnitData] = None
    team_level: int = None
    team_level_1: int = None
    team_level_2: int = None
    team_level_3: int = None
    princess_knight_info: PrincessKnightInfo = None
    princess_knight_info_1: PrincessKnightInfo = None
    princess_knight_info_2: PrincessKnightInfo = None
    princess_knight_info_3: PrincessKnightInfo = None
    unit_role_list: List[UnitRoleInfo] = None
    unit_role_list_1: List[UnitRoleInfo] = None
    unit_role_list_2: List[UnitRoleInfo] = None
    unit_role_list_3: List[UnitRoleInfo] = None
class TowerReplayReportResponse(ResponseBase):
    pass
class TowerResetResponse(ResponseBase):
    remain_reset_count: int = None
class TowerSupportUnitList2Response(ResponseBase):
    support_unit_list: List[ClanDispatchUnitLight] = None
class TowerSupportUnitListResponse(ResponseBase):
    support_unit_list: List[ClanDispatchUnit] = None
class TowerTopResponse(ResponseBase):
    next_quest_id: int = None
    user_unit: List[TowerUnit] = None
    versus_user_unit: List[TowerUnit] = None
    clan_member_info: List[TowerClanMemberInfo] = None
    remain_reset_count: int = None
    cleared_ex_quest_ids: List[int] = None
    is_joined_clan: int = None
    last_login_schedule_id: int = None
    wave: int = None
    cloister_remain_clear_count: int = None
    cloister_first_cleared_flag: int = None
class TrainingQuestFinishResponse(ResponseBase):
    level_info: LevelInfo = None
    quest_id: int = None
    clear_flag: int = None
    result_type: int = None
    quest_challenge_count: TrainingQuestCount = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    user_info: UserStaminaInfo = None
    user_gold: UserGold = None
class TrainingQuestRetireResponse(ResponseBase):
    pass
class TrainingQuestSkipResponse(ResponseBase):
    quest_result_list: List[QuestResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    level_info: LevelInfo = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_info: UserStaminaInfo = None
    daily_clear_count: int = None
    quest_challenge_count: TrainingQuestCount = None
    add_present_count: int = None
class TrainingQuestStartResponse(ResponseBase):
    quest_wave_info: List[WaveEnemyInfoList] = None
    limit_time: int = None
    quest_id: int = None
    enemy_list: List[UnitData] = None
    user_info: UserStaminaInfo = None
    battle_log_id: int = None
    skin_data_for_request: List[SkinDataForRequest] = None
    seed: int = None
    user_gold: UserGold = None
    support_position: int = None
class TravelCloseSecretTravelResponse(ResponseBase):
    pass
class TravelDecreaseTimeResponse(ResponseBase):
    travel_quest_data: TravelQuestInfo = None
    user_jewel: UserJewel = None
    item_list: List[InventoryInfo] = None
    remain_daily_decrease_count_jewel: int = None
    remain_daily_decrease_count_ticket: int = None
    campaign_list: List[TravelCampaignInfo] = None
class TravelGetTravelQuestStatusResponse(ResponseBase):
    travel_quest_list: List[TravelQuestInfo] = None
    priority_unit_list: List[int] = None
    remain_daily_decrease_count_jewel: int = None
    remain_daily_decrease_count_ticket: int = None
    campaign_list: List[TravelCampaignInfo] = None
class TravelReceiveAllResponse(ResponseBase):
    travel_result: List[TravelResult] = None
    travel_quest_list: List[TravelQuestInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    campaign_list: List[TravelCampaignInfo] = None
class TravelReceiveResponse(ResponseBase):
    travel_result: List[TravelResult] = None
    user_gold: UserGold = None
    add_present_count: int = None
    travel_quest_list: List[TravelQuestInfo] = None
    campaign_list: List[TravelCampaignInfo] = None
class TravelReceiveTopEventRewardResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    drama_id: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    stamina_info: UserStaminaInfo = None
class TravelRetireResponse(ResponseBase):
    travel_result: List[TravelResult] = None
    remain_daily_retire_count: int = None
    add_present_count: int = None
    user_gold: UserGold = None
class TravelStartResponse(ResponseBase):
    travel_quest_list: List[TravelQuestInfo] = None
    user_jewel: UserJewel = None
    item_list: List[InventoryInfo] = None
    remain_daily_decrease_count_jewel: int = None
    remain_daily_decrease_count_ticket: int = None
    campaign_list: List[TravelCampaignInfo] = None
class TravelTopResponse(ResponseBase):
    travel_quest_list: List[TravelQuestInfo] = None
    appear_secret_quest_list: List[TravelAppearSecretQuest] = None
    top_event_list: List[TravelAppearTopEvent] = None
    priority_unit_list: List[int] = None
    remain_daily_retire_count: int = None
    remain_daily_decrease_count_jewel: int = None
    remain_daily_decrease_count_ticket: int = None
    ex_equip_id_list: List[int] = None
    campaign_list: List[TravelCampaignInfo] = None
    ex_event_still_id_list: List[int] = None
    round_event_data: TravelAppearRoundEvent = None
class TravelUpdatePriorityUnitListResponse(ResponseBase):
    pass
class TrialBattleClanBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
class TrialBattleFinishResponse(ResponseBase):
    boss_rewards: List[InventoryInfo] = None
    add_present_count: int = None
class TrialBattleMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class TrialBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
class TrialBattleSupportUnitListResponse(ResponseBase):
    support_unit_list: List[TrialBattleSupportUnit] = None
class TrialBattleTopResponse(ResponseBase):
    quest_list: List[TrialBattleQuestInfo] = None
    missions: List[UserMissionInfo] = None
class TrialClanBattleFinishResponse(ResponseBase):
    score: int = None
class TtkChooseWeaponResponse(ResponseBase):
    pass
class TtkFinishResponse(ResponseBase):
    life_num_bonus: int = None
    coin_num_bonus: int = None
    current_score: int = None
    total_score_all: int = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class TtkReadCatalogResponse(ResponseBase):
    pass
class TtkReadStoryResponse(ResponseBase):
    pass
class TtkStartResponse(ResponseBase):
    play_id: int = None
    seed: int = None
class TtkTopResponse(ResponseBase):
    total_score_all: int = None
    high_score_info: TtkHighScoreInfo = None
    total_coin: int = None
    weapon_in_equipment: int = None
    unlocked_ttk_story_ids: List[int] = None
    read_ttk_story_ids: List[int] = None
    catalog_info: List[TtkCatalogInfo] = None
    condition_emblem_coin: int = None
class TutorialUpdateResponse(ResponseBase):
    step: int = None
    reward_info_list: List[InventoryInfo] = None
    deck_list: List[DeckData] = None
    stamina_info: UserStaminaInfo = None
    prologue_first: PrologueFirstStep = None
    prologue_latter_d: PrologueLatterDStep = None
    quest_one: QuestOneStep = None
    equip: EquipStep = None
    gacha: GachaStep = None
    quest_two: QuestTwoStep = None
    mission: MissionStep = None
class UekBossBattleFinishResponse(ResponseBase):
    result_type: int = None
    damage_result: int = None
    treasure_rewards: List[InventoryInfo] = None
class UekBossBattleRetireResponse(ResponseBase):
    pass
class UekBossBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
class UekTopResponse(ResponseBase):
    current_area: int = None
    missions: List[UserMissionInfo] = None
    boss_info: UekBossInfo = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    unlocked_uek_story_ids: List[int] = None
class UniqueEquipCraftResponse(ResponseBase):
    equip_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class UniqueEquipEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    user_gold: UserGold = None
    item_list: List[InventoryInfo] = None
class UniqueEquipMultiEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    user_gold: UserGold = None
    equip_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
class UniqueEquipRankupResponse(ResponseBase):
    unit_data: UnitData = None
    user_gold: UserGold = None
    equip_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
class UnitChangeMultiAutomaticEnhanceSettingResponse(ResponseBase):
    pass
class UnitCraftEquipResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class UnitCraftEquipUniqueResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class UnitEquipExResponse(ResponseBase):
    pass
class UnitEquipResponse(ResponseBase):
    unit_data: UnitData = None
    equip_data: InventoryInfo = None
class UnitEvolutionRaritySixResponse(ResponseBase):
    unit_data: UnitData = None
class UnitExceedLevelLimitResponse(ResponseBase):
    exceed_stage: int = None
    item_data: List[InventoryInfo] = None
    equip_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class UnitExceedLevelLimitWithExceedItemResponse(ResponseBase):
    exceed_stage: int = None
    item_data: List[InventoryInfo] = None
    equip_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class UnitFavoriteResponse(ResponseBase):
    pass
class UnitFreeAutomaticEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
class UnitFreeEquipResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
class UnitFreeLevelUpResponse(ResponseBase):
    unit_data: UnitData = None
class UnitFreeMultiEvolutionResponse(ResponseBase):
    unit_data: UnitData = None
class UnitFreePromotionResponse(ResponseBase):
    unit_data: UnitData = None
    refund_items: List[InventoryInfo] = None
    add_present_count: int = None
    equip_list: List[InventoryInfo] = None
class UnitGetMultiAutomaticEnhanceSettingResponse(ResponseBase):
    setting: List[int] = None
class UnitGrowthEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    refund_items: List[InventoryInfo] = None
    add_present_count: int = None
    equip_list: List[InventoryInfo] = None
class UnitMultiAutomaticEnhanceResponse(ResponseBase):
    unit_data_list: List[UnitData] = None
    equip_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class UnitMultiEquipResponse(ResponseBase):
    unit_data: UnitData = None
    equip_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
class UnitMultiEvolutionResponse(ResponseBase):
    unit_data_list: List[UnitData] = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
class UnitMultiPromotionResponse(ResponseBase):
    equip_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    refund_items: List[InventoryInfo] = None
    unit_data: UnitData = None
    user_gold: UserGold = None
    add_present_count: int = None
class UnitPromotionResponse(ResponseBase):
    unit_data: UnitData = None
    refund_items: List[InventoryInfo] = None
    add_present_count: int = None
class UnitSetGrowthItemResponse(ResponseBase):
    item_data: List[InventoryInfo] = None
    growth_unit_info: GrowthInfo = None
class UnitSetGrowthItemUniqueResponse(ResponseBase):
    item_data: List[InventoryInfo] = None
    unit_data: UnitData = None
    growth_parameter_list: GrowthParameterList = None
class UnitUniqueEquipResponse(ResponseBase):
    unit_data: UnitData = None
    equip_data: InventoryInfo = None
class UnlockRaritySixSlotResponse(ResponseBase):
    unit_data: UnitData = None
    user_gold: UserGold = None
    item_data: List[InventoryInfo] = None
class UnlockUnitResponse(ResponseBase):
    unit_data: UnitData = None
    item_data: List[InventoryInfo] = None
class UpdateSkipQuestListResponse(ResponseBase):
    pass
class UpdateTabResponse(ResponseBase):
    pass
class UseExpItemResponse(ResponseBase):
    item_data: List[InventoryInfo] = None
    unit_data: UnitData = None
class UserInviteClanListResponse(ResponseBase):
    list: List[InviteClanDetail] = None
class VoteExecResponse(ResponseBase):
    pass
class VoteTopResponse(ResponseBase):
    voted_unit: VotedUnit = None
    ranking: VoteRanking = None
class AbyssBossFinishResponse(ResponseBase):
    result_type: int = None
    unlock_boss_id_list: List[int] = None
    reward_list: List[InventoryInfo] = None
    challenge_reward_list: List[InventoryInfo] = None
    score_reward_list: List[AbyssBossScoreReward] = None
    clear_reward_list: List[InventoryInfo] = None
    acquired_score: int = None
    item_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    user_boss_list: List[AbyssUserBoss] = None
    new_record_damage_flag: bool = None
class AbyssBossRetireResponse(ResponseBase):
    pass
class AbyssBossSkipResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    challenge_reward_list: List[InventoryInfo] = None
    score_reward_list: List[AbyssBossScoreReward] = None
    item_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    acquired_score: int = None
    total_damage: int = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    user_boss_list: List[AbyssUserBoss] = None
class AbyssBossStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class AbyssQuestFinishResponse(ResponseBase):
    quest_id: int = None
    result_type: int = None
    level_info: LevelInfo = None
    user_stamina_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    unlock_quest_list: List[int] = None
    reward_list: List[InventoryInfo] = None
    clear_reward_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    daily_clear_count_list: List[AbyssDailyClearCountList] = None
    stamina_point: InventoryInfo = None
class AbyssQuestRetireResponse(ResponseBase):
    pass
class AbyssQuestSkipMultipleResponse(ResponseBase):
    quest_result_list: List[AbyssQuestSkipResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    item_list: List[InventoryInfo] = None
    user_stamina_info: UserStaminaInfo = None
    level_info: LevelInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    add_present_count: int = None
    daily_clear_count_list: List[AbyssDailyClearCountList] = None
    stamina_point: InventoryInfo = None
class AbyssQuestStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class AbyssRehearsalBossFinishResponse(ResponseBase):
    result_type: int = None
    score_reward_list: List[AbyssBossScoreReward] = None
    acquired_score: int = None
    new_record_damage_flag: bool = None
class AbyssRehearsalBossRetireResponse(ResponseBase):
    pass
class AbyssRehearsalBossStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    support_position: int = None
class AbyssTopResponse(ResponseBase):
    total_score: int = None
    clear_quest_list: List[int] = None
    daily_clear_count_list: List[AbyssDailyClearCountList] = None
    user_boss_list: List[AbyssUserBoss] = None
    last_login_abyss_id: int = None
class AcnBattleRetireResponse(ResponseBase):
    pass
class AcnBossBattleFinishResponse(ResponseBase):
    damage_result: int = None
    reward_list: List[InventoryInfo] = None
    boss_ticket_info: InventoryInfo = None
    user_gold: UserGold = None
    user_jewel: UserJewel = None
    add_present_count: int = None
class AcnBossBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
class AcnEndlessBattleFinishResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    boss_ticket_info: InventoryInfo = None
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    caravan_dice_point: int = None
    add_present_count: int = None
    today_boss_ticket_archived_num: int = None
    today_individual_kill_count: int = None
    kill_gold_reward_info: InventoryInfo = None
    stamina_point: InventoryInfo = None
class AcnEndlessBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
class AcnMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class AcnMissionIndexResponse(ResponseBase):
    missions: List[AcnMission] = None
    daily_reset_time: int = None
class AcnReadResponse(ResponseBase):
    pass
class AcnSpecialBattleFinishResponse(ResponseBase):
    damage_result: int = None
    reward_list: List[InventoryInfo] = None
    boss_ticket_info: InventoryInfo = None
    user_gold: UserGold = None
    user_jewel: UserJewel = None
    add_present_count: int = None
class AcnSpecialBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    mode_info: List[AcnModeInfo] = None
class AcnTopResponse(ResponseBase):
    boss_ticket_limit_num: int = None
    today_boss_ticket_archived_num: int = None
    is_boss_ticket_archived: bool = None
    endless_battle_info_list: List[AcnEndlessBattleInfo] = None
    battle_info_list: List[AcnBossBattleInfo] = None
    special_battle_info: AcnSpecialBattleInfo = None
    unknown_battle_info: AcnUnknownBattleInfo = None
    missions: List[AcnMission] = None
    adv_id_list: List[int] = None
    unlock_quest_mission: AcnUnlockQuestMission = None
class AcnUnknownBattleFinishResponse(ResponseBase):
    damage_result: int = None
    reward_list: List[InventoryInfo] = None
    mission_accept_reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    user_jewel: UserJewel = None
    add_present_count: int = None
class AcnUnknownBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    enemy_unit_list: List[AcnUnknownEnemyUnit] = None
class AlcesCancelSubStatusResultResponse(ResponseBase):
    serial_id: int = None
class AlcesExecSubStatusAutoResponse(ResponseBase):
    sub_status_result_list: List[AlcesSubStatusResult] = None
    after_alces_point: InventoryInfo = None
    user_gold: UserGold = None
    play_effect_id: int = None
class AlcesExecSubStatusResponse(ResponseBase):
    pending_alces_data: AlcesSubStatusResult = None
    current_alces_point: InventoryInfo = None
    user_gold: UserGold = None
    play_effect_id: int = None
class AlcesFixSubStatusResultResponse(ResponseBase):
    fixed_alces_data: ExtraEquipInfo = None
class AlcesLockSlotResponse(ResponseBase):
    alces_data_list: List[AlcesSubStatusResult] = None
class AlcesReadStoryResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class AlcesReceiveTutorialItemResponse(ResponseBase):
    alces_ex_equip: List[ExtraEquipInfo] = None
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class AlcesTopResponse(ResponseBase):
    read_story_id_list: List[int] = None
    appear_story_id: int = None
    pending_alces_data: AlcesSubStatusResult = None
    sub_status_result_list: List[AlcesSubStatusResult] = None
class AlcesUseStoneSubStatusResponse(ResponseBase):
    fixed_alces_data: ExtraEquipInfo = None
    current_alces_stone: InventoryInfo = None
    play_effect_id: int = None
class AsmFinishResponse(ResponseBase):
    score_result: AsmScoreResult = None
    present_reward_list: List[AsmRewardInfo] = None
    unlock_story_list: List[AsmUnlockStory] = None
    memory_gauge_emblem_list: List[AsmMemoryGaugeEmblem] = None
    completion_emblem_list: List[AsmCompletionEmblem] = None
    add_present_count: int = None
class AsmReadQuizStatusResponse(ResponseBase):
    pass
class AsmStartResponse(ResponseBase):
    seed: int = None
    play_id: int = None
class AsmTopResponse(ResponseBase):
    asm_archive_info: List[AsmArchiveInfo] = None
    asm_memory_gauge_info: List[AsmMemoryGaugeInfo] = None
class BattlepassLevelUpResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
class BattlepassReceiveLevelRewardAutoResponse(ResponseBase):
    add_present_count: int = None
    add_present_season_id_list: List[int] = None
class BattlepassReceiveLevelRewardResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    stamina_info: UserStaminaInfo = None
    add_present_count: int = None
class BattlepassReceiveMissionRewardAutoResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    is_battlepass_level_receive_auto: bool = None
class BattlepassReceiveMissionRewardResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
class BattlepassReleaseLineResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
class BattlepassTopResponse(ResponseBase):
    line_list: List[UserBattlepassLineInfo] = None
class BsmBattleFinishResponse(ResponseBase):
    battle_point: int = None
class BsmBattleStartResponse(ResponseBase):
    machine: BsmMachine = None
class BsmCustomizeResponse(ResponseBase):
    pass
class BsmFriendBattlePrepareResponse(ResponseBase):
    background_id: int = None
    friends: List[BsmFriendBattle] = None
    clans: List[BsmFriendBattle] = None
class BsmGachaFinishResponse(ResponseBase):
    gacha_num: int = None
    next_gacha_max_time: int = None
    reward_parts: List[BsmParts] = None
class BsmGachaStartResponse(ResponseBase):
    parts_id_1: int = None
    bonus_id_1: int = None
    joint_id_1: int = None
    parts_id_2: int = None
    bonus_id_2: int = None
    joint_id_2: int = None
class BsmHistoryResponse(ResponseBase):
    history: List[BsmReplay] = None
class BsmMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    reward_emblem_ids: List[int] = None
    reward_parts: List[BsmParts] = None
    add_present_count: int = None
class BsmProtectResponse(ResponseBase):
    pass
class BsmRecycleResponse(ResponseBase):
    gacha_num: int = None
    next_gacha_max_time: int = None
class BsmRivalBattlePrepareResponse(ResponseBase):
    background_id: int = None
    rivals: List[BsmRivalBattle] = None
    npcs: List[BsmRivalBattle] = None
class BsmSoloModeFinishResponse(ResponseBase):
    reward_parts: List[BsmParts] = None
class BsmSoloModeStartResponse(ResponseBase):
    pass
class BsmTopResponse(ResponseBase):
    battle_point: int = None
    last_clear_solo_mode_id: int = None
    gacha_num: int = None
    next_gacha_max_time: int = None
    missions: List[BsmMissionInfo] = None
    machines: List[BsmMyMachine] = None
    parts: List[BsmParts] = None
    reward_parts: List[BsmParts] = None
    parts_max_num: int = None
    parts_process_limit: int = None
    body_min_num: int = None
    wheel_min_num: int = None
    weapon_min_num: int = None
    gadget_min_num: int = None
    gacha_max_count: int = None
    gacha_interval: int = None
    rival_battle_top_point: int = None
    rival_battle_middle_point: int = None
    rival_battle_bottom_point: int = None
    npc_battle_top_point: int = None
    npc_battle_middle_point: int = None
    npc_battle_bottom_point: int = None
    power_coefficient_hp: int = None
    power_coefficient_atk: int = None
class BywayQuestBattleFinishResponse(ResponseBase):
    quest_id: int = None
    clear_flag: int = None
    result_type: int = None
    user_gold: UserGold = None
    add_present_count: int = None
    reward_list: List[InventoryInfo] = None
class BywayQuestBattleRetireResponse(ResponseBase):
    pass
class BywayQuestBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    skin_data_for_request: List[SkinDataForRequest] = None
    support_position: int = None
class BywayQuestDeliveryResponse(ResponseBase):
    add_present_count: int = None
class BywayQuestReplayListResponse(ResponseBase):
    replay_list: List[QuestReplayData] = None
class BywayQuestReplayResponse(ResponseBase):
    user_unit_list: List[UnitData] = None
    team_level: int = None
    princess_knight_info: PrincessKnightInfo = None
    unit_role_list: List[UnitRoleInfo] = None
class BywayQuestReplayReportResponse(ResponseBase):
    pass
class CaravanCoinShopBuyBulkResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
class CaravanCoinShopBuyResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
class CaravanDiceMultiRollResponse(ResponseBase):
    roll_result_list: List[RollResultListData] = None
    skip_bonus_list: List[InventoryInfo] = None
class CaravanDiceRerollResponse(ResponseBase):
    spots_list: List[int] = None
    spots_choices_1: int = None
    spots_choices_2: int = None
    buddy_spots: int = None
class CaravanDiceRollResponse(ResponseBase):
    spots_list: List[int] = None
    spots_choices_1: int = None
    spots_choices_2: int = None
    buddy_spots: int = None
    rival_info: RivalInfo = None
    buddy_reward_list: List[InventoryInfo] = None
class CaravanDishSellResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
class CaravanDishUseResponse(ResponseBase):
    event_id: int = None
    reward_list: List[InventoryInfo] = None
    sub_reward_list: List[InventoryInfo] = None
    surplus_dish_list: List[CaravanDishData] = None
    shop_block_lineup_list: List[CaravanShopBlockLineup] = None
    add_present_count: int = None
class CaravanGachaBlockExecResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    surplus_dish_list: List[CaravanDishData] = None
    rank_list: List[int] = None
    add_present_count: int = None
class CaravanMinigameCccBsFinishResponse(ResponseBase):
    total_score_base: int = None
    total_score_corrected: int = None
    reward_list: List[InventoryInfo] = None
    rival_info: RivalInfo = None
class CaravanMinigameCccBsStartResponse(ResponseBase):
    play_id: int = None
    ccc_chara_id: int = None
    ccc_scenario_id: int = None
class CaravanMinigameCccFinishResponse(ResponseBase):
    total_score_base: int = None
    total_score_corrected: int = None
    apply_event_id_list: List[int] = None
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    rival_info: RivalInfo = None
class CaravanMinigameCccStartResponse(ResponseBase):
    play_id: int = None
    ccc_scenario_id: int = None
    ccc_chara_id: int = None
class CaravanMinigameRetireResponse(ResponseBase):
    minigame_retire_reward: List[InventoryInfo] = None
    add_present_count: int = None
    rival_info: RivalInfo = None
class CaravanMinigameSkipResponse(ResponseBase):
    minigame_skip_reward: List[InventoryInfo] = None
    rival_info: RivalInfo = None
class CaravanMoveResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    surplus_dish_list: List[CaravanDishData] = None
    event_id: int = None
    default_mile_reward: int = None
    spots: int = None
    shop_block_lineup_list: List[CaravanShopBlockLineup] = None
    goal_bonus_list: List[InventoryInfo] = None
    goal_bonus_treasure_list: List[CaravanGoalBonusTreasureData] = None
    lottery_result_list: List[InventoryInfo] = None
    treasure_appraisal_list: List[CaravanTreasureAppraisalData] = None
    treasure_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    minigame_id: int = None
    rival_info: RivalInfo = None
    action_bit_flag: int = None
class CaravanProgressTurnResponse(ResponseBase):
    turn: int = None
    buddy_id: int = None
    buddy_reward_list: List[InventoryInfo] = None
    shop_block_lineup_list: List[CaravanShopBlockLineup] = None
    rival_info: RivalInfo = None
    surplus_dish_list: List[CaravanDishData] = None
class CaravanReadResponse(ResponseBase):
    pass
class CaravanRivalMinigameRetireResponse(ResponseBase):
    rival_info: RivalInfo = None
class CaravanRivalMinigameSkipResponse(ResponseBase):
    rival_info: RivalInfo = None
class CaravanSectionSkipResponse(ResponseBase):
    after_block_id: int = None
    lottery_result_list: List[InventoryInfo] = None
    surplus_dish_list: List[CaravanDishData] = None
    skip_treasure_list: List[InventoryInfo] = None
    treasure_appraisal_list: List[CaravanTreasureAppraisalData] = None
    treasure_reward_list: List[InventoryInfo] = None
    dice_info_after_skip: InventoryInfo = None
    action_bit_flag: int = None
class CaravanShopBlockBuyResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    add_present_count: int = None
class CaravanShortcutChoiceResponse(ResponseBase):
    rival_info: RivalInfo = None
class CaravanSpotsChoiceResponse(ResponseBase):
    pass
class CaravanTopResponse(ResponseBase):
    season_id: int = None
    turn: int = None
    action_bit_flag: int = None
    block_id: int = None
    spots: int = None
    used_dish_id: int = None
    dish_effect_list: List[CaravanDishEffectData] = None
    event_effect_list: List[CaravanEventEffectData] = None
    caravan_dice_point: int = None
    caravan_item_list: List[InventoryInfo] = None
    treasure_list: List[CaravanTreasureData] = None
    dish_list: List[CaravanDishData] = None
    surplus_dish_list: List[CaravanDishData] = None
    coin_shop_list: List[CaravanCoinShopData] = None
    reset_reward: List[InventoryInfo] = None
    shop_block_lineup_list: List[CaravanShopBlockLineup] = None
    goal_reward_list: CaravanTopGoalReward = None
    add_present_count: int = None
    suspended_minigame_id: int = None
    minigame_retire_reward: List[InventoryInfo] = None
    init_reward_list: List[InventoryInfo] = None
    rival_info: RivalInfo = None
    buddy_info: CaravanBuddyListInfoData = None
    buddy_reward_list: List[InventoryInfo] = None
    spots_choices_1: int = None
    spots_choices_2: int = None
    used_dish_id_list: List[int] = None
    shortcut_block_id: int = None
    dice_multiroll_spots_list: List[DiceMultiRollSpotsData] = None
    fastest_goal_turn: int = None
class ColosseumBattleFinishResponse(ResponseBase):
    score: ColosseumScore = None
class ColosseumBattleRetireResponse(ResponseBase):
    pass
class ColosseumBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    versus_user_unit_info: List[UnitData] = None
    versus_princess_knight_info: PrincessKnightInfo = None
class ColosseumHistoryResponse(ResponseBase):
    history: List[ColosseumHistoryInfo] = None
class ColosseumMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class ColosseumMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    add_present_count: int = None
class ColosseumRankingResponse(ResponseBase):
    status: int = None
    score: int = None
    rank: int = None
    ranking: List[ColosseumRankingInfo] = None
class ColosseumReplayResponse(ResponseBase):
    seed: int = None
    team_level: int = None
    user_unit_info: List[UnitData] = None
    versus_user_unit_info: List[UnitData] = None
    my_princess_knight_info: PrincessKnightInfo = None
    versus_princess_knight_info: PrincessKnightInfo = None
class ColosseumTopResponse(ResponseBase):
    schedule_id: int = None
    acceptable_mission_count: int = None
    scores: List[ColosseumScore] = None
class ConnectRankEnhanceResponse(ResponseBase):
    unit_data_list: List[UnitData] = None
    item_data: List[InventoryInfo] = None
class ConnectRankExceedLimitResponse(ResponseBase):
    unit_data: UnitData = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class ConnectShopItemListResponse(ResponseBase):
    shop_list: List[ShopInfo] = None
class CrownBossBattleFinishResponse(ResponseBase):
    result_type: int = None
    clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    unlock_quest_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    unlock_unit: UnitData = None
    new_dear_story_id_list: List[int] = None
    after_target_boss_info: SevenBossInfo = None
class CrownBossBattleRetireResponse(ResponseBase):
    pass
class CrownBossBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
class CrownEventTopResponse(ResponseBase):
    login_count: int = None
    unlock_story_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    unlock_quest_ids: List[int] = None
    missions: List[UserMissionInfo] = None
    unlocked_sub_contents: List[int] = None
    clear_quest_list: List[SevenClearQuest] = None
    boss_info: List[SevenBossInfo] = None
    event_decks: List[DeckData] = None
    limited_mission_progress_list: List[UserMissionProgressInfo] = None
    limited_mission_category: UserLimitedMissionCategoryInfo = None
class CrownFavoriteResponse(ResponseBase):
    pass
class CrownMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class CrownMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
class CrownQuestFinishResponse(ResponseBase):
    quest_id: int = None
    result_type: int = None
    clear_flag: int = None
    level_info: LevelInfo = None
    user_stamina_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    unlock_quest_list: List[int] = None
    reward_list: List[InventoryInfo] = None
    first_clear_reward_list: List[InventoryInfo] = None
    rank_clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    daily_clear_count: int = None
    unlock_boss_ids: List[int] = None
    unlock_story_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    new_dear_story_id_list: List[int] = None
    stamina_point: InventoryInfo = None
class CrownQuestRetireResponse(ResponseBase):
    pass
class CrownQuestSkipMultipleResponse(ResponseBase):
    quest_result_list: List[QuestResultList] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    user_stamina_info: UserStaminaInfo = None
    level_info: LevelInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    daily_clear_count_list: List[SevenDailyClearCount] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    item_list: List[InventoryInfo] = None
    stamina_point: InventoryInfo = None
class CrownQuestStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class CrownUnlockScenarioBossResponse(ResponseBase):
    pass
class DomeBattleFinishResponse(ResponseBase):
    quest_challenge_status: DomeQuestChallengeStatus = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
class DomeBattleRetireResponse(ResponseBase):
    pass
class DomeBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
    versus_user_unit_info: List[UnitData] = None
    versus_princess_knight_info: PrincessKnightInfo = None
class DomeHistoryResponse(ResponseBase):
    history: List[DomeHistoryInfo] = None
class DomeMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
class DomeMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
class DomeReplayResponse(ResponseBase):
    seed: int = None
    team_level: int = None
    user_unit_info: List[UnitData] = None
    versus_user_unit_info: List[UnitData] = None
    my_princess_knight_info: PrincessKnightInfo = None
    my_unit_role_list: List[UnitRoleInfo] = None
    versus_princess_knight_info: PrincessKnightInfo = None
class DomeTopResponse(ResponseBase):
    schedule_id: int = None
    quest_challenge_status_list: List[DomeQuestChallengeStatus] = None
    acceptable_mission_count: int = None
    last_clear_round: int = None
class EmblemPossessionResponse(ResponseBase):
    emblem_possession_list: List[EmblemPossessionStructure] = None
class EmpressBattleFinishResponse(ResponseBase):
    quest_id: int = None
    result_type: int = None
    damage_result: int = None
    attack_count: int = None
    first_clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class EmpressBattleRetireResponse(ResponseBase):
    pass
class EmpressBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position_list: List[int] = None
class EmpressPrincessSelectResponse(ResponseBase):
    pass
class EmpressTopResponse(ResponseBase):
    solo_boss_info_list: List[EmpressBossInfo] = None
    my_support_list: List[SupportUnitSetting] = None
    raid_boss_reward: List[InventoryInfo] = None
    extermination_boss_id_list: List[int] = None
    add_present_count: int = None
    missions: List[UserMissionInfo] = None
    sfc_list: List[SfcSelectData] = None
    event_finish_flag: bool = None
    adv_id_list: List[int] = None
class EmpressUpdateDeckResponse(ResponseBase):
    pass
class EnhanceTalentLevelResponse(ResponseBase):
    princess_knight_rank_exp: int = None
    item_list: List[InventoryInfo] = None
class EnhanceTalentSkillResponse(ResponseBase):
    princess_knight_rank_exp: int = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class EnhanceTeamSkillResponse(ResponseBase):
    princess_knight_rank_exp: int = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class EquipmentMultiAutomaticEnhanceUniqueResponse(ResponseBase):
    unit_data_list: List[UnitData] = None
    equip_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    growth_sphere_unit_id_list: List[int] = None
    growth_sphere_list: List[MultiAutomaticEnhanceUniqueGrowthSphere] = None
    user_gold: UserGold = None
    result_list: List[MultiAutomaticEnhanceUniqueResult] = None
class ExchangeTicketRewardListResponse(ResponseBase):
    exchange_list: List[ExchangeInfo] = None
class ExchangeTicketUseResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
class ExternalPaymentApplyPendingProductListResponse(ResponseBase):
    user_jewel: UserJewel = None
    add_present_count: int = None
    rewards: List[InventoryInfo] = None
    banner_linked_pack_list: List[BannerLinkedPackList] = None
    chara_e_ticket_purchased_times: List[CharaExchangeTicketProductData] = None
    beginner_chara_e_ticket_purchased_times: List[BeginnerCharaExchangeTicketProductData] = None
    season_pack_end_time_info_list: List[SeasonPackEndTimeInfo] = None
class GetClearedUnitListResponse(ResponseBase):
    cleared_unit_list: List[SupportUnitStatus] = None
class GetMreBossSupportListResponse(ResponseBase):
    npc_support_unit_list: List[SupportUnitStatus] = None
class GetReusableSupportListResponse(ResponseBase):
    support_unit_list: List[SupportUnitStatus] = None
class GetSevenScenarioBossSupportListResponse(ResponseBase):
    npc_support_unit_list: List[SupportUnitStatus] = None
class GetValidFriendSupportUnitListResponse(ResponseBase):
    friend_support_unit_list: List[SupportUnitStatus] = None
    general_support_unit_list: List[SupportUnitStatus] = None
class HatsuneExPlusFinishResponse(ResponseBase):
    result_type: int = None
    first_clear_rewards: List[InventoryInfo] = None
    chat_battle_log_flag: int = None
    add_present_count: int = None
    user_gold: UserGold = None
class HatsuneExPlusHistoryResponse(ResponseBase):
    total_attack_count: int = None
    clear_time: int = None
    history: List[EventSpecialBattleExHistory] = None
class HatsuneExPlusResetResponse(ResponseBase):
    ex_plus_info: ExPlusInfo = None
class HatsuneExPlusRetireResponse(ResponseBase):
    pass
class HatsuneExPlusStartResponse(ResponseBase):
    battle_log_id: int = None
    enemy_info: List[EventEnemyInfo] = None
class HatsuneQuestSkipMultipleResponse(ResponseBase):
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    quest_result_list: List[QuestResultList] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    item_list: List[InventoryInfo] = None
    limited_shop_list: List[LimitedShop] = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    state_exchange_stamina: eExchangeStaminaState = None
    new_dear_story_id_list: List[int] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    add_topic_ticket: InventoryInfo = None
    stamina_point: InventoryInfo = None
class HatsuneReadTopicTalkStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class HatsuneTopicTalkGetTopicResponse(ResponseBase):
    lottery_type: int = None
    topic_story_list: List[TopicStoryInfo] = None
    topic_list: List[GetTopicInfo] = None
    additional_type_info: TopicAddInfo = None
    point_up_type_idx_list: List[int] = None
    reward_info: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    special_reward_list: List[InventoryInfo] = None
    expected_topic_info: List[ExpectedTopicInfo] = None
    add_present_count: int = None
class HatsuneTopicTalkTopResponse(ResponseBase):
    topic_story_list: List[TopicStoryInfo] = None
    topic_list: List[int] = None
    daily_free_draw_count: int = None
    draw_count: int = None
    expected_topic_info: List[ExpectedTopicInfo] = None
    first_bonus_ticket: InventoryInfo = None
class HatsuneUnlockRestrictedTopicTalkStoryResponse(ResponseBase):
    pass
class HatsuneUpdateSkipQuestListResponse(ResponseBase):
    pass
class HuntClearPartyListResponse(ResponseBase):
    clear_party_list: List[QuestReplayResultData] = None
class HuntMissionAcceptResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    mission_list: List[UserMissionInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
class HuntQuestFinishResponse(ResponseBase):
    quest_id: int = None
    result_type: int = None
    level_info: LevelInfo = None
    user_stamina_info: UserStaminaInfo = None
    first_clear_reward_list: List[InventoryInfo] = None
    reward_list: List[InventoryInfo] = None
    flag_exchange_team_exp: bool = None
    limited_shop_list: List[LimitedShop] = None
    upper_limit_flag: bool = None
    daily_shop: DailyShop = None
    add_present_count: int = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    state_exchange_stamina: eExchangeStaminaState = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    challenge_status_list: List[int] = None
    stamina_point: InventoryInfo = None
class HuntQuestRetireResponse(ResponseBase):
    pass
class HuntQuestStartResponse(ResponseBase):
    battle_log_id: int = None
    seed: int = None
class HuntTopResponse(ResponseBase):
    schedule_id: int = None
    quest_challenge_status_list: List[HuntChallengeStatus] = None
    mission_list: List[UserMissionInfo] = None
class InvasionBattleFinishResponse(ResponseBase):
    result_type: int = None
    result_score: InvasionResultScore = None
    reward_list: List[InventoryInfo] = None
    clear_reward_list: List[InventoryInfo] = None
    score_reward_list: List[InventoryInfo] = None
    challenge_count: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class InvasionBattleRetireResponse(ResponseBase):
    pass
class InvasionBattleSkipMultipleResponse(ResponseBase):
    acquired_score: int = None
    reward_list: List[InventoryInfo] = None
    score_reward_list: List[InventoryInfo] = None
    challenge_count: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class InvasionBattleSkipResponse(ResponseBase):
    result_score: InvasionResultScore = None
    reward_list: List[InventoryInfo] = None
    score_reward_list: List[InventoryInfo] = None
    challenge_count: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class InvasionBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class InvasionLastBattleFinishResponse(ResponseBase):
    result_type: int = None
    result_score: InvasionResultScore = None
    reward_list: List[InventoryInfo] = None
    clear_reward_list: List[InventoryInfo] = None
    score_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class InvasionLastBattleRetireResponse(ResponseBase):
    pass
class InvasionLastBattleSkipResponse(ResponseBase):
    result_score: InvasionResultScore = None
    reward_list: List[InventoryInfo] = None
    score_reward_list: List[InventoryInfo] = None
    challenge_count: int = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class InvasionLastBattleStartResponse(ResponseBase):
    seed_list: List[int] = None
    battle_log_id_list: List[int] = None
    support_position: int = None
class InvasionMissionAcceptResponse(ResponseBase):
    mission_list: List[UserMissionInfo] = None
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class InvasionTopResponse(ResponseBase):
    schedule_id: int = None
    challenge_count: int = None
    total_score: int = None
    current_challenge_position: int = None
    boss_info_list: List[InvasionBossInfo] = None
    relic_list: List[int] = None
    relic_deck: List[int] = None
    lap_num: int = None
    is_first_enter: bool = None
    mission_list: List[UserMissionInfo] = None
class InvasionUpdateRelicDeckResponse(ResponseBase):
    pass
class ItemConvertAlcesPointResponse(ResponseBase):
    user_equip: List[InventoryInfo] = None
    user_item: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    add_present_count: int = None
class LabyrinthAvoidDefeatResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    use_relic_id: int = None
    status: LabyrinthStatus = None
class LabyrinthBattleFinishResponse(ResponseBase):
    result_type: int = None
    use_relic_id: int = None
    reward_list: List[InventoryInfo] = None
    status: LabyrinthStatus = None
class LabyrinthBattleRetireResponse(ResponseBase):
    pass
class LabyrinthBattleRetryResponse(ResponseBase):
    pass
class LabyrinthBattleSkipResponse(ResponseBase):
    status: LabyrinthStatus = None
    block_status: eLabyrinthBlockStatus = None
class LabyrinthBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
class LabyrinthBossBattleFinishResponse(ResponseBase):
    result_type: int = None
    use_relic_id: int = None
    reward_list: List[InventoryInfo] = None
    status: LabyrinthStatus = None
class LabyrinthBossBattleRetireResponse(ResponseBase):
    pass
class LabyrinthBossBattleStartResponse(ResponseBase):
    seed_list: List[int] = None
    battle_log_id_list: List[int] = None
class LabyrinthChoiceEventResponse(ResponseBase):
    event_result_id: int = None
    status: LabyrinthStatus = None
    after_currency_num: int = None
class LabyrinthChoiceRewardResponse(ResponseBase):
    status: LabyrinthStatus = None
    reward_list: List[InventoryInfo] = None
class LabyrinthCoinShopBuyBulkResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
class LabyrinthEnhanceResponse(ResponseBase):
    after_point: int = None
class LabyrinthEnterResponse(ResponseBase):
    enter_id: int = None
    reward_list: List[InventoryInfo] = None
    status: LabyrinthStatus = None
    map_list: List[LabyrinthMapInfo] = None
    item_list: List[InventoryInfo] = None
class LabyrinthEventEffectResponse(ResponseBase):
    status: LabyrinthStatus = None
    reward_list: List[InventoryInfo] = None
class LabyrinthExitResponse(ResponseBase):
    unit_score: int = None
    relic_score: int = None
    move_score: int = None
    battle_normal_score: int = None
    battle_hard_score: int = None
    battle_hell_score: int = None
    battle_boss_score: int = None
    result_score: int = None
    add_labyrinth_point: int = None
    labyrinth_point_limit_flag: bool = None
    add_enhance_point: int = None
    enhance_point_limit_flag: bool = None
    exit_reward_list: List[InventoryInfo] = None
    treasure_box_reward_list: List[LabyrinthTreasureBoxResult] = None
    rare_treasure_box_reward_list: List[LabyrinthTreasureBoxResult] = None
    rare_treasure_box_count: int = None
    add_present_count: int = None
class LabyrinthGetCandidateUnitResponse(ResponseBase):
    unit_id_list: List[int] = None
class LabyrinthMissionAcceptResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class LabyrinthMissionIndexResponse(ResponseBase):
    mission_list: List[UserMissionInfo] = None
class LabyrinthMoveResponse(ResponseBase):
    status: LabyrinthStatus = None
    reward_list: List[InventoryInfo] = None
class LabyrinthPictureBookAcceptAllResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    add_present_count: int = None
class LabyrinthPointRewardAcceptResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class LabyrinthReRollUnitResponse(ResponseBase):
    status: LabyrinthStatus = None
    pick_unit_list: List[int] = None
    reroll_unit_count: int = None
    after_currency_num: int = None
class LabyrinthResumeResponse(ResponseBase):
    guild_id: int = None
    block_id: int = None
    alpha_rupee: int = None
    status: LabyrinthStatus = None
    map_list: List[LabyrinthMapInfo] = None
    unit_list: List[LabyrinthUnitInfo] = None
    deck_list: List[LoadDeckData] = None
    relic_list: List[LabyrinthRelicInfo] = None
    enter_status: int = None
    treasure_box: int = None
class LabyrinthRetireResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
class LabyrinthRollUnitResponse(ResponseBase):
    status: LabyrinthStatus = None
    pick_unit_list: List[int] = None
class LabyrinthShopBuyResponse(ResponseBase):
    status: LabyrinthStatus = None
    purchase_list: List[InventoryInfo] = None
    after_currency_num: int = None
class LabyrinthShopCloseResponse(ResponseBase):
    status: LabyrinthStatus = None
class LabyrinthShopResetResponse(ResponseBase):
    shop_lineup_list: List[LabyrinthShopLineupInfo] = None
    after_currency_num: int = None
    shop_reset_count: int = None
class LabyrinthSkipResponse(ResponseBase):
    add_labyrinth_point: int = None
    labyrinth_point_limit_flag: bool = None
    add_enhance_point: int = None
    enhance_point_limit_flag: bool = None
    skip_reward_list: List[InventoryInfo] = None
    treasure_box_reward_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    add_present_count: int = None
    treasure_box_count: int = None
    rare_treasure_box_count: int = None
class LabyrinthSummonUnitResponse(ResponseBase):
    status: LabyrinthStatus = None
    unit_info_list: List[LabyrinthUnitInfo] = None
class LabyrinthTopResponse(ResponseBase):
    labyrinth_point: int = None
    labyrinth_reward_received_point: int = None
    labyrinth_enhance_point: int = None
    labyrinth_enhance_node_list: List[int] = None
    acceptable_mission_count: int = None
    picture_book_info: LabyrinthPictureBookInfo = None
    enter_id: int = None
    guild_id: int = None
    difficulty: int = None
    guild_cleared_difficulty_list: List[LabyrinthGuildClearedDifficultyInfo] = None
    reward_list: List[InventoryInfo] = None
    coin_shop_list: List[LabyrinthCoinShopInfo] = None
    skip_id_list: List[int] = None
    renovation_release_time: str = None
class LabyrinthUpdateDeckResponse(ResponseBase):
    pass
class LabyrinthUpdateSkipListResponse(ResponseBase):
    pass
class LabyrinthUseRelicResponse(ResponseBase):
    status: LabyrinthStatus = None
    reward_list: List[InventoryInfo] = None
class LimitedMissionReadCategoryAnimationResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    mission_progress_list: List[UserMissionProgressInfo] = None
    category_info: UserLimitedMissionCategoryInfo = None
    add_present_count: int = None
class LimitedMissionReadGroupAnimationResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    mission_progress_list: List[UserMissionProgressInfo] = None
    category_info: UserLimitedMissionCategoryInfo = None
    add_present_count: int = None
class LimitedMissionReceiveRewardListResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    mission_progress_list: List[UserMissionProgressInfo] = None
    category_info: UserLimitedMissionCategoryInfo = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    team_level: int = None
    team_exp: int = None
    stamina_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    add_present_count: int = None
class LogConnectionErrorResponse(ResponseBase):
    pass
class MirageFloorQuestFinishResponse(ResponseBase):
    result_type: int = None
    clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    reward_full_time: int = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class MirageFloorQuestRetireResponse(ResponseBase):
    pass
class MirageFloorQuestStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class MirageNemesisFinishResponse(ResponseBase):
    result_type: int = None
    drop_reward_list: List[InventoryInfo] = None
    clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    nemesis_progress: List[MirageNemesisProgress] = None
    clear_count_reset_time: int = None
class MirageNemesisRetireResponse(ResponseBase):
    nemesis_progress: List[MirageNemesisProgress] = None
    clear_count_reset_time: int = None
class MirageNemesisSkipMultipleResponse(ResponseBase):
    drop_reward_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    nemesis_progress: List[MirageNemesisProgress] = None
    clear_count_reset_time: int = None
class MirageNemesisStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class MirageReceiveRewardResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    reward_full_time: int = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
class MirageTopResponse(ResponseBase):
    max_cleared_floor_num: int = None
    nemesis_progress: List[MirageNemesisProgress] = None
    reward_full_time: int = None
    clear_count_reset_time: int = None
class MreBattleFinishResponse(ResponseBase):
    result_type: int = None
    after_target_boss_info: MreBossInfo = None
    unlock_story_id_list: List[int] = None
    first_clear_reward_list: List[InventoryInfo] = None
    clear_reward_list: List[InventoryInfo] = None
    challenge_reward_list: List[InventoryInfo] = None
    item_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class MreBattleRetireResponse(ResponseBase):
    pass
class MreBattleSkipResponse(ResponseBase):
    after_target_boss_info: MreBossInfo = None
    clear_reward_list: List[InventoryInfo] = None
    challenge_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class MreBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    current_raid_hp: int = None
    before_target_boss_info: MreBossInfo = None
class MreGachaExecMultipleResponse(ResponseBase):
    draw_result: List[EventBoxGachaHitRewardInfo] = None
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
class MreGachaExecResponse(ResponseBase):
    draw_result: List[EventBoxGachaHitRewardInfo] = None
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
class MreGachaIndexResponse(ResponseBase):
    event_gacha_info: EventGachaInfo = None
class MreGachaLineupResponse(ResponseBase):
    event_gacha_lineup: List[EventBoxGachaSet] = None
class MreGachaResetResponse(ResponseBase):
    event_gacha_info: EventGachaInfo = None
class MreMissionAcceptResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class MreMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    daily_reset_time: int = None
class MreReceiveRewardAfterEventResponse(ResponseBase):
    gacha_reward_info_list: List[InventoryInfo] = None
    raid_hp_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class MreTopResponse(ResponseBase):
    current_raid_hp: int = None
    boss_info_list: List[MreBossInfo] = None
    mission_list: MreUserMissionInfoAndResetTime = None
    unlock_story_id_list: List[int] = None
    login_bonus: MreLoginBonus = None
    raid_hp_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
    deck_clear_flag: bool = None
class NbbFinishResponse(ResponseBase):
    emblem_list: List[int] = None
    score_reward_list: List[InventoryInfo] = None
    total_score: int = None
    add_present_count: int = None
class NbbStartResponse(ResponseBase):
    play_id: int = None
    seed: int = None
class NbbTopResponse(ResponseBase):
    total_score_list: List[TotalScoreList] = None
    high_score_list: List[HighScoreList] = None
    unlocked_story_list: List[int] = None
    emblem_list: List[int] = None
class PrincessKnightMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class PrincessKnightMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
class ProfilePictureFrameShopBuyBulkResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    purchase_count_list: List[ProfilePictureFrameShopPurchaseCount] = None
    add_present_count: int = None
class ProfilePictureFrameShopBuyCoinResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_jewel: UserJewel = None
class ProfilePictureFrameShopBuyResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    box_open: List[ProfilePictureFrameShopBoxOpenResult] = None
    purchase_count: int = None
    sold: int = None
    is_unlimited_stock: int = None
    add_present_count: int = None
class ProfilePictureFrameShopIndexResponse(ResponseBase):
    currency_item_id: int = None
    jewel_count_per_coin: int = None
    period_lineup_list: List[ProfilePictureFrameShopLineup] = None
    static_lineup_list: List[ProfilePictureFrameShopLineup] = None
class ProfileSetPictureFrameResponse(ResponseBase):
    frame_id: int = None
class RoomMultiLevelUpResponse(ResponseBase):
    user_room_item_list: List[RoomUserItem] = None
    reward_list: List[InventoryInfo] = None
    stamina_info: UserStaminaInfo = None
    add_present_count: int = None
    item_data: List[InventoryInfo] = None
class SeasonPassBuyLevelResponse(ResponseBase):
    user_jewel: UserJewel = None
    seasonpass_level: int = None
    user_point: int = None
    point_limit_flag: int = None
    exchange_rewards: List[ExchangeRewards] = None
class SeasonPassIndexResponse(ResponseBase):
    is_buy: int = None
    seasonpass_level: int = None
    user_point: int = None
    weekly_point: int = None
    missions: List[UserMissionInfo] = None
    received_rewards: List[int] = None
    daily_reset_time: int = None
    weekly_reset_time: int = None
class SeasonPassMissionAcceptResponse(ResponseBase):
    seasonpass_level: int = None
    user_point: int = None
    weekly_point: int = None
    point_limit_flag: int = None
    exchange_rewards: List[ExchangeRewards] = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    release_contents: List[ReleaseContentData] = None
    room_item_level_mission: List[int] = None
class SeasonPassRewardAcceptResponse(ResponseBase):
    stamina_info: UserStaminaInfo = None
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
    received_rewards: List[int] = None
class SelectionTicketExchangeResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
class SerialCodeApplyPendingSerialCodeListResponse(ResponseBase):
    emblem_added: int = None
    add_present_count: int = None
class SevenBossBattleFinishResponse(ResponseBase):
    result_type: int = None
    clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    unlock_quest_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    unlock_unit: UnitData = None
    new_dear_story_id_list: List[int] = None
    after_target_boss_info: SevenBossInfo = None
class SevenBossBattleHistoryResponse(ResponseBase):
    total_attack_count: int = None
    clear_time: int = None
    history: List[EventSpecialBattleExHistory] = None
class SevenBossBattleResetResponse(ResponseBase):
    pass
class SevenBossBattleRetireResponse(ResponseBase):
    pass
class SevenBossBattleStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
class SevenDearFinishResponse(ResponseBase):
    before_dear_point_info: DearPointInfo = None
    after_dear_point_info: DearPointInfo = None
    add_present_count: int = None
class SevenDearTopResponse(ResponseBase):
    unlock_dear_story_info_list: List[DearStoryInfo] = None
    dear_point_info_list: List[DearPointInfo] = None
class SevenGachaExecMultipleAutoResponse(ResponseBase):
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
class SevenGachaExecMultipleResponse(ResponseBase):
    draw_result: List[EventBoxGachaHitRewardInfo] = None
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
class SevenGachaExecResponse(ResponseBase):
    draw_result: List[EventBoxGachaHitRewardInfo] = None
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
class SevenGachaIndexResponse(ResponseBase):
    event_gacha_info: EventGachaInfo = None
class SevenGachaLineupResponse(ResponseBase):
    event_gacha_lineup: List[EventBoxGachaSet] = None
class SevenGachaResetResponse(ResponseBase):
    event_gacha_info: EventGachaInfo = None
class SevenListoryTopResponse(ResponseBase):
    unlock_sub_contents_story_ids: List[int] = None
    lock_story_condition: List[SevenLockStoryCondition] = None
class SevenMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class SevenMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
    daily_reset_time: int = None
class SevenObtentTopResponse(ResponseBase):
    unlock_sub_contents_story_ids: List[int] = None
    obtent_story_status_list: List[SevenStoryInfo] = None
    lock_story_condition: List[SevenLockStoryCondition] = None
class SevenQuestFinishResponse(ResponseBase):
    quest_id: int = None
    result_type: int = None
    clear_flag: int = None
    level_info: LevelInfo = None
    user_stamina_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    unlock_quest_list: List[int] = None
    reward_list: List[InventoryInfo] = None
    first_clear_reward_list: List[InventoryInfo] = None
    rank_clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    daily_clear_count: int = None
    unlock_boss_ids: List[int] = None
    unlock_story_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    new_dear_story_id_list: List[int] = None
    stamina_point: InventoryInfo = None
class SevenQuestRetireResponse(ResponseBase):
    pass
class SevenQuestSkipMultipleResponse(ResponseBase):
    quest_result_list: List[QuestResultList] = None
    bonus_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    user_stamina_info: UserStaminaInfo = None
    level_info: LevelInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    daily_clear_count_list: List[SevenDailyClearCount] = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    item_list: List[InventoryInfo] = None
    stamina_point: InventoryInfo = None
class SevenQuestStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class SevenQuestTopResponse(ResponseBase):
    sp_ranking_list: List[EventSpecialBattleExRankingInfoList] = None
    multi_skip_setting: SevenQuestBulkSkipInfo = None
class SevenSpBattleFinishResponse(ResponseBase):
    result_type: int = None
    clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    unlock_quest_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    chat_battle_log_flag: int = None
    after_target_boss_info: SevenBossInfo = None
class SevenSpBattleRetireResponse(ResponseBase):
    pass
class SevenSpBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    enemy_info: List[EventEnemyInfo] = None
class SevenSpPlusBattleFinishResponse(ResponseBase):
    result_type: int = None
    clear_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    chat_battle_log_flag: int = None
    after_target_boss_info: SevenBossInfo = None
class SevenSpPlusBattleRetireResponse(ResponseBase):
    pass
class SevenSpPlusBattleStartResponse(ResponseBase):
    battle_log_id: int = None
    enemy_info: List[EventEnemyInfo] = None
    support_position: int = None
class SevenStoryTopResponse(ResponseBase):
    unlock_story_ids: List[int] = None
    lock_story_condition: List[SevenLockStoryCondition] = None
class SevenTopResponse(ResponseBase):
    unlock_story_ids: List[int] = None
    unlock_sub_contents_story_ids: List[int] = None
    unlock_quest_ids: List[int] = None
    login_bonus: SevenLoginBonus = None
    add_present_count: int = None
    missions: List[UserMissionInfo] = None
    unlocked_sub_contents: List[int] = None
    clear_quest_list: List[SevenClearQuest] = None
    boss_info: List[SevenBossInfo] = None
    event_decks: List[DeckData] = None
    limited_mission_progress_list: List[UserMissionProgressInfo] = None
    limited_mission_category: UserLimitedMissionCategoryInfo = None
class SevenUnlockScenarioBossResponse(ResponseBase):
    pass
class SevenUpdateSkipQuestListResponse(ResponseBase):
    pass
class SfcSelectResponse(ResponseBase):
    reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class SfcTopResponse(ResponseBase):
    is_selected: bool = None
class ShopBuyBulkResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
    user_gold: UserGold = None
class SreAdvReadResponse(ResponseBase):
    pass
class StaminaPointShopBuyResponse(ResponseBase):
    purchase_list: List[InventoryInfo] = None
    item_data: List[InventoryInfo] = None
class StaminaPointShopLineupResponse(ResponseBase):
    shop_lineup_list: List[StaminaPointShopLineupInfo] = None
class StaminaPoolGetListResponse(ResponseBase):
    stamina_pool_info: StaminaPoolInfo = None
class StaminaPoolReceiveResponse(ResponseBase):
    user_stamina_info: UserStaminaInfo = None
    is_difference: bool = None
    missions: List[UserMissionInfo] = None
    season_pack: List[UserSeasonPackInfo] = None
    daily_reset_time: int = None
    mission_reward_list: List[InventoryInfo] = None
    limited_present_reward_list: List[InventoryInfo] = None
    unlimited_present_reward_list: List[InventoryInfo] = None
    room_reward_list: List[InventoryInfo] = None
    user_room_item_list: List[RoomUserItem] = None
    present_count: int = None
class StoryDeleteBookmarkResponse(ResponseBase):
    pass
class StoryRegisterBookmarkResponse(ResponseBase):
    pass
class SubStoryAbdReadStoryResponse(ResponseBase):
    unlock_sub_story_info_list: List[EventSubStoryInfo] = None
    reward_info: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    add_present_count: int = None
class SubStoryAbdTopResponse(ResponseBase):
    pass
class SubStoryAisConfirmResponse(ResponseBase):
    pass
class SubStoryAisReadStoryResponse(ResponseBase):
    unlock_sub_story_info_list: List[EventSubStoryInfo] = None
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryApgReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    add_present_count: int = None
    special_reward_list: List[InventoryInfo] = None
class SubStoryApgTopResponse(ResponseBase):
    pass
class SubStoryAsbReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryBmyReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryDvsReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryFpcDrawStoryResponse(ResponseBase):
    hit_sub_story_id: int = None
class SubStoryFpcReadStoryResponse(ResponseBase):
    pass
class SubStoryLssReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    special_reward_list: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    add_present_count: int = None
class SubStoryNydReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
    special_reward_list: List[InventoryInfo] = None
class SubStoryRagReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    user_jewel: UserJewel = None
    add_present_count: int = None
    special_reward_list: List[InventoryInfo] = None
class SubStoryTprReadStoryResponse(ResponseBase):
    pass
class SubStoryTprRegisterSuccessResponse(ResponseBase):
    unlock_sub_story_info_list: List[EventSubStoryInfo] = None
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
    special_reward_list: List[InventoryInfo] = None
class SubStoryWonReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    add_present_count: int = None
class SubStoryWtmReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    special_reward_list: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryWtsReadStoryResponse(ResponseBase):
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class SubStoryXacReadStoryResponse(ResponseBase):
    new_sub_story_info_list: List[EventSubStoryInfo] = None
    reward_info: List[InventoryInfo] = None
    add_present_count: int = None
class TalentQuestFinishResponse(ResponseBase):
    quest_id: int = None
    result_type: int = None
    level_info: LevelInfo = None
    user_info: UserStaminaInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    unlock_quest_list: List[int] = None
    daily_shop: DailyShop = None
    reward_list: List[InventoryInfo] = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    user_gold: UserGold = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    talent_quest_area_info: List[TalentQuestAreaInfo] = None
    stamina_point: InventoryInfo = None
class TalentQuestRecoverChallengeResponse(ResponseBase):
    user_jewel: UserJewel = None
    user_talent_quest: TalentQuestRecoverInfo = None
class TalentQuestRetireResponse(ResponseBase):
    pass
class TalentQuestSkipResponse(ResponseBase):
    quest_result_list: List[QuestResult] = None
    bonus_reward_list: List[InventoryInfo] = None
    level_info: LevelInfo = None
    flag_exchange_team_exp: bool = None
    state_exchange_stamina: eExchangeStaminaState = None
    user_gold: UserGold = None
    item_list: List[InventoryInfo] = None
    user_info: UserStaminaInfo = None
    daily_shop: DailyShop = None
    clan_point: ClanPoint = None
    caravan_dice_point: int = None
    add_present_count: int = None
    upper_limit_flag: bool = None
    talent_quest_area_info: List[TalentQuestAreaInfo] = None
    stamina_point: InventoryInfo = None
class TalentQuestStartResponse(ResponseBase):
    seed: int = None
    battle_log_id: int = None
    support_position: int = None
class TestBuyMonthlyCardResponse(ResponseBase):
    resident_info: MonthlyGachaInfo = None
class TestBuyTicketResponse(ResponseBase):
    ticket_status: int = None
class TotalRechargeMissionAcceptResponse(ResponseBase):
    rewards: List[InventoryInfo] = None
    add_present_count: int = None
class TotalRechargeMissionIndexResponse(ResponseBase):
    missions: List[UserMissionInfo] = None
class TravelResultRoundEventResponse(ResponseBase):
    current_round_result: TravelRoundEventResult = None
    next_round_event_data: TravelAppearRoundEvent = None
    user_jewel: UserJewel = None
    user_gold: UserGold = None
    add_present_count: int = None
class UniqueEquip1SpecializeResponse(ResponseBase):
    unit_data: UnitData = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class UniqueEquip2MultiEnhanceResponse(ResponseBase):
    unit_data: UnitData = None
    item_list: List[InventoryInfo] = None
    user_gold: UserGold = None
class UnitChangeMultiAutomaticModeResponse(ResponseBase):
    pass
class UnitChangeMultiAutomaticPromotionSettingResponse(ResponseBase):
    pass
class UnitChangeMultiAutomaticUniqueEquipSettingResponse(ResponseBase):
    pass
class UnitGetMultiAutomaticSettingResponse(ResponseBase):
    enhance_setting_list: List[int] = None
    promotion_setting_list: List[int] = None
    mode: int = None
    unique_equip_setting_list: List[int] = None
class UnitMultiAutomaticPromotionResponse(ResponseBase):
    equip_list: List[InventoryInfo] = None
    unit_data: List[UnitData] = None
    item_data: List[InventoryInfo] = None
    refund_items: List[InventoryInfo] = None
    user_gold: UserGold = None
    add_present_count: int = None
class UnitRoleEnhanceResponse(ResponseBase):
    unit_role_list: List[UnitRoleInfo] = None
    item_data: List[InventoryInfo] = None
    princess_knight_rank_exp: int = None
class UnitRoleGachaExecResponse(ResponseBase):
    reward_info_list: List[InventoryInfo] = None
    add_present_count: int = None
    gacha_level: int = None
    exec_count: int = None
class UnitRoleGachaIndexResponse(ResponseBase):
    gacha_level: int = None
    exec_count: int = None
    reward_info_list: List[InventoryInfo] = None
