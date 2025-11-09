"""
Data Generator Module

Generates meaningful sentences describing behaviors of dogs, cats, fish, and humans.
Each sentence is limited to 50 words maximum.
"""

import json
import random
from typing import List, Dict


def validate_sentence(sentence: str, max_words: int = 50) -> bool:
    """
    Validate that a sentence meets the word count requirement.

    Args:
        sentence: The sentence to validate
        max_words: Maximum number of words allowed

    Returns:
        True if sentence is valid, False otherwise
    """
    word_count = len(sentence.split())
    return word_count <= max_words and word_count > 0


def generate_dog_sentences(count: int = 30) -> List[Dict[str, str]]:
    """Generate sentences describing dog behaviors."""
    sentences = [
        "The dog wagged its tail enthusiastically when its owner returned home after a long day at work.",
        "Dogs often chase after balls with incredible speed and determination, leaping high to catch them in mid-air.",
        "The loyal dog stayed by its owner's side throughout the night, providing comfort during difficult times.",
        "A pack of dogs communicated through barks, growls, and body language to coordinate their hunting strategy effectively.",
        "The playful puppy rolled around in the grass, enjoying the sunshine and fresh air on a beautiful spring day.",
        "Dogs have an extraordinary sense of smell, capable of detecting scents that humans cannot even begin to perceive.",
        "The protective dog barked loudly at strangers approaching the house, alerting the family to potential danger.",
        "Working dogs herd sheep across vast fields, using instinct and training to keep the flock together and safe.",
        "The dog buried its favorite bone in the backyard, digging a hole and carefully covering it with dirt.",
        "Service dogs are trained to assist people with disabilities, performing tasks that enhance their independence and quality of life.",
        "Dogs greet each other by sniffing, establishing social hierarchies and gathering information about their canine companions.",
        "The excited dog jumped up and down when it saw the leash, knowing a walk was imminent.",
        "Dogs express affection by licking their owner's face, a behavior rooted in their wolf ancestry and pack bonding.",
        "The hunting dog pointed at the hidden bird, freezing in position to alert its handler to the prey's location.",
        "Dogs learn commands through positive reinforcement, eagerly performing tricks in exchange for treats and praise from their trainers.",
        "The tired dog curled up in its bed after hours of playing, falling into a deep and peaceful sleep.",
        "Dogs tilt their heads when hearing unfamiliar sounds, trying to better understand and locate the source of the noise.",
        "The athletic dog competed in agility courses, jumping over hurdles and weaving through poles with remarkable precision and speed.",
        "Dogs mark their territory by urinating on objects, communicating with other dogs through scent markers in the environment.",
        "The rescued dog gradually learned to trust humans again after months of patient care and gentle treatment from its new family.",
        "Dogs pant to regulate their body temperature when they are hot or have been exercising vigorously in warm weather.",
        "The social dog enjoyed playing with other dogs at the park, engaging in chase games and friendly wrestling matches.",
        "Dogs howl to communicate over long distances, a behavior inherited from their wolf ancestors who used it to coordinate pack activities.",
        "The curious dog sniffed every corner of the new house, exploring and familiarizing itself with the unfamiliar environment.",
        "Dogs display jealousy when their owners pay attention to other pets, seeking to regain their place as the center of attention.",
        "The therapy dog visited hospitals to comfort patients, providing emotional support through its calm and gentle presence.",
        "Dogs dream during sleep, their legs twitching and making soft noises as they relive the day's activities in their minds.",
        "The guard dog patrolled the property throughout the night, vigilantly watching for any signs of intrusion or unusual activity.",
        "Dogs communicate their emotions through tail position, with a high wagging tail indicating happiness and excitement while others signal fear.",
        "The beach-loving dog splashed through the waves, retrieving sticks thrown into the water and shaking vigorously upon returning to shore."
    ]

    return [{"text": s, "category": "dog"} for s in sentences[:count]]


