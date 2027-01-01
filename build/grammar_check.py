from bs4 import BeautifulSoup
import language_tool_python as ltp

IGNORED_RULES = {
    'ENGLISH_WORD_REPEAT_BEGINNING_RULE',
    'WHITESPACE_RULE',
    'DATE_NEW_YEAR',
    'MISSING_COMMA_AFTER_YEAR',
}
IGNORED_MATCH = {
    ('activate_disable_extra_push_collision', 'HAVE_PART_AGREEMENT', 'extra push collision component'),
    ('allow_forbid_player_to_revive', 'ALLOW_TO_DO', 'Allow Revive'),
    ('calculate_timestamp_from_formatted_time', 'TWELFTH_OF_NEVER', 'such as April 31'),
    ('get_entities_with_specified_prefab_on_the_field', 'MORFOLOGIK_RULE_EN_US', 'num_coins_left'),
    ('get_entity_type', 'KIND_OF_A', 'Returns the type of an entity'),
    ('get_specified_type_of_entities_on_the_field', 'MORFOLOGIK_RULE_EN_US', 'num_creatures_left'),
    ('get_specified_waypoint_info', 'MORFOLOGIK_RULE_EN_US', 'of ith and i+1th'),
    ('get_specified_waypoint_info', 'ORDINAL_NUMBER_SUFFIX', 'of ith and i+1th'),
    ('get_the_number_of_waypoints_in_the_global_path', 'MORFOLOGIK_RULE_EN_US', 'of ith and i+1th'),
    ('get_the_number_of_waypoints_in_the_global_path', 'ORDINAL_NUMBER_SUFFIX', 'of ith and i+1th'),
    ('logical_and_operation', 'MORFOLOGIK_RULE_EN_US', 'veri'),
    ('logical_or_operation', 'MORFOLOGIK_RULE_EN_US', 'veri'),
    ('multiplication', 'PRP_MD_NN', 'can also underflow'),
    ('print_string', 'NON_STANDARD_WORD', 'two "Print String"s'),
    ('query_control_motion_devices_current_movement_parameters', 'DASH_RULE', '20.00 - 8.00'),
    ('query_server_time_zone', 'COMMA_PARENTHESIS_WHITESPACE', 'TW,HK,MO'),
    ('request_random_mirrored_save', 'OTHER_OTHERS', 'shared with other mirrored save retrieval nodes'),
    ('request_random_mirrored_save_in_corresponding_primary_key_range', 'OTHER_OTHERS', 'shared with other mirrored save retrieval nodes'),
    ('request_specified_player_mirrored_save', 'OTHER_OTHERS', 'shared with other mirrored save retrieval nodes'),
    ('set_inventory_drop_items_currency_amount', 'LOOT_LOT', 'Drops a loot of an item'),
    ('switch_current_interface_layout', 'NOUN_VERB_CONFUSION', "back to layout A"),
    ('weighted_random', 'I_LOWERCASE', 'this node outputting i is'),
    ('when_hp_is_recovered', 'A_INFINITIVE', 'a heal overflows'),
    ('when_initiating_hp_recovery', 'A_INFINITIVE', 'a heal overflows'),
    ('when_mirrored_save_is_retrieved', 'UPPERCASE_SENTENCE_START', 'and the result'),
    ('when_player_teleport_completes', 'SUBJECT_VERB_AGREEMENT_PLURAL', 'teleport is finished'),
    ('when_the_quantity_of_inventory_item_changes', 'COMMA_PARENTHESIS_WHITESPACE', 'Quantity", ., Pick Up'),
    ('when_unit_status_ends', 'COMMA_PARENTHESIS_WHITESPACE', '"Remove Unit Status", ., No'),
    ('write_by_bit', 'UPPERCASE_SENTENCE_START', 'where "n" is'),
    ('write_by_bit', 'MORFOLOGIK_RULE_EN_US', 'Da Spud Lord'),
    (None, 'EN_UNPAIRED_QUOTES', '""a"-th bit"'),
    (None, 'MORFOLOGIK_RULE_EN_US', '""a"-th bit"'),
    (None, 'EN_UNPAIRED_QUOTES', '""b"-th bit"'),
    (None, 'MORFOLOGIK_RULE_EN_US', '""b"-th bit"'),
    (None, 'UPPERCASE_SENTENCE_START', 'and many more'),
    (None, 'PRP_MD_NN', 'can also underflow'),
}
CUSTOM_WORDS = [
    'Miliastra',
    'craftsperson',
    'craftspeople',

    'Manekin',
    'Manekina',
    'Ayaka',
    'Barbara',
    'Columbina',
    'Kokomi',
    'Furina',
    'Genshin',
    'Moonglow',
    'Teyvat',
    'Mittsommernacht-Fantasie',
    'Hilichurl',
    'Koko',
    "Veneficus",
    "Mechanicus",
    'Darkwing',
    'Mitachurl',
    'Shieldwall',

    'anemo',
    'geo',
    'electro',
    'dendro',
    'hydro',
    'pyro',
    'cryo',

    'aggroed',
    'interactable',
    'rgb',
    'hashable',
    'slerp',
    'RootNode',
    'AvatarRoot',
    'sqrt',
    'collidability',
    'climbability',
    'hitbox',
    'hurtbox',
    'arcsine',
    'arccosine',
    'arctangent',
    'arcsin',
    'arccos',
    'arctan',
    'nameplate',
    'underflow',
    'reroll',
]
ltp_tool = ltp.LanguageTool('en-US', new_spellings=CUSTOM_WORDS)

