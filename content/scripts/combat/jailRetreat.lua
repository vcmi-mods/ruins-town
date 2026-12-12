local Base = require("battleEvent/battleEvent")
local Script = setmetatable({}, {__index = Base})
Script.__index = Script
local key = "ruinsJailRetreat"
function Script:onBattleSetup(server, battle, unit, other)
    if unit:getSide() ~= ENUM.BattleSide.defender then return end
    local town = battle:getDefendedTown()
    if not town or town:getFaction():getJsonKey() ~= "ruins-town.04modern:ruins" then return end
    -- Native retreat rules ignore negative permission bonuses without an enemy hero.
    if not town:getVisitingHero() and not town:getGarrisonHero() then return end
    local hasJail = false
    for _, building in ipairs(town:getBuildings()) do
        if building:getBuildingType() == "special4" then hasJail = true; break end
    end
    if not hasJail then return end
    -- The defending hero inherits the Jail trigger; exclude that bearer from
    -- the battle-level bonus. This is intentionally not tied to a living stack.
    for _, enemy in ipairs(battle:getUnitsIf(function(u) return u:getSide() == ENUM.BattleSide.attacker and u:isAlive() end)) do
        if enemy:getBonuses({type="BATTLE_CAN_FLEE"}):filter(function(b) return b:getStacking() == key end):size() > 0 then return end
    end
    server:addBattleBonus(battle, {
        type="BATTLE_CAN_FLEE", val=-100, duration="ONE_BATTLE",
        sourceType="OTHER", sourceID="ruinsJailRetreat", stacking=key, hidden=true,
        limiters={ {"noneOf", {type="HAS_ANOTHER_BONUS_LIMITER", bonusType="BATTLE_EVENT_TRIGGER", bonusSubtype="ruins-town:rn_jailRetreat"}} }
    })
end
return Script