def generate_cat_sentences(count: int = 30) -> List[Dict[str, str]]:
    """Generate sentences describing cat behaviors."""
    sentences = [
        "The cat stretched lazily in the warm sunlight streaming through the window, extending its claws and arching its back.",
        "Cats groom themselves meticulously for hours each day, licking their fur to maintain cleanliness and regulate body temperature.",
        "The agile cat jumped onto the highest shelf with effortless grace, landing silently despite the significant height of the leap.",
        "Cats hunt small prey with patience and precision, stalking silently before pouncing with lightning-fast reflexes on their target.",
        "The independent cat preferred solitude most of the time, seeking human attention only when it suited its particular mood.",
        "Cats purr when content, producing a soothing vibration that some believe has therapeutic properties for both cats and humans.",
        "The curious cat investigated every new object in the house, sniffing carefully and tentatively touching it with an outstretched paw.",
        "Cats knead with their paws on soft surfaces, a comforting behavior that originates from kittenhood nursing on their mother.",
        "The nocturnal cat became active at night, racing through the house and playing vigorously when the family was trying to sleep.",
        "Cats use their whiskers as sensitive touch receptors, detecting changes in their environment and navigating in complete darkness.",
        "The territorial cat marked its domain by rubbing its face on furniture, depositing scent from glands located near its cheeks.",
        "Cats bring dead prey to their owners as gifts, demonstrating hunting prowess and possibly attempting to teach hunting skills.",
        "The vocal cat meowed persistently at feeding time, using different sounds to communicate various needs and desires to its owner.",
        "Cats climb trees to escape danger or survey their territory from a high vantage point, though descending can sometimes prove challenging.",
        "The playful cat batted at dangling strings and feathers, displaying hunting instincts through interactive play with simple toys.",
        "Cats hide when feeling unwell or threatened, seeking small enclosed spaces where they feel safe and protected from potential predators.",
        "The affectionate cat rubbed against its owner's legs, marking them with scent and expressing attachment through physical contact.",
        "Cats sharpen their claws on scratching posts, removing dead outer layers and marking territory through visual and scent signals.",
        "The stealthy cat moved silently through the grass, its body low to the ground as it stalked an unsuspecting bird.",
        "Cats sleep for up to sixteen hours per day, conserving energy for short bursts of intense hunting activity in the wild.",
        "The cautious cat approached new situations slowly, carefully assessing potential threats before deciding whether to investigate or retreat.",
        "Cats display their belly as a sign of trust, though this vulnerable position does not always indicate a desire for belly rubs.",
        "The intelligent cat learned to open doors by jumping and pulling down handles, demonstrating problem-solving abilities and determination.",
        "Cats hiss and arch their backs when threatened, making themselves appear larger and more intimidating to potential adversaries.",
        "The fastidious cat covered its waste in the litter box, instinctively hiding evidence of its presence from potential predators.",
        "Cats have excellent night vision, their eyes reflecting light and allowing them to see clearly in conditions humans would find nearly pitch black.",
        "The patient cat sat motionless by the mouse hole for hours, waiting with unwavering focus for its prey to emerge.",
        "Cats communicate through various vocalizations including chirps, trills, and growls, each sound conveying different messages and emotional states.",
        "The flexible cat squeezed through surprisingly small openings, its lack of a rigid collarbone allowing it to fit wherever its head can pass.",
        "Cats groom other cats they are bonded with, strengthening social relationships through this mutual grooming behavior called allogrooming."
    ]

    return [{"text": s, "category": "cat"} for s in sentences[:count]]