YELLOW = '\x1b\x5b33;22m'
BLUE   = '\x1b\x5b34;22m'
CYAN   = '\x1b\x5b36;22m'
RESET  = '\x1b\x5b39;22m'

# returns word count
def check_spell(html_file_path:str) -> int:
    def approve_match(match) -> bool:
        if match.rule_id in IGNORED_RULES:
            return False
        for slug, rule, sample in IGNORED_MATCH:
            if (
                (slug is None or slug in html_file_path) and 
                match.rule_id == rule and 
                sample in match.context
            ):
                return False
        return True

    with open(html_file_path, 'r', encoding='utf-8') as file:
        html_text = file.read()

    soup = BeautifulSoup(html_text, 'html.parser')
    for title in soup.find_all('h1'):
        title.string = ''
    for title in soup.find_all('h2'):
        title.string = ''
    for a in soup.find_all('a', class_='node'):
        a.string = f'"{a.get_text().strip()}"'
    for span in soup.find_all('span', class_='input_var'):
        span.string = f'"{span.get_text().strip()}"'
    for span in soup.find_all('span', class_='output_var'):
        span.string = f'"{span.get_text().strip()}"'
    for pre in soup.find_all('pre'):
        pre.string = ''
    for code in soup.find_all('code'):
        code_string = code.get_text()
        if code_string.startswith('[') and code_string.endswith(']'):
            code.string = '(a specific list)'
        elif code_string.startswith('{') and code_string.endswith('}'):
            code.string = '(a specific dict)'
        elif code_string.startswith('"') and code_string.endswith('"'):
            pass
        else:
            code.string = f'"{code_string}"'
    for table in soup.find_all('table'):
        new_table = soup.new_tag('span')
        new_table.string = ', '.join(table.stripped_strings)
        table.replace_with(new_table)
    raw_text = soup.get_text()
    lines = raw_text.split('\n')
    lines = [line.strip() for line in lines]
    raw_text = '\n'.join(lines)

    matches = ltp_tool.check(raw_text)
    matches = [match for match in matches if approve_match(match)]
    if matches:
        print(CYAN + '='*60)
        print(f'{CYAN}= GRAMMAR CHECK FOR {html_file_path}')
        print(CYAN + '='*60)
    for match in matches:
        i = match.offset_in_context
        j = i + match.error_length
        print(f'{BLUE}Message:{RESET}', match.message, f'({YELLOW}{match.rule_id}{RESET})')
        print(f'{BLUE}Suggestion:{RESET}', ', '.join(match.replacements[:10]))
        print(f'{BLUE}Context:{RESET}', match.context)
        print(' '*8, ' '*i + YELLOW + '^'*(j-i) + RESET)
        print()

    return len(raw_text.split())

if __name__ == '__main__':
    # check_spell('../docs/data/create_entity.html')
    with open('grammar_test.txt', 'r', encoding='utf-8') as file:
        matches = ltp_tool.check(file.read())
        for match in matches:
            i = match.offset_in_context
            j = i + match.error_length
            print(f'{BLUE}Message:{RESET}', match.message, f'({YELLOW}{match.rule_id}{RESET})')
            print(f'{BLUE}Suggestion:{RESET}', ', '.join(match.replacements[:10]))
            print(f'{BLUE}Context:{RESET}', match.context)
            print(' '*8, ' '*i + YELLOW + '^'*(j-i) + RESET)
            print()