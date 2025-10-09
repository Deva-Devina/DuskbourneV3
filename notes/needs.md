| Core Drive                | Micro-Needs                    | Decay Influence | Priority Weight | Behavioral Impact                                            |
| ------------------------- | ------------------------------ | --------------- | --------------- | ------------------------------------------------------------ |
| **Survival**              | Hunger                         | Medium          | High            | Seek food, hunt, forage                                      |
|                           | Thirst                         | Medium-High     | High            | Seek water, drink, risk exposure                             |
|                           | Energy                         | Medium          | High            | Rest, sleep, avoid strenuous tasks                           |
|                           | Health                         | Low-Medium      | Very High       | Seek healing, avoid combat, retreat                          |
|                           | Hygiene                        | Low             | Medium          | Wash, clean, seek safe water                                 |
|                           | Bladder                        | Low             | Low-Medium      | Find relief, may delay if low priority                       |
|                           | Temperature  | Medium          | High            | Seek shelter, adjust clothing, migrate                       |
|                           | Comfort       | Low-Medium      | Medium          | Prioritize resting, optimize sleeping location               |
| **Connection**            | Social                         | Medium          | Medium-High     | Seek companions, form bonds, avoid isolation                 |
|                           | Morale                         | Medium          | High            | Affect risk-taking, combat motivation, task willingness      |
|                           | Trust | Low             | Medium-High     | Cooperate, mentor, share knowledge, avoid conflict           |
| **Exploration**           | Curiosity       | Medium          | Medium          | Explore, experiment, gather resources, learn skills          |
| **Emotion**               | Stress                         | Medium-High     | High            | Withdraw, aggression, poor decision-making, erratic behavior |
|                           | Sanity    | Low             | High            | Hallucinations, irrational decisions, unusual social actions |
| **Reproduction & Legacy** | Lust    | Low-Medium      | Medium          | Seek mates, engage in courtship, influence family planning   |

Temperature & Comfort: “Medium” decay for Temperature is fine, but you may wish to differentiate Thermal and Comfort slightly—Thermal affects survival directly, Comfort affects morale and energy indirectly. Perhaps decoupling them for clarity in AI decision-making will produce richer emergent behaviors.

Trust: Currently set as Low decay and Medium-High priority; this is clever. Consider that if social bonds are neglected over time, Trust might decay faster, creating cascading social consequences.

Sanity: Decay Low, Priority High—yes, this creates rare but dramatic consequences. You might want triggers for accelerated decay under extreme Stress or isolation to make it more dynamic.

Lust: Low-Medium decay, Medium priority is adequate for emergent mating behaviors without dominating survival instincts.

Bladder & Hygiene: You’ve given them lower priority, which is fine for most emergent gameplay. Perhaps a situational modifier (e.g., prolonged neglect of Hygiene affects Morale and Health) would enhance realism.

Stress & Morale: Consider linking Stress and Morale to cumulative outcomes—e.g., high Stress decreases task efficiency, and low Morale reduces willingness to cooperate. These feedback loops can make agents feel alive without direct scripting.