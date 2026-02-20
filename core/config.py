from pydantic_settings import BaseSettings
from dotenv import load_dotenv
from os import getenv

load_dotenv()


class Settings(BaseSettings):
    PHONE: str = getenv("PHONE")
    PUSHKIN_QUATRAINS: list = ["""
       Я к вам пишу – чего же боле?

Что я могу еще сказать?

Теперь, я знаю, в вашей воле

Меня презреньем наказать.

Но вы, к моей несчастной доле

Хоть каплю жалости храня,

Вы не оставите меня.

Сначала я молчать хотела;

Поверьте: моего стыда

Вы не узнали б никогда,

Когда б надежду я имела

Хоть редко, хоть в неделю раз

В деревне нашей видеть вас,

Чтоб только слышать ваши речи,

Вам слово молвить, и потом

Все думать, думать об одном

И день и ночь до новой встречи.

Но, говорят, вы нелюдим;

В глуши, в деревне всё вам скучно,

А мы… ничем мы не блестим,

Хоть вам и рады простодушно.

Зачем вы посетили нас?

В глуши забытого селенья

Я никогда не знала б вас,

Не знала б горького мученья.

Души неопытной волненья

Смирив со временем (как знать?),

По сердцу я нашла бы друга,

Была бы верная супруга

И добродетельная мать.

Другой!.. Нет, никому на свете

Не отдала бы сердца я!

То в вышнем суждено совете…

То воля неба: я твоя;

Вся жизнь моя была залогом

Свиданья верного с тобой;

Я знаю, ты мне послан богом,

До гроба ты хранитель мой…

Ты в сновиденьях мне являлся,

Незримый, ты мне был уж мил,

Твой чудный взгляд меня томил,

В душе твой голос раздавался

Давно… нет, это был не сон!

Ты чуть вошел, я вмиг узнала,

Вся обомлела, запылала

И в мыслях молвила: вот он!

Не правда ль? Я тебя слыхала:

Ты говорил со мной в тиши,

Когда я бедным помогала

Или молитвой услаждала

Тоску волнуемой души?

И в это самое мгновенье

Не ты ли, милое виденье,

В прозрачной темноте мелькнул,

Приникнул тихо к изголовью?

Не ты ль, с отрадой и любовью,

Слова надежды мне шепнул?

Кто ты, мой ангел ли хранитель,

Или коварный искуситель:

Мои сомненья разреши.

Быть может, это все пустое,

Обман неопытной души!

И суждено совсем иное…

Но так и быть! Судьбу мою

Отныне я тебе вручаю,

Перед тобою слезы лью,

Твоей защиты умоляю…

Вообрази: я здесь одна,

Никто меня не понимает,

Рассудок мой изнемогает,

И молча гибнуть я должна.

Я жду тебя: единым взором

Надежды сердца оживи

Иль сон тяжелый перерви,

Увы, заслуженным укором!

Кончаю! Страшно перечесть…

Стыдом и страхом замираю…

Но мне порукой ваша честь,

И смело ей себя вверяю…
"""]
    NAMES: list = [
        # Русские мужские (40)
        "Александр",
        "Дмитрий",
        "Максим",
        "Иван",
        "Сергей",
        "Андрей",
        "Алексей",
        "Артём",
        "Михаил",
        "Егор",
        "Никита",
        "Кирилл",
        "Владимир",
        "Павел",
        "Роман",
        "Олег",
        "Тимофей",
        "Фёдор",
        "Глеб",
        "Даниил",
        "Матвей",
        "Ярослав",
        "Константин",
        "Арсений",
        "Виктор",
        "Василий",
        "Степан",
        "Леонид",
        "Григорий",
        "Пётр",
        "Юрий",
        "Антон",
        "Вадим",
        "Станислав",
        "Вячеслав",
        "Семён",
        "Борис",
        "Аркадий",
        "Захар",
        "Савелий",
        # Русские женские (40)
        "Анна",
        "Мария",
        "Елена",
        "Ольга",
        "Наталья",
        "Екатерина",
        "Анастасия",
        "Татьяна",
        "София",
        "Юлия",
        "Дарья",
        "Ирина",
        "Виктория",
        "Полина",
        "Ксения",
        "Алиса",
        "Валерия",
        "Александра",
        "Вероника",
        "Арина",
        "Елизавета",
        "Маргарита",
        "Марина",
        "Кристина",
        "Светлана",
        "Людмила",
        "Галина",
        "Нина",
        "Надежда",
        "Лариса",
        "Диана",
        "Алёна",
        "Олеся",
        "Таисия",
        "Ульяна",
        "Василиса",
        "Милана",
        "Злата",
        "Вера",
        "Раиса",
        "Лидия",
        "Зоя",
        # Английские мужские (30)
        "James",
        "John",
        "Robert",
        "Michael",
        "William",
        "David",
        "Richard",
        "Joseph",
        "Thomas",
        "Charles",
        "Christopher",
        "Daniel",
        "Matthew",
        "Anthony",
        "Donald",
        "Mark",
        "Paul",
        "Steven",
        "Andrew",
        "Kenneth",
        "Joshua",
        "Kevin",
        "Brian",
        "George",
        "Edward",
        "Ronald",
        "Timothy",
        "Jason",
        "Jeffrey",
        "Ryan",
        # Английские женские (30)
        "Mary",
        "Patricia",
        "Jennifer",
        "Linda",
        "Elizabeth",
        "Barbara",
        "Susan",
        "Jessica",
        "Sarah",
        "Karen",
        "Nancy",
        "Lisa",
        "Betty",
        "Margaret",
        "Sandra",
        "Ashley",
        "Kimberly",
        "Emily",
        "Donna",
        "Michelle",
        "Carol",
        "Amanda",
        "Melissa",
        "Deborah",
        "Stephanie",
        "Rebecca",
        "Laura",
        "Helen",
        "Sharon",
        "Cynthia",
        # Европейские (30)
        "Hans",
        "Klaus",
        "Wolfgang",
        "Fritz",
        "Heinrich",
        "Pierre",
        "Jean",
        "Lucas",
        "Marco",
        "Giuseppe",
        "Francesco",
        "Carlos",
        "Javier",
        "Miguel",
        "Antonio",
        "Lars",
        "Erik",
        "Sven",
        "Bjorn",
        "Henrik",
        "Marie",
        "Claire",
        "Sophie",
        "Isabelle",
        "Camille",
        "Chiara",
        "Elena",
        "Carmen",
        "Lucia",
        "Ingrid",
        "Klara",
        "Franz",
        "Otto",
        "Gunter",
        "Dieter",
        # Азиатские (20)
        "Li",
        "Chen",
        "Wang",
        "Zhang",
        "Liu",
        "Yang",
        "Huang",
        "Zhao",
        "Wu",
        "Zhou",
        "Tanaka",
        "Suzuki",
        "Yamamoto",
        "Sato",
        "Kobayashi",
        "Kim",
        "Park",
        "Lee",
        "Choi",
        "Kang",
        # Остальные популярные (20)
        "Алекс",
        "Маша",
        "Саша",
        "Женя",
        "Лена",
        "Катя",
        "Настя",
        "Дима",
        "Коля",
        "Петя",
        "Вася",
        "Таня",
        "Света",
        "Наташа",
        "Игорь",
        "Влад",
        "Руслан",
        "Тимур",
        "Артур",
        "Давид",
    ]
    NICKS: list = [
        # Космические (30)
        "StarGazer",
        "MoonWalker",
        "MarsColonist",
        "NebulaDrifter",
        "CometHunter",
        "GalaxyRider",
        "OrionHunter",
        "SolarFlare",
        "VoidWalker",
        "AsteroidMiner",
        "SpacePioneer",
        "LunarEcho",
        "StellarWanderer",
        "CosmicVoyager",
        "AlienSeeker",
        "PlanetShifter",
        "Supernova",
        "BlackHole",
        "Pulsar",
        "Quasar",
        "Andromeda",
        "Sirius",
        "Vega",
        "Polaris",
        "Astra",
        "Nova",
        "Eclipse",
        "Apollo",
        "Luna",
        "Cosmo",
        # Фэнтези/мифические (35)
        "FireSpirit",
        "DreamCatcher",
        "DragonSlayer",
        "PhoenixRising",
        "IceWizard",
        "ElvenPrince",
        "DarkKnight",
        "LightBringer",
        "ShadowHunter",
        "WolfShaman",
        "ThunderGod",
        "EarthShaker",
        "WindWalker",
        "SoulKeeper",
        "MysticMage",
        "FairyQueen",
        "DemonHunter",
        "AngelWings",
        "VampireLord",
        "Werewolf",
        "GriffinRider",
        "Pegasus",
        "Centaur",
        "Minotaur",
        "Gryphon",
        "Hydra",
        "Medusa",
        "Zeus",
        "Odin",
        "Thor",
        "Loki",
        "Hercules",
        "Achilles",
        "Merlin",
        "Gandalf",
        # Кибер/техно (35)
        "CyberFox",
        "NeoSoul",
        "TechWizard",
        "DataStream",
        "PixelPusher",
        "CodeBreaker",
        "ByteMaster",
        "DigitalGhost",
        "VirtualReality",
        "AI_Overlord",
        "RoboWarrior",
        "CyberPunk",
        "NetRunner",
        "HackerMan",
        "BinaryStar",
        "QuantumLeap",
        "NeonLight",
        "SynthWave",
        "Glitch",
        "ZeroCool",
        "Phreak",
        "CyberKnight",
        "NeoMatrix",
        "DataViper",
        "TechShaman",
        "DigitalWolf",
        "PixelWarrior",
        "CodeWizard",
        "NetSpider",
        "CyberMage",
        "Robotix",
        "Android",
        "Cyborg",
        "Hologram",
        "CyberDemon",
        # Животные (30)
        "SilverWolf",
        "BlackPanther",
        "GoldenEagle",
        "ArcticFalcon",
        "DesertCoyote",
        "MountainLion",
        "OceanDolphin",
        "ForestBear",
        "JungleTiger",
        "RedPanda",
        "BlueWhale",
        "GreyOwl",
        "WhiteRabbit",
        "SwiftHawk",
        "WildStallion",
        "LoneWolf",
        "SilentCat",
        "NightOwl",
        "FoxHunter",
        "Thunderbird",
        "ElectricEel",
        "PoisonFrog",
        "SpiderMan",
        "BatMan",
        "Phoenix",
        "Dragon",
        "Serpent",
        "Cobra",
        "Viper",
        "Panther",
        # Стильные/абстрактные (30)
        "VelvetVoice",
        "CrystalEyes",
        "GoldenShadow",
        "NeonDreams",
        "ElectricHeart",
        "MidnightRain",
        "MorningDew",
        "AutumnLeaves",
        "SummerBreeze",
        "WinterSnow",
        "SpringFlower",
        "CityLights",
        "DarkAngel",
        "SweetDreams",
        "PureSoul",
        "BrokenHeart",
        "LostSoul",
        "WildChild",
        "FreeSpirit",
        "RebelHeart",
        "SilentEcho",
        "FrozenTears",
        "BurningDesire",
        "HiddenTruth",
        "SecretGarden",
        "EternalFlame",
        "InfiniteDream",
        "MysticRiver",
        "CrimsonRose",
        "IvoryTower",
        # Геймерские (25)
        "NightKiller",
        "ShadowBlade",
        "DeathBringer",
        "PainKiller",
        "SoulReaper",
        "HeadShot",
        "NoScope",
        "ProGamer",
        "GameMaster",
        "LegendKiller",
        "FragMaster",
        "KillSwitch",
        "StealthMode",
        "RageQuit",
        "Respawn",
        "NoobSlayer",
        "BossHunter",
        "RaidLeader",
        "TankMode",
        "HealerPro",
        "RogueAssassin",
        "WarMachine",
        "BattleKing",
        "VictoryShot",
        "LastStand",
        # Коротышки (15)
        "Star",
        "Moon",
        "Sun",
        "Sky",
        "Storm",
        "Rain",
        "Snow",
        "Wind",
        "Fire",
        "Ice",
        "Thunder",
        "Shadow",
        "Light",
        "Dark",
        "Ghost",
        "Soul",
        "Heart",
        "Wolf",
        "Fox",
        "Eagle",
        # Оригинальные из задания (6)
        "StarGazer",
        "MoonWalker",
        "FireSpirit",
        "DreamCatcher",
        "CyberFox",
        "NeoSoul",
    ]
    GROUP_LINKS: list = [
        "https://max.ru/join/Xhb8fDoEPg3u_IpbERtgEsq4me0cfjMMVyNoxQnBebI",
    ]
    CHANNEL_LINKS: list = []

    REPLY_TEXT: bool = getenv("REPLY_TEXT", False)
    REPLY_COUNT: int = getenv("REPLY_COUNT", 1)


settings = Settings()