def generate_fish_sentences(count: int = 30) -> List[Dict[str, str]]:
    """Generate sentences describing fish behaviors."""
    sentences = [
        "The fish swam in synchronized patterns through the coral reef, moving together as a coordinated school to confuse predators.",
        "Fish dart quickly to the surface to catch floating food, their mouths breaking the water tension as they snatch insects.",
        "The territorial fish aggressively chased intruders away from its chosen area, defending its space and resources from competing species.",
        "Fish use their lateral line system to detect vibrations and movements in the water, sensing nearby objects and other organisms.",
        "The colorful fish displayed bright patterns during mating season, attracting potential partners with vivid hues and elaborate fins.",
        "Fish hide among rocks and plants when threatened, using camouflage and shelter to avoid detection by larger predatory fish.",
        "The bottom-dwelling fish searched for food in the substrate, sifting through sand and gravel with specialized mouth structures.",
        "Fish communicate through chemical signals called pheromones, releasing substances into the water to convey information to other fish.",
        "The migratory fish traveled thousands of miles to return to their birthplace for spawning, following Earth's magnetic fields and ocean currents.",
        "Fish adjust their buoyancy using a swim bladder, an internal gas-filled organ that allows them to maintain depth without constant swimming.",
        "The predatory fish ambushed smaller fish from hiding spots, using sudden bursts of speed to capture unsuspecting prey efficiently.",
        "Fish clean parasites from each other in symbiotic relationships, with cleaner fish removing harmful organisms from larger host fish.",
        "The electric fish generated electrical fields to navigate murky water, detecting objects and prey through distortions in the field.",
        "Fish leap out of the water to escape predators or catch flying insects, demonstrating surprising aerial agility for aquatic creatures.",
        "The nocturnal fish remained hidden during daylight hours, emerging at night to feed when many predators are less active.",
        "Fish build nests for their eggs using bubbles, plants, or excavated depressions, preparing safe environments for their developing offspring.",
        "The schooling fish maintained precise spacing from neighbors, using visual cues to coordinate movements and maintain cohesive group formation.",
        "Fish change color rapidly to blend with surroundings or express emotions, using specialized cells called chromatophores in their skin.",
        "The deep-sea fish produce bioluminescent light to attract prey or mates, glowing in the darkness of the ocean depths.",
        "Fish gulp air from the surface when oxygen levels in water are low, supplementing gill respiration with atmospheric oxygen.",
        "The flat fish lie camouflaged on the ocean floor, their bodies perfectly adapted to blend with sandy or rocky bottom substrates.",
        "Fish perform courtship dances before mating, swimming in elaborate patterns to demonstrate fitness and readiness to potential mates.",
        "The herbivorous fish graze on algae growing on rocks and coral, playing an important role in maintaining ecosystem balance.",
        "Fish rest by reducing activity and hovering in place, though they cannot truly sleep as they lack eyelids to close.",
        "The venomous fish use toxic spines for defense, deterring predators with painful stings delivered through specialized fin rays.",
        "Fish form hierarchies within groups, with dominant individuals claiming the best feeding spots and breeding territories through displays and fights.",
        "The anadromous fish live in saltwater but return to freshwater rivers to spawn, undergoing physiological changes to adapt between environments.",
        "Fish detect temperature changes in the water, moving to preferred thermal zones that optimize their metabolic rates and comfort.",
        "The parental fish guard their eggs and fry from predators, fanning them with fins to provide oxygen and remove debris.",
        "Fish navigate using multiple senses including smell, vision, and electromagnetic detection, creating mental maps of their aquatic territories."
    ]

    return [{"text": s, "category": "fish"} for s in sentences[:count]]


def generate_human_sentences(count: int = 30) -> List[Dict[str, str]]:
    """Generate sentences describing human behaviors."""
    sentences = [
        "Humans communicate complex ideas through spoken and written language, expressing abstract concepts and emotions with sophisticated symbolic systems.",
        "People gather in groups to celebrate important life milestones, creating social bonds through shared rituals and meaningful ceremonies.",
        "Humans use advanced tools and technology to solve problems, continuously innovating and building upon previous generations' knowledge and discoveries.",
        "Children learn through play and exploration, developing cognitive skills and understanding of the world through hands-on experimentation and creativity.",
        "Humans express emotions through facial expressions and body language, conveying feelings without words through universal nonverbal communication signals.",
        "People create and appreciate art in various forms, finding beauty and meaning in music, visual arts, literature, and performance.",
        "Humans cook food using fire and various preparation methods, transforming raw ingredients into nutritious and flavorful meals for sustenance.",
        "Individuals form deep emotional attachments to family and friends, maintaining relationships through regular communication and mutual support over time.",
        "Humans plan for the future and learn from past experiences, using memory and foresight to make decisions and anticipate consequences.",
        "People collaborate on complex projects requiring specialized skills, dividing labor and coordinating efforts to achieve shared goals efficiently.",
        "Humans develop moral and ethical frameworks, contemplating questions of right and wrong and establishing societal norms to guide behavior.",
        "Students acquire knowledge through formal education systems, studying diverse subjects and developing critical thinking skills throughout many years of schooling.",
        "Humans engage in physical exercise to maintain health, participating in sports, fitness activities, and recreational movement for physical and mental wellbeing.",
        "People use humor and laughter to bond socially, sharing jokes and funny stories to create positive emotions and strengthen interpersonal connections.",
        "Humans demonstrate empathy by understanding others' perspectives, offering comfort and support when someone is experiencing difficulty or emotional distress.",
        "Individuals pursue personal hobbies and interests, dedicating time to activities they find fulfilling and enjoyable beyond work obligations and responsibilities.",
        "Humans trade goods and services using complex economic systems, exchanging money and resources to meet needs and acquire desired products.",
        "People record history through writing and other media, preserving knowledge and experiences for future generations to study and learn from.",
        "Humans adapt to different climates and environments, creating shelter, clothing, and technologies appropriate for diverse geographical conditions worldwide.",
        "Individuals experience and process grief when losing loved ones, going through emotional stages of mourning and eventually finding ways to continue living.",
        "Humans engage in scientific inquiry and experimentation, systematically testing hypotheses to understand natural phenomena and expand collective knowledge about reality.",
        "People practice various religions and spiritual traditions, seeking meaning and connection to something greater through beliefs, rituals, and community worship.",
        "Humans care for the young and elderly, showing altruism by dedicating resources to support vulnerable community members who need assistance.",
        "Individuals decorate and personalize living spaces, creating environments that reflect their identity and provide comfort and aesthetic satisfaction for daily life.",
        "Humans negotiate and resolve conflicts through dialogue, using communication and compromise to find peaceful solutions to disagreements and competing interests.",
        "People experience and manage stress from various sources, developing coping mechanisms to handle pressure from work, relationships, and life challenges effectively.",
        "Humans document moments through photography and video, capturing memories and preserving visual records of important events and everyday experiences for posterity.",
        "Individuals set personal goals and work toward achieving them, demonstrating self-discipline and perseverance in pursuit of long-term aspirations and dreams.",
        "Humans show creativity in problem-solving, thinking outside conventional frameworks to develop innovative solutions to novel challenges and obstacles encountered.",
        "People form communities based on shared interests and values, creating social networks that provide belonging, identity, and collective support throughout life."
    ]

    return [{"text": s, "category": "human"} for s in sentences[:count]]


def generate_training_data(sentences_per_category: int = 30) -> List[Dict[str, str]]:
    """
    Generate training dataset with sentences from all categories.

    Args:
        sentences_per_category: Number of sentences to generate per category

    Returns:
        List of sentence dictionaries with text and category
    """
    all_sentences = []
    all_sentences.extend(generate_dog_sentences(sentences_per_category))
    all_sentences.extend(generate_cat_sentences(sentences_per_category))
    all_sentences.extend(generate_fish_sentences(sentences_per_category))
    all_sentences.extend(generate_human_sentences(sentences_per_category))

    # Shuffle to mix categories
    random.shuffle(all_sentences)

    return all_sentences


def generate_test_data(sentences_per_category: int = 10) -> List[Dict[str, str]]:
    """
    Generate test dataset with new sentences from all categories.

    Args:
        sentences_per_category: Number of sentences to generate per category

    Returns:
        List of sentence dictionaries with text and category
    """
    dog_test = [
        "The energetic dog ran circles around the yard, chasing its own tail with endless enthusiasm and playful determination.",
        "Dogs recognize their owners by scent even after long periods of separation, demonstrating remarkable memory and loyalty.",
        "The trained dog responded instantly to hand signals, performing complex commands without requiring any verbal instructions from the handler.",
        "Dogs yawn when they see their owners yawn, displaying empathy and emotional connection through this contagious behavior.",
        "The rescue dog searched through rubble for survivors, using its powerful sense of smell to locate people trapped in disaster areas.",
        "Dogs show excitement when anticipating a car ride, jumping energetically and wagging their tails at the sight of car keys.",
        "The swimming dog paddled through the lake to retrieve a floating toy, demonstrating natural aquatic abilities and strong motivation.",
        "Dogs tilt their ears forward when alert and interested, backward when fearful, using ear position to communicate emotional states clearly.",
        "The companion dog provided emotional support to its owner during anxiety attacks, offering calming presence through instinctive nurturing behavior.",
        "Dogs investigate new dogs cautiously, circling and sniffing to gather information before deciding whether to play or maintain distance."
    ]

    cat_test = [
        "The cat sat in a cardboard box despite having an expensive pet bed nearby, preferring the simple confined space.",
        "Cats slow-blink at people they trust, a gesture that cat behaviorists interpret as a sign of affection and contentment.",
        "The outdoor cat brought live prey into the house, possibly trying to teach hunting skills to its human family members.",
        "Cats react strongly to catnip, rolling and rubbing on the herb which contains compounds that trigger euphoric responses in felines.",
        "The multi-cat household established a clear hierarchy, with dominant cats claiming preferred resting spots and eating first at mealtimes.",
        "Cats chatter when watching birds through windows, making rapid clicking sounds that may represent frustration or hunting excitement.",
        "The elderly cat slept more frequently and moved more slowly, showing signs of aging similar to older humans in daily activities.",
        "Cats dislike water generally but some breeds enjoy swimming, showing that individual personality can override typical feline preferences and instincts.",
        "The cat knocked objects off tables seemingly on purpose, engaging in exploratory behavior to test gravity and object properties repeatedly.",
        "Cats adjust their vocalizations when communicating with humans versus other cats, developing unique sounds specifically for human interaction purposes."
    ]

    fish_test = [
        "The tropical fish displayed aggressive behavior during feeding time, competing vigorously with tank mates for access to floating food particles.",
        "Fish in aquariums recognize their owners and swim excitedly to the glass when they approach, anticipating feeding or interaction opportunities.",
        "The pregnant fish isolated herself from the group, seeking quiet sheltered areas to give birth to live young fish called fry.",
        "Fish exhibit stress through rapid breathing, clamped fins, and color fading when water quality deteriorates or conditions become unsuitable for survival.",
        "The jumping fish leaped over obstacles in the stream during migration, demonstrating impressive athletic abilities and determination to reach spawning grounds.",
        "Fish display dominance through chasing, fin displays, and physical confrontations, establishing pecking orders within confined aquarium spaces efficiently.",
        "The surface-dwelling fish has an upturned mouth adapted for catching insects, while bottom feeders have downward-facing mouths for substrate feeding.",
        "Fish respond to seasonal changes in day length and temperature, triggering spawning behaviors and migrations synchronized with environmental cycles precisely.",
        "The blind cave fish navigates without eyes using lateral line sensitivity, demonstrating evolutionary adaptation to perpetually dark underground environments effectively.",
        "Fish in schools move as one organism, each individual responding to neighbors' movements within milliseconds to maintain cohesive group structure perfectly."
    ]

    human_test = [
        "Humans develop language skills in early childhood, progressing from simple sounds to complex sentences through social interaction and cognitive development.",
        "People organize themselves into complex societies with laws, governments, and institutions that structure behavior and maintain social order across populations.",
        "Humans experience nostalgia when reminded of past experiences, feeling bittersweet emotions associated with memories of earlier life periods and relationships.",
        "Individuals multitask by switching attention between activities, though research shows this reduces efficiency compared to focusing on single tasks sequentially.",
        "Humans form habits through repetition, automating behaviors that initially required conscious effort through neural pathway reinforcement and memory consolidation over time.",
        "People use metaphors and analogies to explain complex concepts, making abstract ideas more understandable by comparing them to familiar concrete experiences.",
        "Humans procrastinate on unpleasant tasks despite knowing the consequences, succumbing to present bias and the desire for immediate gratification over long-term benefits.",
        "Individuals express identity through fashion choices, selecting clothing and accessories that communicate personality, group affiliation, and social status to others.",
        "Humans experience cognitive dissonance when holding contradictory beliefs, feeling psychological discomfort that motivates resolution through rationalization or belief change.",
        "People develop expertise through deliberate practice, spending thousands of hours refining skills with focused effort and feedback to achieve mastery levels."
    ]

    all_test = []
    all_test.extend([{"text": s, "category": "dog"} for s in dog_test[:sentences_per_category]])
    all_test.extend([{"text": s, "category": "cat"} for s in cat_test[:sentences_per_category]])
    all_test.extend([{"text": s, "category": "fish"} for s in fish_test[:sentences_per_category]])
    all_test.extend([{"text": s, "category": "human"} for s in human_test[:sentences_per_category]])

    # Shuffle to mix categories
    random.shuffle(all_test)

    return all_test


def save_sentences(sentences: List[Dict[str, str]], filepath: str) -> None:
    """
    Save sentences to a JSON file.

    Args:
        sentences: List of sentence dictionaries
        filepath: Path where to save the JSON file
    """
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(sentences, f, indent=2, ensure_ascii=False)


def load_sentences(filepath: str) -> List[Dict[str, str]]:
    """
    Load sentences from a JSON file.

    Args:
        filepath: Path to the JSON file

    Returns:
        List of sentence dictionaries
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    """Generate and save training and test data."""
    print("Generating training data (120 sentences)...")
    training_data = generate_training_data(30)
    save_sentences(training_data, 'data/training_sentences.json')
    print(f"✓ Saved {len(training_data)} training sentences")

    print("\nGenerating test data (40 sentences)...")
    test_data = generate_test_data(10)
    save_sentences(test_data, 'data/test_sentences.json')
    print(f"✓ Saved {len(test_data)} test sentences")

    print("\n=== Summary ===")
    print(f"Total sentences generated: {len(training_data) + len(test_data)}")
    print("Training: 120 sentences (30 per category)")
    print("Test: 40 sentences (10 per category)")


if __name__ == "__main__":
    main()
